#!/usr/bin/env python3
"""News feed for the publishing pipeline: feed/news.jsonl, one JSON object per line.

    python3 _agent/tools/newsfeed.py            add new and changed news to the end of the file
    python3 _agent/tools/newsfeed.py --dry-run  show what would be added
    python3 _agent/tools/newsfeed.py --check    validate the file and tell whether it is up to date
    python3 _agent/tools/newsfeed.py --posts    list recent news without a sample post and posts to revise

News are the analyses in articles/ (stage `ready`) and the rows of catalog/community/README.md (stage `lead`).
The file only grows. Every line has the next `seq`; a changed item is written again with the same `id`, a higher
`rev` and the list of changed fields; an item that left the book gets the event `withdrawn`. A source under a
`hold` mark or with a stopped translation is given as a link only, without local files and pictures.
A sample post feed/posts/<id>.md written for a news item is linked from its line in the field `post`; when the news
text changes after the post was written, the link gets the status `outdated`. Fields and rules of use: _agent/FEED.md. Run after publishers.py and pages.py, before check.py.
"""
import datetime, hashlib, json, os, re, subprocess, sys
from collections import Counter
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

import yaml

ROOT = Path(__file__).resolve().parents[2]
OUT = 'feed/news.jsonl'
FINDS = 'catalog/community/README.md'
POSTS = 'feed/posts'
POST_SIZE = (400, 950)  # characters without the block of sources
REPO = 'mrXCray/AI-edge'
BASE = {'page': f'https://github.com/{REPO}/blob/main/', 'raw': f'https://raw.githubusercontent.com/{REPO}/main/'}
LOADER = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
PARTS = {'what': 'Что произошло', 'facts': 'Цифры и условия', 'limits': 'Границы доказанного', 'checks': 'Что проверить'}
SERVICE = ('seq', 'event', 'rev', 'feed_date', 'changed', 'hash')
QUIET = SERVICE + ('base', 'related', 'signals')  # a change here alone does not make a new revision
MEDIA_MAX = 12
BAD_COPY = ('truncated', 'fragment', 'boilerplate', 'wrong-page')
INTERESTED = {'lab', 'company', 'catalog', 'community'}  # the publisher speaks about its own work


def load(path):
    return json.loads((ROOT / path).read_text(encoding='utf-8'))


def split(text):
    if text.startswith('---\n') and '\n---\n' in text[3:]:
        head, body = text[4:].split('\n---\n', 1)
        return yaml.load(head, Loader=LOADER) or {}, body
    return {}, text


def week_of(d):
    y, w, _ = datetime.date.fromisoformat(d).isocalendar()
    return f'{y}-W{w:02d}'


def plain(md):
    """Markdown without pictures, generated blocks and link targets. Tables and lists stay."""
    md = re.sub(r'<!-- (\S+) -->.*?<!-- /\1 -->', '', md, flags=re.S)
    md = re.sub(r'^!\[[^\]]*\]\([^)]*\)\s*$', '', md, flags=re.M)
    md = re.sub(r' · \[Markdown\]\([^)]*\)', '', md)
    md = re.sub(r'\[([^\]]+)\]\((?:[^()\s]|\([^()]*\))+\)', r'\1', md)
    return re.sub(r'\n{3,}', '\n\n', md).strip()


