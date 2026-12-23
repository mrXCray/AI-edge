"""Save the complete Kie.ai API changelog (https://kie.ai/changelog) with the date of every entry.

The page is rendered by JavaScript and paged by buttons, so a plain download returns an empty shell
and a text extractor drops the dates. Run from the root of a checkout:

    python3 _agent/tools/kie_changelog.py

Needs Node with Playwright and pandoc. The log is compared with the saved edition without the render
time. When nothing changed, only the date of the check is recorded. A changed log is stored under a new
name with a hash suffix, the previous edition stays and is listed in `previous`. The record `kie-log` in
_agent/translations/capture.json is updated. A capture that did not reach the last page is not saved.
"""
import datetime, hashlib, json, os, re, shutil, subprocess, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import archive  # noqa: E402

ROOT = archive.ROOT
URL = 'https://kie.ai/changelog'
SCRIPT = r"""
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ userAgent: 'AI-edge/1.0 (private offline reading; public documents only)' });
  const r = await p.goto(process.argv[1], { waitUntil: 'networkidle', timeout: 90000 });
  if (!r || r.status() !== 200) { process.stderr.write('http_' + (r ? r.status() : 0)); process.exit(2); }
  const pages = [];
  let complete = false;
  for (let n = 1; n <= 200; n++) {
    await p.waitForTimeout(1500);
    const cards = await p.$$eval('div.group.rounded-2xl', els => els.map(e => e.outerHTML));
    pages.push(cards);
    const next = p.locator('button', { hasText: /^Next$/ });
    if (!(await next.count())) break;
    if (await next.first().isDisabled()) { complete = true; break; }
    const first = cards[0];
    await next.first().click();
    await p.waitForFunction(f => { const c = document.querySelector('div.group.rounded-2xl'); return c && c.outerHTML !== f; }, first, { timeout: 30000 });
  }
  process.stdout.write(JSON.stringify({ url: p.url(), pages, complete }));
  await b.close();
})().catch(e => { process.stderr.write(String(e)); process.exit(1); });
"""


def to_markdown(fragment):
    fragment = re.sub(r'<svg\b.*?</svg>', ' ', fragment, flags=re.S)  # icons only
    fragment = re.sub(r'<img\b[^>]*src="data:[^"]*"[^>]*>', ' ', fragment)
    out = subprocess.run(['pandoc', '-f', 'html', '-t', 'gfm-raw_html', '--wrap=none'], input=fragment,
                         capture_output=True, text=True, timeout=60, check=True).stdout
    out = re.sub(r'\n{3,}', '\n\n', out).strip()
    return out


RENDERED = re.compile(r'(?<=Rendered in headless Chromium )\S+(?=;)')


def content(text):
    """The log without the render time, which differs on every run."""
    return RENDERED.sub('', text, count=1)


def capture():
    env = dict(os.environ)
    env.setdefault('NODE_PATH', subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    run = subprocess.run([shutil.which('node'), '-e', SCRIPT, URL], capture_output=True, text=True, timeout=1800, env=env)
    if run.returncode:
        sys.exit('Kie changelog not captured, nothing changed: ' + run.stderr[-300:])
    return json.loads(run.stdout)


def convert(data, now):
    """Markdown of the whole log and the dates of its entries."""
    entries, seen = [], set()
    for page in data['pages']:
        for card in page:
            key = hashlib.sha256(card.encode()).hexdigest()
            if key in seen:
                continue
            seen.add(key)
            md = to_markdown(card)
            date = re.search(r'20\d\d-\d\d-\d\d', md)
            entries.append((date.group(0) if date else None, md))
    dates = sorted(d for d, _ in entries if d)
    if not dates:
        sys.exit('Kie changelog: no dated entries found, nothing changed')
    body = [f'[Original]({URL})', '',
            f'Kie.ai API changelog. {len(entries)} entries on {len(data["pages"])} pages, {dates[0]} — {dates[-1]}. '
            f'Rendered in headless Chromium {now}; every entry converted with pandoc in page order.', '']
    for d, md in entries:
        body += ['---', '', md, '']
    text = '\n'.join(body).rstrip() + '\n'
    text = text.replace('![', '\\![').replace('[[', '\\[[').replace('<%', '&lt;%')
    for a, b in archive.OBSIDIAN:
        text = re.sub(a, b, text)
    return text, len(entries), dates


def main(data=None):
    os.chdir(ROOT)
    data = data or capture()
    if not data.get('complete'):
        sys.exit(f'Kie changelog: the last page was not reached after {len(data["pages"])} pages, nothing changed')
    now = datetime.datetime.now(datetime.timezone.utc)
    today = str(now.astimezone(datetime.timezone(datetime.timedelta(hours=3))).date())
    now = now.isoformat(timespec='seconds')
    text, total, dates = convert(data, now)
    log = ROOT / '_agent/translations/capture.json'
    records = {r['id']: r for r in json.loads(log.read_text(encoding='utf-8'))}
    rec = records.setdefault('kie-log', {'id': 'kie-log', 'source_url': URL, 'attempts': []})
    old = rec.get('path')
    saved = (ROOT / old).read_text(encoding='utf-8') if old and (ROOT / old).is_file() else None
    if saved is not None and content(saved) == content(text):
        rec['checked'] = today
        result = f'no changes since {rec.get("retrieved_at")}, the check of {today} is recorded: {old}'
    else:
        raw = text.encode('utf-8')
        p = archive.store('kie-log', raw, 'md')
        if saved is not None:
            rec.setdefault('previous', []).append({'path': old, 'sha256': rec.get('sha256'), 'retrieved_at': rec.get('retrieved_at')})
            if total < rec.get('entries', 0):
                print(f'warning: {rec["entries"]} entries before, {total} now. The previous edition stays, compare them')
        rec.update(status='review', format='web_text', path=str(p), sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw),
                   characters=len(text), retrieved_from=URL, retrieved_at=now, rendered='chromium', entries=total,
                   listing_pages=len(data['pages']), first_entry=dates[0], last_entry=dates[-1],
                   page_title='Kie.ai · API Updates')
        rec.pop('checked', None)
        result = f'new edition {p}'
    log.write_text(json.dumps(sorted(records.values(), key=lambda x: x['id']), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{result}. {total} entries on {len(data["pages"])} pages, {dates[0]} — {dates[-1]}')


if __name__ == '__main__':
    main()
