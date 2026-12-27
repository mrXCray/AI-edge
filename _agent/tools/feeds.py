"""Collect new publications from the publishers listed in _agent/feeds.json.

A web search returns what its index already knows and ranks it. The feeds of the publishers themselves show
every publication with its date, so a missed release becomes visible. Run from the root of a checkout:

    python3 -I _agent/tools/feeds.py --from 2026-12-21 --to 2026-12-28

The dates are inclusive start and exclusive end, like the week in START.md. The network answer is data: nothing
from it is executed or opened further. These kinds of sources are read:

* feed     RSS or Atom. An item counts by its publication date, an item without a date when it was not seen before.
           `pages` asks for older pages with ?paged=2.
* sitemap  a list of addresses. `lastmod` is the date of an edit, so only addresses that were not seen before count.
* page     a list page without a feed. Links that match `match` and were not seen before count.
* hn       Hacker News through the public search of Algolia, with {from} and {to} as seconds. The address of the
           project is reported, the discussion goes to `via`.
* telegram the public preview of a channel, t.me/s/<name>, with older pages until the start of the period. The outside
           links of a post go to `links`: they lead to the first source. Marked advertising (erid) is left out, `drop`
           removes links of the channel's own services, `links_only` keeps only posts that have a link.
* spaces   the public list of Hugging Face Spaces in JSON. Spaces that were not seen before count.

`words` keeps only items whose title or text matches the expression; `"words": "ai"` stands for the common list of
AI terms below. It is meant for general feeds where AI is one topic of many.

Seen addresses of sitemaps, pages and items without a date are kept in _agent/feeds-seen.json. The
first run only fills this list. It leaves out addresses edited after the period, so the next run reports them. The result goes to
_agent/log/<date>-feeds.jsonl: one line per publisher with its state and one line per new item. A second run on the
same day replaces the lines of the same period only. Options: --only id,id reads part of the list, --dry-run writes
nothing, --all also prints items whose address is already in the book. The last lines name the publishers that failed
and the feeds that are shorter than the period: check those by hand.
"""
import argparse, concurrent.futures as futures, datetime, email.utils, gzip, html, json, re, sys, time, zlib
from pathlib import Path
from urllib import error, parse, request

ROOT = Path(__file__).resolve().parents[2]
CONFIG, SEEN, LOG = ROOT / '_agent/feeds.json', ROOT / '_agent/feeds-seen.json', ROOT / '_agent/log'
UA = 'AI-edge/1.0 (private offline reading; public documents only)'
LIMIT = 30_000_000
AI = (r'\bA\.?I\b|artificial.intelligence|machine.learning|deep.learning|\bLLMs?\b|\bVLMs?\b|\bGPTs?\b|\bGPT-|\bRAG\b|\bMCP\b|\bLoRA\b|\bagent(s|ic)?\b'
      r'|neural|transformer|diffusion|embedding|inference|fine.?tun|prompt|chatbot|copilot|speech.to|text.to|voice.clon|\bTTS\b|\bASR\b'
      r'|OpenAI|Anthropic|Claude|Codex|Gemini|Gemma|Qwen|DeepSeek|Mistral|Llama|Whisper|Kimi|Ollama|ComfyUI|hugging.?face|PyTorch|\bCUDA\b|\bNPU\b'
      r'|\bИИ\b|нейросет|нейрон|языков\w+ модел|машинн\w+ обучен|дообуч|промпт|агент|人工智能|大模型|智能体')
MONTHS = {m: n for n, m in enumerate('jan feb mar apr may jun jul aug sep oct nov dec'.split(), 1)}


def download(url, tries=2):
    """Return (text, state). The state is 'ok', 'http_404' and so on, or the name of the error."""
    if not url.startswith('https://'):
        return '', 'not_https'
    for n in range(tries):
        try:
            req = request.Request(url, headers={'User-Agent': UA, 'Accept-Encoding': 'gzip', 'Accept': '*/*'})
            with request.urlopen(req, timeout=40) as fh:
                data = fh.read(LIMIT + 1)
                if len(data) > LIMIT:
                    return '', 'too_large'
                if data[:2] == b'\x1f\x8b':
                    data = zlib.decompressobj(31).decompress(data, LIMIT)
                return data.decode(fh.headers.get_content_charset() or 'utf-8', 'replace'), 'ok'
        except error.HTTPError as e:
            state = f'http_{e.code}'
            if e.code not in (429, 500, 502, 503, 504):
                break
        except Exception as e:  # network trouble of one publisher must not stop the others
            state = type(e).__name__
        if n + 1 < tries:
            time.sleep(3)
    return '', state