class Book:
    def __init__(self):
        plan = load('_agent/translations/jobs.json')['jobs']
        self.jobs = {j['id']: j for j in plan}
        self.job_url, self.job_file, self.rec_url, self.asset_url = {}, {}, {}, {}
        for j in plan:
            self.job_url.setdefault((j.get('source_url') or '').split('#')[0], j)
            if j['status'] in ('translated', 'russian', 'catalog'):
                for k in [j.get('original_path'), j.get('sha256')] + list(j.get('also_at') or []):
                    if k:
                        self.job_file.setdefault(k, j)
        for r in load('_agent/translations/capture.json'):
            for k in ('source_url', 'retrieved_from', 'resolved_url'):
                if r.get(k):
                    self.rec_url.setdefault(r[k].split('#')[0], r)
        self.assets = {}
        for a in load('_agent/assets.json'):
            self.assets[a['path']] = a
            self.asset_url.setdefault(a['url'].split('#')[0], a)
        self.held = {}
        for u, o in load('_agent/translations/access.json')['overrides'].items():
            if o.get('hold'):
                self.held[u] = self.held[o.get('evidence') or u] = o
        self.publishers = {p['id']: p for p in load('_agent/publishers.json')['publishers']}
        self.cards, self.card_url = {}, {}
        for p in sorted((ROOT / '_sources').glob('*.md')):
            meta, body = split(p.read_text(encoding='utf-8'))
            if meta.get('kind') == 'source':
                self.cards['_sources/' + p.name] = (meta, body)
                for u in meta.get('sources') or []:
                    self.card_url.setdefault(u.split('#')[0], '_sources/' + p.name)
        self.topics = {p.stem: re.search(r'^# (.+)$', p.read_text(encoding='utf-8'), re.M)[1]
                       for p in sorted((ROOT / 'topics').glob('*.md')) if p.stem.isdigit()}
        self.models = {}

    def exists(self, path):
        return path if path and (ROOT / path).is_file() else None

    def source(self, url):
        """One cited address: who published it, what is saved and how it may be used."""
        u = url.split('#')[0]
        r, a = self.rec_url.get(u) or {}, self.asset_url.get(u) or {}
        j = self.jobs.get(r.get('id'))
        if not j and r:
            stem = r['id'].rsplit('-', 1)[0]  # a dated edition of a saved feed
            j = self.jobs[stem] if self.jobs.get(stem, {}).get('status') == 'catalog' else None
            j = j or self.job_file.get(r.get('path')) or self.job_file.get(r.get('sha256'))
        j = j or self.job_url.get(u) or self.job_file.get(a.get('path')) or {}
        if j.get('status') == 'duplicate':
            j = self.jobs.get(j.get('duplicate_of')) or j
        card = j.get('source_card') if j.get('source_card') in self.cards else self.card_url.get(u)
        meta, body = self.cards.get(card, ({}, ''))
        pub = re.search(r'\]\(\.\./publishers/([\w-]+)\.md\)', body)
        pub = self.publishers.get(pub[1]) if pub else None
        ru = self.exists(j.get('existing_translation')) if j.get('status') == 'translated' else None
        original = self.exists(j.get('original_path')) or self.exists(r.get('path')) or self.exists(a.get('path'))
        if j.get('status') == 'russian':
            ru = original
        check = j.get('original_check') or {}
        title = meta.get('title')
        words = points = None
        if ru and ru.endswith('.md'):
            head, text = split((ROOT / ru).read_text(encoding='utf-8'))
            title, words = head.get('title') or title, len(re.findall(r'\w+', text))
            points = re.search(r'(\d+) балл\w* на момент сохранения', text)
        s = {'url': url, 'title': title or j.get('original_title') or r.get('page_title') or urlsplit(url).netloc,
             'title_original': j.get('original_title') or meta.get('original_title'), 'author': meta.get('author'),
             'publisher': {k: pub[k] for k in ('id', 'name', 'kind')} if pub else None,
             'date': str(j.get('source_date') or meta.get('date') or '') or None,
             'language': j.get('language') or meta.get('language'), 'card': card,
             'project': (re.search(r'\[Проект\]\(([^)]+)\)', body) or [None, None])[1],
             'use': 'facts', 'saved': 'full'}
        blocked = j.get('note') if j.get('status') == 'stopped' else self.held.get(u, {}).get('note', 'пометка hold') \
            if u in self.held or url in self.held else None
        if blocked:
            s.update(use='link_only', use_note=blocked, saved='closed')
            return s, None
        text = self.exists(r.get('text_path')) or self.exists(a.get('text_path'))
        is_md = (original or '').endswith('.md')
        s.update(original=original, original_text=original if is_md else text, original_tables=text if is_md else None,
                 translation=ru, words=words, hn_points=int(points[1]) if points else None,
                 sha256=j.get('sha256') or r.get('sha256') or a.get('sha256'))
        if not original:
            s['saved'] = 'none'
        elif check.get('verdict') in BAD_COPY or j.get('existing_scope') == 'partial':
            s.update(saved='partial', saved_note=check.get('note'))
        return s, ru or s['original_text']

    def pictures(self, path):
        """Pictures of a saved text, in order."""
        base = os.path.dirname(path)
        for alt, target in re.findall(r'!\[([^\]]*)\]\(([^)\s]+)\)', split((ROOT / path).read_text(encoding='utf-8'))[1]):
            if target.startswith('http'):
                continue
            p = os.path.normpath(os.path.join(base, target)).replace(os.sep, '/')
            if self.exists(p):
                a = self.assets.get(p, {})
                yield {'path': p, 'caption': alt.replace('**', '').strip(), 'origin': a.get('url'), 'rights': a.get('basis')}

    def model(self, mid):
        if mid not in self.models:
            path = f'_llms/{mid}/index.md'
            meta = split((ROOT / path).read_text(encoding='utf-8'))[0] if self.exists(path) else {}
            self.models[mid] = {'id': mid, 'name': meta.get('name') or mid, 'author': meta.get('author'),
                                'card': path if meta else None, 'url': meta.get('info_url')}
        return self.models[mid]


