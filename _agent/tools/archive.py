"""Archive every address the book cites and keep a Markdown version of every PDF.

Run from the root of a checkout after the weekly news pass:

    python3 _agent/tools/archive.py            # download what is missing, convert PDFs
    python3 _agent/tools/archive.py --dry-run  # only list what is missing or saved incompletely

Python 3.11+, lxml, trafilatura 2.0.0, pymupdf4llm. Pages that need JavaScript are opened in
headless Chromium through Node and Playwright when they are installed. Pages behind a bot check,
a login or a paywall are not worked around: the attempt is logged and the address stays in the queue.
An address with `"hold": true` in _agent/translations/access.json (rights not confirmed) is skipped.

The download, safety checks and file naming come from snapshot_sources.py. New copies get the
status `review` in _agent/translations/capture.json. A translation job that waited for its original gets
the saved file and the status `review`. Earlier editions stay on disk and in `previous`. After the run,
look at `domains.py --dry-run`, then execute domains.py and check.py.
"""
import datetime, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path
from urllib.parse import urlsplit

sys.path.insert(0, str(Path(__file__).resolve().parent))
import snapshot_sources as snap  # noqa: E402
import yaml  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
A = ROOT / '_agent/translations'
DATASET_CARDS = {'cv', 'nlp', 'hf', 'hours'}
# Live API endpoints whose results are already kept as data files of the catalogs.
FEEDS = ('civitai.com/api/', '/GHLists/new-huggingface-models/')
NO_RENDER = {'http_401', 'http_402', 'http_403', 'http_404', 'http_410', 'http_451', 'access_or_error_page',
             'unexpected_url', 'nonpublic_address', 'oversize', 'invalid_pdf'}


def front(p):
    text = p.read_text(encoding='utf-8')
    if not text.startswith('---\n'):
        return {}
    return yaml.load(text.split('---\n', 2)[1], Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader)) or {}


def read(p):
    return json.loads(p.read_text(encoding='utf-8'))


def body_links(p):
    return re.findall(r'\]\((https?://[^)\s]+)\)', p.read_text(encoding='utf-8'))


def cited_urls():
    """Addresses the book relies on, collected the same way as domains.py. Bulk feeds are excluded."""
    urls = {}
    def add(u, where):
        u = u.split('#')[0]
        if urlsplit(u).scheme in ('http', 'https') and urlsplit(u).hostname:
            urls.setdefault(u, where)
    for p in sorted((ROOT / '_sources').glob('*.md')):
        x = front(p)
        if x.get('kind') != 'source' or p.stem in DATASET_CARDS:
            continue
        for u in x.get('sources', []):
            add(u, p.relative_to(ROOT).as_posix())
        page = p.read_text(encoding='utf-8').split('<!-- source-ledger -->')[0]
        for u in re.findall(r'\]\((https?://[^)\s]+)\)', page):
            add(u, p.relative_to(ROOT).as_posix())
    for section in ('articles/*/*.md', 'weeks/*.md'):
        for p in sorted(ROOT.glob(section)):
            for u in front(p).get('sources', []):
                add(u, p.relative_to(ROOT).as_posix())
            if section.startswith('articles/'):
                for u in body_links(p):
                    add(u, p.relative_to(ROOT).as_posix())
    for p in sorted(ROOT.glob('_llms/*/index.md')):
        x = front(p)
        if x.get('status') == 'catalog':
            continue
        for u in set(x.get('sources', [])) | set(body_links(p)):
            if '/GHLists/new-huggingface-models/' not in u:
                add(u, p.relative_to(ROOT).as_posix())
    return urls


def same_work(u):
    """Addresses of the same text: arXiv serves one work and edition as abs and pdf."""
    m = re.fullmatch(r'https?://(?:www\.)?arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5}(?:v\d+)?)(?:\.pdf)?/?', u)
    return {f'https://arxiv.org/{x}/{m[1]}' for x in ('abs', 'pdf')} | {u} if m else {u}


