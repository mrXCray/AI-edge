"""Save the complete Kie.ai API changelog (https://kie.ai/changelog) with the date of every entry.

The page is rendered by JavaScript and paged by buttons, so a plain download returns an empty shell
and a text extractor drops the dates. Run from the root of a checkout:

    python3 _agent/tools/kie_changelog.py

Needs Node with Playwright and pandoc. A changed log is stored under a new name with a hash suffix,
the previous version stays. The record `kie-log` in _agent/translations/capture.json is updated.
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
  for (let n = 1; n <= 200; n++) {
    await p.waitForTimeout(1500);
    const cards = await p.$$eval('div.group.rounded-2xl', els => els.map(e => e.outerHTML));
    pages.push(cards);
    const next = p.locator('button', { hasText: /^Next$/ });
    if (!(await next.count()) || await next.first().isDisabled()) break;
    const first = cards[0];
    await next.first().click();
    await p.waitForFunction(f => { const c = document.querySelector('div.group.rounded-2xl'); return c && c.outerHTML !== f; }, first, { timeout: 30000 });
  }
  process.stdout.write(JSON.stringify({ url: p.url(), pages }));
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


def main():
    os.chdir(ROOT)
    env = dict(os.environ)
    env.setdefault('NODE_PATH', subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip())
    run = subprocess.run([shutil.which('node'), '-e', SCRIPT, URL], capture_output=True, text=True, timeout=1800, env=env)
    if run.returncode:
        sys.exit('Kie changelog not captured: ' + run.stderr[-300:])
    data = json.loads(run.stdout)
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
    if not entries:
        sys.exit('Kie changelog: no entries found')
    now = datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
    dates = sorted(d for d, _ in entries if d)
    body = [f'[Original]({URL})', '',
            f'Kie.ai API changelog. {len(entries)} entries on {len(data["pages"])} pages, {dates[0]} — {dates[-1]}. '
            f'Rendered in headless Chromium {now}; every entry converted with pandoc in page order.', '']
    for d, md in entries:
        body += ['---', '', md, '']
    text = '\n'.join(body).rstrip() + '\n'
    text = text.replace('![', '\\![').replace('[[', '\\[[').replace('<%', '&lt;%')
    for a, b in archive.OBSIDIAN:
        text = re.sub(a, b, text)
    raw = text.encode('utf-8')
    p = archive.store('kie-log', raw, 'md')
    log = ROOT / '_agent/translations/capture.json'
    records = {r['id']: r for r in json.loads(log.read_text(encoding='utf-8'))}
    rec = records.get('kie-log', {'id': 'kie-log', 'source_url': URL, 'attempts': []})
    old = rec.get('path')
    if old and old != str(p) and (ROOT / old).is_file():
        rec.setdefault('previous', []).append({'path': old, 'sha256': rec.get('sha256'), 'retrieved_at': rec.get('retrieved_at')})
    rec.update(status='review', format='web_text', path=str(p), sha256=hashlib.sha256(raw).hexdigest(), bytes=len(raw),
               characters=len(text), retrieved_from=URL, retrieved_at=now, rendered='chromium', entries=len(entries),
               listing_pages=len(data['pages']), first_entry=dates[0], last_entry=dates[-1],
               page_title='Kie.ai · API Updates')
    rec.pop('checked', None)
    records['kie-log'] = rec
    log.write_text(json.dumps(sorted(records.values(), key=lambda x: x['id']), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(f'{p}: {len(entries)} entries, {dates[0]} — {dates[-1]}')


if __name__ == '__main__':
    main()