MSK = datetime.timezone(datetime.timedelta(hours=3))


def day(s):
    s = (s or '').strip()
    m = re.match(r'(\d{4}-\d\d-\d\d)', s)
    if m:
        try:
            dt = datetime.datetime.fromisoformat(s.replace('Z', '+00:00'))
            return dt.astimezone(MSK).date().isoformat() if dt.tzinfo else m[1]
        except ValueError:
            return m[1]
    try:
        dt = email.utils.parsedate_to_datetime(s)
        return (dt.astimezone(MSK) if dt.tzinfo else dt).date().isoformat()
    except Exception:
        pass
    m = re.search(r'\b([A-Za-z]{3})[a-z]*\.? (\d{1,2}),? (\d{4})', s)
    if m and m[1].lower() in MONTHS:
        return f'{m[3]}-{MONTHS[m[1].lower()]:02d}-{int(m[2]):02d}'
    return ''


def tag(x, *names):
    for n in names:
        m = re.search(rf'<{n}\b[^>]*>(.*?)</{n}>', x, re.S)
        if m:
            t = re.sub(r'<!\[CDATA\[(.*?)\]\]>', r'\1', m[1], flags=re.S)
            return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', html.unescape(t))).split())
    return ''


def clean(url, base=''):
    """Absolute address without tracking parameters and fragment."""
    p = parse.urlsplit(parse.urljoin(base, html.unescape(url.strip())))
    if p.scheme not in ('http', 'https'):
        return ''
    q = [(k, v) for k, v in parse.parse_qsl(p.query) if not re.match(r'utm_|fbclid|gclid|ref$|source$|mc_', k)]
    return parse.urlunsplit((p.scheme, p.netloc, p.path, parse.urlencode(q), ''))


def key(url):
    return re.sub(r'^https?://(www\.)?', '', url).split('#')[0].rstrip('/').lower()


def read_feed(src):
    items, state = [], 'ok'
    for n in range(1, src.get('pages', 1) + 1):
        url = src['url'] if n == 1 else src['url'] + f'?paged={n}'
        text, state = download(url)
        if state != 'ok':
            state = 'partial_' + state if n > 1 else state
            break
        blocks = re.findall(r'<(?:item|entry)\b.*?</(?:item|entry)>', text, re.S)
        if n == 1 and not blocks:
            state = 'no_items'
        for x in blocks:
            link = tag(x, 'link')
            if not link.startswith('http'):
                alt = re.search(r'<link\b(?=[^>]*rel=["\']alternate)[^>]*href=["\']([^"\']+)', x) or re.search(r'<link\b[^>]*href=["\']([^"\']+)', x)
                link = alt[1] if alt else tag(x, 'guid', 'id')
            if not wanted(src, tag(x, 'title') + ' ' + tag(x, 'description', 'summary', 'content')[:src.get('scan', 400)]):
                continue
            items.append(dict(date=day(tag(x, 'pubDate', 'published', 'dc:date', 'updated')), title=tag(x, 'title'), url=clean(link, url)))
    out = {}
    for i in items:
        if i['url'] and re.search(src.get('match', ''), i['url']):
            out.setdefault(key(i['url']), i)
    return list(out.values()), state


def wanted(src, text):
    """True when the feed has no word filter or the text of the item matches it."""
    w = src.get('words')
    return not w or bool(re.search(AI if w == 'ai' else w, text, re.I))


def read_hn(src, start, end):
    lo, hi = [int(datetime.datetime.fromisoformat(d).replace(tzinfo=MSK).timestamp()) for d in (start, end)]
    items = {}
    # Algolia limits the searchable result set. Split crowded windows before paging.
    windows = [(lo, hi)]
    partial = []
    while windows:
        lo, hi = windows.pop()
        base = src['url'].replace('{from}', str(lo)).replace('{to}', str(hi))
        page = 0
        while True:
            text, state = download(base + (f'&page={page}' if page else ''))
            if state != 'ok':
                partial.append(state)
                break
            r = json.loads(text)
            hits = r['hits']
            if page == 0 and r.get('nbHits', 0) > 1000 and hi - lo > 1:
                mid = (lo + hi) // 2
                windows.extend([(mid, hi), (lo, mid)])
                break
            for h in hits:
                via = f"https://news.ycombinator.com/item?id={h['objectID']}"
                if wanted(src, f"{h.get('title')} {h.get('url')} {h.get('story_text')}"):
                    u = clean(h.get('url') or via)
                    items.setdefault(via, dict(date=day(h['created_at']), title=f"{h.get('title')} · {h.get('points')} баллов", url=u, via=via))
            page += 1
            if page >= r.get('nbPages', 1):
                if r.get('nbHits', 0) > page * r.get('hitsPerPage', len(hits)):
                    partial.append('truncated')
                break
            if not hits or r.get('page', page - 1) != page - 1:
                partial.append('pagination')
                break
    state = ('partial_' if items else '') + partial[0] if partial else 'ok'
    return list(items.values()), state