def article(book, p):
    path = p.relative_to(ROOT).as_posix()
    meta, body = split(p.read_text(encoding='utf-8'))
    if meta.get('kind') != 'article' or meta.get('hold') or meta.get('feed') is False:
        return None
    sections = dict(re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', body, re.M | re.S))
    top = body.split('\n## ', 1)[0]
    lead = plain(top.split('<!-- /read -->')[-1] if '<!-- /read -->' in top else top.split('\n\n')[-1])
    nav = body[:body.find('\n## ')]
    topics = list(dict.fromkeys(re.findall(r'\]\(\.\./\.\./topics/(\d+)\.md\)', nav)))
    week = re.search(r'\]\(\.\./\.\./weeks/(\d{4}-W\d\d)\.md\)', nav)
    sources, media, total, seen = [], [], 0, set()
    texts = [(path, None)]
    for u in meta.get('sources') or []:
        s, text = book.source(u)
        sources.append(s)
        if text:
            texts.append((text, u))
    for text, u in texts:
        for pic in book.pictures(text):
            if pic['path'] in seen:
                continue
            seen.add(pic['path'])
            total += 1
            if len(media) < MEDIA_MAX:
                media.append({**pic, 'source': u})
    kinds = [s['publisher']['kind'] for s in sources if s['publisher']]
    hosts = {urlsplit(s['url']).netloc for s in sources}
    flags = [name for name, on in (
        ('self_reported', bool(kinds) and set(kinds) <= INTERESTED),
        ('press_only', bool(kinds) and set(kinds) <= {'press'}),
        ('preprint', bool(hosts & {'arxiv.org', 'www.arxiv.org'})),
        ('partial_copy', any(s['saved'] == 'partial' for s in sources)),
        ('no_copy', any(s['saved'] == 'none' for s in sources)),
        ('link_only', any(s['use'] == 'link_only' for s in sources)),
        ('security', bool({'security', 'incident'} & set(meta['tags']))),
        ('nsfw', 'nsfw' in meta['tags'])) if on]
    points = [s['hn_points'] for s in sources if s.get('hn_points')]
    return {'id': p.stem, 'stage': 'ready', 'title': str(meta['title']), 'lead': lead, 'event_date': str(meta['date']),
            'event_kind': meta.get('date_kind'), 'added': str(meta['added']), 'week': week[1] if week else week_of(str(meta['date'])),
            'topics': [book.topics[t] for t in topics if t in book.topics], 'tags': meta['tags'],
            'text': {k: plain(sections.get(v, '')) for k, v in PARTS.items()}, 'article': path,
            'sources': sources, 'media': media, 'models': [book.model(m) for m in meta.get('models') or []],
            'related': [Path(r).stem for r in meta.get('related') or []], 'flags': flags,
            'signals': {'sources': len(sources), 'publisher_kinds': sorted(set(kinds)), 'full_copies':
                        sum(s['saved'] == 'full' for s in sources), 'translated': sum(bool(s.get('translation')) for s in sources),
                        'source_words': sum(s.get('words') or 0 for s in sources), 'pictures': total,
                        'has_table': '\n| ---' in sections.get(PARTS['facts'], ''), 'hn_points': max(points, default=None)},
            'base': BASE}


def finds(book):
    path = ROOT / FINDS
    if not path.is_file():
        return
    meta, body = split(path.read_text(encoding='utf-8'))
    for section, rows in re.findall(r'^## ([^\n]+)\n(.*?)(?=^## |\Z)', body, re.M | re.S):
        for day, name, url, about, points in re.findall(
                r'^\| (\d{4}-\d\d-\d\d) \| \[([^\]]+)\]\(([^)]+)\) \| (.+) \| (.+?) \|$', rows, re.M):
            u = urlsplit(url)
            talk = re.fullmatch(r'\[(\d+)\]\(([^)]+)\)', points)
            files = [os.path.normpath(os.path.join('catalog/community', x)) for x in re.findall(r'\]\((?!http)([^)]+)\)', about)]
            slug = re.sub(r'[^a-z0-9]+', '-', (u.netloc.removeprefix('www.') + u.path).lower()).strip('-')
            count = int(talk[1]) if talk else int(points) if points.isdigit() else None
            yield {'id': 'find-' + slug[:80].strip('-'), 'stage': 'lead', 'title': name, 'lead': plain(about), 'event_date': day,
                   'event_kind': 'обсуждение на Hacker News', 'added': str(meta['added']), 'week': week_of(day),
                   'topics': [book.topics['07'], section], 'tags': ['community'], 'text': None, 'article': None,
                   'sources': [{'url': url, 'title': name, 'use': 'facts', 'saved': 'none'}]
                   + ([{'url': talk[2], 'title': 'Обсуждение на Hacker News', 'use': 'facts', 'saved': 'none'}] if talk else []),
                   'files': files, 'media': [], 'models': [], 'related': [], 'flags': ['unverified', 'self_reported', 'no_copy'],
                   'signals': {'sources': 2 if talk else 1, 'hn_points': count}, 'base': BASE}


def text_hash(item):
    """Print of the words a post is written from."""
    return hashlib.sha256(json.dumps([item[k] for k in ('title', 'lead', 'text')], ensure_ascii=False).encode()).hexdigest()[:16]


def read_post(path):
    """Front matter, text without the sources, links and SHA-256 of a sample post."""
    raw = path.read_bytes()
    meta, body = split(raw.decode('utf-8'))
    text = re.split(r'^Источники?:', body, maxsplit=1, flags=re.M)[0].strip()
    return meta, text, re.findall(r'https?://\S+', body), hashlib.sha256(raw).hexdigest()


def with_post(item, old):
    """Link the sample post. It is outdated when the news text is not the one the post was written or checked for."""
    path = ROOT / POSTS / (item['id'] + '.md')
    if not path.is_file():
        return item
    meta, text, _, sha = read_post(path)
    before, now = (old or {}).get('post') or {}, text_hash(item)
    base = before['text_hash'] if before.get('sha256') == sha else now
    return {**item, 'post': {'path': f"{POSTS}/{path.name}", 'status': 'example' if base == now else 'outdated', 'chars': len(text),
                             'written': str(meta.get('added')), 'checked': str(meta.get('checked')), 'sha256': sha, 'text_hash': base}}


def numbers(text):
    found = re.findall(r'(?<![\d.,])(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?!\d)|\d+)(?:[.,]\d+)?', re.sub(r'https?://\S+', '', text))
    return {re.sub(r'\s', '', n).replace(',', '.') for n in found}


def post_problems(items):
    """Errors of the sample posts: every number and link must come from the news item."""
    bad, news = [], {x['id']: x for x in items}
    for path in sorted((ROOT / POSTS).glob('*')):
        x = news.get(path.stem)
        if path.suffix != '.md' or not x or x['stage'] != 'ready' or 'nsfw' in x['flags']:
            bad.append(f'пост {path.name} — нет подходящей новости')
            continue
        meta, text, links, _ = read_post(path)
        if meta.get('kind') != 'post' or meta.get('news') != x['article'] or not meta.get('checked') or not text.startswith(str(meta.get('title'))):
            bad.append(f'пост {path.name} — проверьте шапку: kind, news, checked, title')
        if not POST_SIZE[0] <= len(text) <= POST_SIZE[1]:
            bad.append(f'пост {path.name} — {len(text)} знаков вместо {POST_SIZE[0]}–{POST_SIZE[1]}')
        if not links or set(links) - {s['url'] for s in x['sources'] if s['use'] != 'link_only'}:
            bad.append(f'пост {path.name} — ссылки должны вести на источники новости')
        known = [float(n) for n in numbers(' '.join([x['title'], x['lead'], *x['text'].values()])) if n.count('.') < 2]
        lost = [n for n in numbers(text) if not any(round(k, len(n.partition('.')[2])) == float(n) for k in known)]
        if lost:
            bad.append(f"пост {path.name} — чисел нет в новости: {', '.join(sorted(lost))}")
    return bad


def digest(item):
    body = {k: v for k, v in item.items() if k not in QUIET}
    return hashlib.sha256(json.dumps(body, ensure_ascii=False, sort_keys=True).encode()).hexdigest()[:16]


def dump(row):
    s = json.dumps(row, ensure_ascii=False, separators=(',', ':'))
    return s.replace('\u2028', '\\u2028').replace('\u2029', '\\u2029').replace('\x85', '\\u0085')


def current():
    book = Book()
    items = [article(book, p) for p in sorted((ROOT / 'articles').glob('*/*.md'))]
    items = [x for x in items if x] + list(finds(book))
    twice = [k for k, n in Counter(x['id'] for x in items).items() if n > 1]
    if twice:
        raise SystemExit(f'повтор id: {twice}')
    return sorted(items, key=lambda x: (x['added'], x['event_date'], x['id']))


def stored():
    path = ROOT / OUT
    return [json.loads(l) for l in path.read_text(encoding='utf-8').split('\n') if l] if path.is_file() else []


def pending(rows, items):
    """Lines to append: new, changed and withdrawn news."""
    last = {r['id']: r for r in rows}
    seq, today = len(rows), str(datetime.datetime.now(ZoneInfo('Europe/Moscow')).date())
    out = []
    for x in items:
        old = last.get(x['id'])
        x = with_post(x, old)
        h = digest(x)
        if old and old['event'] != 'withdrawn' and old['hash'] == h:
            continue
        seq += 1
        changed = [k for k in {**old, **x} if k not in QUIET and x.get(k) != old.get(k)] if old else []
        out.append({'seq': seq, 'event': 'update' if old else 'new', 'rev': old['rev'] + 1 if old else 1,
                    'feed_date': today, 'changed': changed, **x, 'hash': h})
    here = {x['id'] for x in items}
    for k, old in last.items():
        if k not in here and old['event'] != 'withdrawn':
            seq += 1
            out.append({'seq': seq, 'event': 'withdrawn', 'rev': old['rev'] + 1, 'feed_date': today, 'changed': [],
                        'id': k, 'title': old['title'], 'hash': ''})
    return out


def problems():
    """Errors of the file for check.py."""
    try:
        rows = stored()
    except ValueError as e:
        return [f'строка не читается как JSON: {e}']
    bad = [f"seq {r.get('seq')} вместо {n}" for n, r in enumerate(rows, 1) if r.get('seq') != n][:3]
    revs = Counter()
    for r in rows:
        revs[r['id']] += 1
        if r['rev'] != revs[r['id']]:
            bad.append(f"{r['id']} — rev {r['rev']} вместо {revs[r['id']]}")
    for r in {r['id']: r for r in rows}.values():
        if r['event'] == 'withdrawn':
            continue
        paths = [r['article'], *r.get('files', [])] + [m['path'] for m in r['media']] + [m['card'] for m in r['models']]
        paths += [s.get(k) for s in r['sources'] for k in ('card', 'original', 'original_text', 'original_tables', 'translation')]
        bad += [f"{r['id']} — нет файла {p}" for p in paths if p and not (ROOT / p).is_file()]
        bad += [f"{r['id']} — пустое поле {k}" for k in ('title', 'lead', 'event_date', 'sources') if not r[k]]
        bad += [f"{r['id']} — закрытый источник с файлами" for s in r['sources']
                if s['use'] == 'link_only' and (s.get('original') or s.get('translation'))]
        if r['stage'] == 'ready':
            bad += [f"{r['id']} — нет раздела {k}" for k in PARTS if not r['text'][k]]
    old = subprocess.run(['git', 'show', 'HEAD:' + OUT], cwd=ROOT, capture_output=True, text=True, encoding='utf-8')
    if old.returncode == 0 and not (ROOT / OUT).read_text(encoding='utf-8').startswith(old.stdout):
        bad.append('прежние строки изменены: файл можно только дополнять')
    items = current()
    bad += post_problems(items)
    late = pending(rows, items)
    if late:
        bad.append(f"лента отстаёт на {len(late)} записей ({', '.join(r['id'] for r in late[:5])}): запустите newsfeed.py")
    return bad


def main():
    if '--check' in sys.argv:
        bad = problems()
        print(*(bad or ['лента в порядке']), sep='\n')
        return bool(bad)
    rows = stored()
    if '--posts' in sys.argv:
        items = current()
        last = {r['id']: r for r in rows}
        ready = [with_post(x, last.get(x['id'])) for x in items if x['stage'] == 'ready' and 'nsfw' not in x['flags']]
        since = str(max(datetime.date.fromisoformat(x['event_date']) for x in ready) - datetime.timedelta(days=14))
        for x in ready:
            state = x['post']['status'] if 'post' in x else 'нет поста' if x['event_date'] >= since else 'example'
            if state != 'example':
                print(f"{state} · {x['id']} · {x['event_date']} · {x['title']} · {', '.join(x['flags'])}")
        print(*post_problems(items), sep='\n')
        return 0
    add = pending(rows, current())
    if add and '--dry-run' not in sys.argv:
        path = ROOT / OUT
        path.parent.mkdir(exist_ok=True)
        with path.open('a', encoding='utf-8', newline='\n') as f:
            f.writelines(dump(r) + '\n' for r in add)
    count = Counter(r['event'] for r in add)
    print(f"{OUT}: было {len(rows)}, добавлено {len(add)} {dict(count)}, последний seq {len(rows) + len(add)}")
    for r in add[:20]:
        print(f"  {r['seq']} {r['event']} {r['id']} · {r['title'][:90]}" + (f" · {', '.join(r['changed'])}" if r['changed'] else ''))
    return 0


if __name__ == '__main__':
    sys.exit(main())