def known_copies(records, assets, jobs):
    have = set()
    for r in records.values():
        if r.get('path'):
            for k in ('source_url', 'retrieved_from', 'resolved_url'):
                if r.get(k):
                    have.add(r[k].split('#')[0])
            have.update(u.split('#')[0] for u in r.get('also_from', []))  # several addresses in one file
            raw = r.get('retrieved_from', '')
            have.add(raw.replace('/raw/main/README.md', '/blob/main/README.md'))
    for a in assets:
        have.add(a['url'].split('#')[0])
    for j in jobs:
        if j.get('original_path') and (ROOT / j['original_path']).is_file():
            have.add(j['source_url'].split('#')[0])
            have.update(u.split('#')[0] for u in j.get('also_at') or [] if u.startswith('http'))  # kept in the same file
    return set().union(*map(same_work, have)) if have else have


def incomplete_copies(records, jobs):
    """Saved originals that are not the whole document: (id, path, reason)."""
    out = {}
    for r in records.values():
        if r.get('path') and r.get('status') in ('incomplete', 'partial'):
            out[r['id']] = (r['path'], r.get('note') or r['status'])
    for j in jobs:
        check = j.get('original_check') or {}
        if j.get('original_path') and check.get('verdict', 'complete') != 'complete':
            out[j['id']] = (j['original_path'], f'{check["verdict"]}: {check.get("note", "")}')
    return sorted((k, *v) for k, v in out.items())


def render(url):
    """Return HTML after JavaScript has run, or None when Node and Playwright are not available."""
    node = shutil.which('node')
    if not node:
        return None
    env = dict(os.environ)
    try:
        env.setdefault('NODE_PATH', subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True, timeout=60).stdout.strip())
    except Exception:
        pass
    script = r"""
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  try {
    const p = await b.newPage({ userAgent: 'AI-edge/1.0 (private offline reading; public documents only)' });
    const r = await p.goto(process.argv[1], { waitUntil: 'networkidle', timeout: 60000 });
    await p.waitForTimeout(2500);
    process.stdout.write(JSON.stringify({ status: r ? r.status() : 0, url: p.url(), html: await p.content() }));
  } finally { await b.close(); }
})().catch(e => { process.stderr.write(String(e)); process.exit(1); });
"""
    try:
        out = subprocess.run([node, '-e', script, url], capture_output=True, text=True, timeout=150, env=env)
    except subprocess.TimeoutExpired:
        return None
    if out.returncode:
        return None
    data = json.loads(out.stdout)
    if data['status'] != 200:
        raise ValueError('http_' + str(data['status']))
    snap.check(data['url'])
    return data['html'].encode('utf-8'), data['url']


def store(k, data, ext):
    p = snap.root / k / (k + '.original.' + ext)
    if p.exists() and p.read_bytes() != data:
        p = p.with_name(k + '.' + hashlib.sha256(data).hexdigest()[:12] + '.original.' + ext)
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists():
        with p.open('xb') as f:
            f.write(data)
    return p


def capture_with_render(job):
    rec = snap.capture(job)
    if rec.get('path'):
        return rec
    last = rec['attempts'][-1]['result'] if rec['attempts'] else ''
    if last in NO_RENDER:
        return rec
    url = job['source_url'].split('#')[0]
    try:
        got = render(url)
        if got is None:
            return rec
        b, actual = got
        data, ext, meta = snap.parse_document(b, 'text/html', 'web', actual)
        p = store(job['id'], data, ext)
        rec.update(meta, status='review', sha256=hashlib.sha256(data).hexdigest(), bytes=len(data),
                   path=p.relative_to(ROOT).as_posix() if p.is_absolute() else str(p), retrieved_from=url,
                   rendered='chromium',
                   retrieved_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))
        rec.pop('checked', None)
    except ValueError as e:
        rec['attempts'].append({'url': url, 'result': str(e) if re.fullmatch('[a-z_0-9]+', str(e)) else 'parse_error', 'via': 'chromium'})
    except Exception as e:
        rec['attempts'].append({'url': url, 'result': type(e).__name__, 'via': 'chromium'})
    return rec