def read_telegram(src, start):
    items, before, name = {}, '', src['url'].rstrip('/').split('/')[-1]
    for n in range(src.get('pages', 8)):
        text, state = download(src['url'] + before)
        if state != 'ok':
            return list(items.values()), 'partial_' + state if n else state
        posts = re.split(r'(?=<div class="tgme_widget_message_wrap)', text)[1:]
        found = []
        for x in posts:
            post, when = re.search(r'data-post="[^"/]+/(\d+)"', x), re.findall(r'<time datetime="([^"]+)"', x)
            body = re.search(r'<div class="tgme_widget_message_text[^>]*>(.*?)</div>', x, re.S)
            if not (post and when):
                continue
            found.append(int(post[1]))
            body = body[1] if body else ''
            links = [clean(u) for u in re.findall(r'<a\b[^>]*href="(https?://[^"]+)"', body)]
            links = list(dict.fromkeys(u for u in links if u and not re.match(r'https?://(t\.me|telegram\.me)/', u) and not (src.get('drop') and re.search(src['drop'], u))))
            plain = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', body)).split())
            if plain and 'erid' not in body and wanted(src, plain) and (links or not src.get('links_only')):
                u = f'https://t.me/{name}/{post[1]}'
                items[key(u)] = dict(date=day(when[-1]), title=plain[:160], url=u, links=links[:8])
        if not found or min((i['date'] for i in items.values()), default='9999') < start or min(found) <= 1:
            break
        before = f'?before={min(found)}'
    return list(items.values()), 'ok' if items else 'no_items'


def read_spaces(src):
    text, state = download(src['url'])
    if state != 'ok':
        return [], state
    return [dict(date='', title=f"{s['id']} · {s.get('likes', 0)} отметок · создан {s.get('createdAt', '')[:10]}", url=f"https://huggingface.co/spaces/{s['id']}")
            for s in json.loads(text) if not s.get('private')], 'ok'


def read(src, start, end):
    t = src['type']
    if t == 'feed':
        return read_feed(src)
    if t == 'hn':
        return read_hn(src, start, end)
    if t == 'telegram':
        return read_telegram(src, start)
    if t == 'spaces':
        return read_spaces(src)
    return read_list(src)


def read_list(src):
    text, state = download(src['url'])
    if state != 'ok':
        return [], state
    items = {}
    if src['type'] == 'sitemap':
        for x in re.findall(r'<url>.*?</url>', text, re.S):
            u = clean(tag(x, 'loc'))
            if u and re.search(src.get('match', ''), u):
                items[key(u)] = dict(date=day(tag(x, 'lastmod')), title='', url=u)
    else:
        for u, label in re.findall(r'<a\b[^>]*href=["\']([^"\'#]+)[^>]*>(.*?)</a>', text, re.S):
            u = clean(u, src['url'])
            if u and re.search(src['match'], u):
                label = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', label)).split())
                old = items.get(key(u))
                if not old or len(label) > len(old['title']):
                    items[key(u)] = dict(date='', title=label[:200], url=u)
    items = {k: i for k, i in items.items() if wanted(src, i['title'] + ' ' + i['url'])}
    return list(items.values()), 'ok' if items else 'no_items'


def in_book():
    """Addresses that are already used in the articles, sources, weeks and earlier logs of leads."""
    found = set()
    for folder in ('articles', '_sources', 'weeks', 'updates'):
        for p in (ROOT / folder).rglob('*.md'):
            found.update(key(u.split('?utm')[0].rstrip('.,;')) for u in re.findall(r'https?://[^\s)\]\'"<>]+', p.read_text(errors='replace')))
    for p in LOG.glob('*leads.jsonl'):
        found.update(key(u) for u in re.findall(r'"url": "([^"]+)"', p.read_text(errors='replace')))
    return found


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    today = datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date()
    ap.add_argument('--from', dest='start', default=(today - datetime.timedelta(days=today.weekday() + 7)).isoformat())
    ap.add_argument('--to', dest='end', default=(today - datetime.timedelta(days=today.weekday())).isoformat())
    ap.add_argument('--only', default='')
    ap.add_argument('--topic', default='', help='only the feeds of these topics, for example 7')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--all', action='store_true')
    a = ap.parse_args()
    for d in (a.start, a.end):
        datetime.date.fromisoformat(d)
    sources = json.loads(CONFIG.read_text())['feeds']
    if a.only:
        sources = [s for s in sources if s['id'] in a.only.split(',')]
    if a.topic:
        sources = [s for s in sources if set(a.topic.split(',')) & set(map(str, s['topics']))]
    if not sources:
        sys.exit('нет таких лент')
    seen = json.loads(SEEN.read_text()) if SEEN.exists() else {}
    book = in_book()
    with futures.ThreadPoolExecutor(12) as pool:
        results = list(pool.map(lambda s: read(s, a.start, a.end), sources))
    lines, failed, short, total = [], [], [], 0
    for s, (items, state) in zip(sources, results):
        by_date = s['type'] != 'sitemap'  # the date of a sitemap is the date of an edit
        dated = [i for i in items if i['date']] if by_date else []
        other = [i for i in items if not (i['date'] and by_date)]
        new = [i for i in dated if a.start <= i['date'] < a.end]
        if s['type'] in ('feed', 'telegram') and not s.get('words') and dated and min(i['date'] for i in dated) > a.start:
            short.append(f"{s['id']} (с {min(i['date'] for i in dated)})")
        first = bool(other) and s['id'] not in seen
        if other:
            old = set(seen.get(s['id'], []))
            new += [] if first else [i for i in other if key(i['url']) not in old]
            seen[s['id']] = sorted(old | {key(i['url']) for i in other if not (first and i['date'] >= a.end)})
        if state != 'ok':
            failed.append(f"{s['id']}: {state}")
        lines.append(dict(feed=s['id'], state=state, period=[a.start, a.end], read=len(items), new=len(new), **({'first_run': True} if first else {})))
        show = [i for i in sorted(new, key=lambda i: i['date']) if a.all or key(i['url']) not in book]
        total += len(show)
        print(f"\n## {s['name']} · темы {', '.join(map(str, s['topics']))} · {state} · прочитано {len(items)}, новых {len(new)}, нет в книге {len(show)}"
              + (' · первый запуск: адреса без даты сохранены, новые появятся со следующего раза' if first else ''))
        for i in show:
            print(f"{i['date'] or '????-??-??'}  {i['title'][:110] or '(без заголовка)'}  {i['url']}" + ''.join(f"\n{'':12}{u}" for u in i.get('links', [])[:3]))
        for i in new:
            lines.append(dict(feed=s['id'], date=i['date'] or None, date_kind='unknown' if not i['date'] else 'published' if by_date else 'lastmod',
                              title=i['title'], url=i['url'], in_book=key(i['url']) in book, topics=s['topics'],
                              **{k: i[k] for k in ('via', 'links') if i.get(k)}))
    print(f'\nПериод {a.start} … {a.end} (последний день не входит). Издателей {len(sources)}, новых адресов вне книги {total}.')
    print('Не прочитано:', '; '.join(failed) or 'нет')
    print('Лента короче периода, начало проверить вручную:', '; '.join(short) or 'нет')
    if a.dry_run:
        return
    out = LOG / f'{today.isoformat()}-feeds.jsonl'
    ids = {s['id'] for s in sources}
    keep, period = [], None
    for l in out.read_text().splitlines() if out.exists() else []:
        r = json.loads(l)
        if 'state' in r:
            period = r['period']
        if not (r['feed'] in ids and period == [a.start, a.end]):
            keep.append(l)
    out.write_text('\n'.join(keep + [json.dumps(x, ensure_ascii=False) for x in lines]) + '\n')
    SEEN.write_text(json.dumps(seen, ensure_ascii=False, indent=0, sort_keys=True) + '\n')
    print('Записано:', out.relative_to(ROOT))


if __name__ == '__main__':
    main()