OBSIDIAN = [(r'(?im)^([ \t>]*)(```|~~~)(dataview(js)?|tasks|tracker|templater|js-engine)\b', r'\1\2text'),
            (r'(?i)\]\((javascript|file|obsidian|data):', r'](disabled-\1:')]


def pdf_to_markdown(pdf, url):
    """Markdown text of a PDF. Third-party text: embeds, wikilinks and plugin blocks are neutralised."""
    import pymupdf4llm
    md = pymupdf4llm.to_markdown(str(pdf), write_images=False, show_progress=False)
    md = md.replace('![', '\\![').replace('[[', '\\[\\[').replace('<%', '&lt;%')
    for a, b in OBSIDIAN:
        md = re.sub(a, b, md)
    head = f'[Original]({url}) · [PDF]({pdf.name}) · Markdown version made with pymupdf4llm {pymupdf4llm.__version__}. Page layout, figures and some formulas may be lost: check the PDF.\n\n'
    return (head + md.strip() + '\n').encode('utf-8')


def text_name(pdf):
    stem = pdf.name[:-len('.pdf')]
    return pdf.with_name((stem[:-len('.original')] if stem.endswith('.original') else stem) + '.text.md')


def convert_pdfs(records, assets):
    done = 0
    for item, url in [(r, r.get('retrieved_from') or r['source_url']) for r in records.values()] + [(a, a['url']) for a in assets]:
        path = item.get('path')
        if not path or not path.endswith('.pdf'):
            continue
        pdf = ROOT / path
        out = text_name(pdf)
        if item.get('text_path') and (ROOT / item['text_path']).is_file():
            continue
        data = pdf_to_markdown(pdf, url)
        out.write_bytes(data)
        import pymupdf4llm
        item.update(text_path=out.relative_to(ROOT).as_posix(), text_sha256=hashlib.sha256(data).hexdigest(),
                    text_bytes=len(data), text_tool='pymupdf4llm ' + pymupdf4llm.__version__)
        done += 1
        print('PDF → Markdown', out.relative_to(ROOT))
    return done


def primary_sources():
    """First URL of every editorial source card → card id. Catalog and dataset cards are left out."""
    out = {}
    for p in sorted((ROOT / '_sources').glob('*.md')):
        x = front(p)
        if x.get('kind') == 'source' and p.stem not in DATASET_CARDS and 'catalog' not in (x.get('tags') or []) and x.get('sources'):
            out.setdefault(x['sources'][0].split('#')[0], p.stem)
    return out


def add_jobs(plan, records):
    """A translation job for every source card whose original is saved and that has no job yet.

    A job left without a file by an earlier failure gets the file and waits for the check.
    """
    have = {j['id']: j for j in plan['jobs']}
    added = []
    for k, j in have.items():
        rec = records.get(k)
        if j['status'] in ('unavailable', 'pending') and not j.get('original_path') and rec and rec.get('path'):
            j.update(status='russian' if j.get('language') == 'ru' else 'review', original_path=rec['path'], sha256=rec['sha256'],
                     retrieved_at=rec.get('retrieved_at'), retrieved_from=rec.get('retrieved_from'))
            if j['status'] == 'review' and not j.get('destination'):
                j['destination'] = f'_documents/originals/{k}/{k}.ru.md'
            added.append(k)
    for u, k in primary_sources().items():
        rec = records.get(k)
        if k in have or not rec or not rec.get('path'):
            continue
        x = front(ROOT / '_sources' / (k + '.md'))
        lang = x.get('language') or rec.get('language')
        plan['jobs'].append({
            'id': k, 'status': 'russian' if lang == 'ru' else 'review', 'source_card': f'_sources/{k}.md', 'language': lang,
            'original_title': x.get('original_title') or rec.get('page_title'), 'source_date': str(x['date']) if x.get('date') else None,
            'source_url': rec['source_url'], 'original_path': rec['path'], 'sha256': rec['sha256'], 'also_at': [],
            'existing_translation': None, 'existing_scope': None, 'delivery': None,
            'destination': None if lang == 'ru' else f'_documents/originals/{k}/{k}.ru.md',
            'articles': sorted(p.relative_to(ROOT).as_posix() for p in ROOT.glob('articles/*/*.md') if f'_sources/{k}.md' in p.read_text(encoding='utf-8')),
            'retrieved_at': rec.get('retrieved_at'), 'retrieved_from': rec.get('retrieved_from')})
        added.append(k)
    return added


def main(dry=False):
    os.chdir(ROOT)
    plan = read(A / 'jobs.json')
    jobs = plan['jobs'] + read(A / 'extra.json')
    records = {r['id']: r for r in read(A / 'capture.json')}
    by_url = {r['source_url'].split('#')[0]: r for r in records.values()}
    assets = read(ROOT / '_agent/assets.json')
    have = known_copies(records, assets, jobs)
    job_by_url = {j['source_url'].split('#')[0]: j for j in jobs}
    overrides = read(A / 'access.json')['overrides']
    held = {u for u, o in overrides.items() if o.get('hold')}
    held |= {o['evidence'] for o in overrides.values() if o.get('hold') and o.get('evidence')}
    missing, listed = [], set()
    for u, w in cited_urls().items():
        if u in have or u in held or u in listed or any(f in u for f in FEEDS):
            continue
        missing.append((u, w))
        listed |= same_work(u)
    partial = incomplete_copies(records, plan['jobs'])
    today = str(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date())
    print('Cited addresses without a local copy:', len(missing))
    for u, w in missing:
        print('  ', u, '←', w)
    print('Saved copies that are not complete, a new run does not repeat them:', len(partial))
    for k, path, why in partial:
        print('  ', k, path, '—', why)
    if dry:
        return
    primary = primary_sources()
    for u, w in missing:
        card = primary.get(u)
        job = job_by_url.get(u) or by_url.get(u) or ({'id': card, 'source_url': u} if card else None) \
            or {'id': 'doc-' + hashlib.sha256(u.encode()).hexdigest()[:12], 'source_url': u}
        job = {'id': job['id'], 'source_url': job['source_url'], 'status': job.get('status', 'pending')}
        if job['status'] in ('catalog',) and job['id'] in DATASET_CARDS:
            continue
        for url, _ in snap.route(job):
            snap.hosts.add(urlsplit(url).hostname)
        snap.hosts.add(urlsplit(u).hostname)
        rec = capture_with_render(job)
        prior = records.get(rec['id'], {})
        rec['attempts'] = prior.get('attempts', []) + rec['attempts']
        got = rec.get('path')
        if prior.get('path') and not got:  # a failed attempt does not replace a saved copy
            rec = dict(prior, attempts=rec['attempts'])
        else:
            for k in ('page_title', 'author', 'language', 'previous'):
                if prior.get(k) and not rec.get(k):
                    rec[k] = prior[k]
            if prior.get('path') and prior['path'] != got:
                rec['previous'] = rec.get('previous', []) + [{k: prior.get(k) for k in ('path', 'sha256', 'retrieved_at')}]
        if not got:
            rec['checked'] = today
        records[rec['id']] = rec
        print(('saved ' + got) if got else ('failed ' + rec['attempts'][-1]['result']), u)
    converted = convert_pdfs(records, assets)
    added = add_jobs(plan, records)
    (A / 'capture.json').write_text(json.dumps(sorted(records.values(), key=lambda x: x['id']), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if converted:
        (ROOT / '_agent/assets.json').write_text(json.dumps(assets, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    if added:
        (A / 'jobs.json').write_text(json.dumps(plan, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print('PDF converted:', converted, '· translation jobs added or given a file:', len(added), ' '.join(added))


if __name__ == '__main__':
    main(dry='--dry-run' in sys.argv)
