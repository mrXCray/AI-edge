#!/usr/bin/env python3
"""Reader pages of AI-edge, rebuilt from the registries and git history.

    python3 _agent/tools/pages.py

Writes:
- the <!-- read --> block under the title of every analysis in articles/: the Russian translation,
  the saved original, its Markdown version, and why a source has no copy;
- digest/<week>.md: every analysis of the week as one text, by section;
- updates/<date>.md and updates/README.md: what each update added, from `git log --first-parent`;
- STATUS.md: copies, translations, gaps and queues;
- weeks/README.md: the list of weeks with counts taken from the week catalogs;
- the <!-- latest --> block of README.md, the <!-- sections --> list of topics/README.md and the <!-- digest -->
  line of weeks/*.md.

Only text between these markers and the generated files is changed. Run after accept.py, before check.py.
"""
import datetime, difflib, json, os, re, subprocess, sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

import yaml

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))
MSK = ZoneInfo('Europe/Moscow')
TODAY = datetime.datetime.now(MSK).date()
REPO = 'https://github.com/mrXCray/AI-edge'
EMPTY_TREE = '4b825dc642cb6eb9a060e54bf8d69288fbee4904'
LOADER = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
MONTHS = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября',
          'ноября', 'декабря']
FROM = {'en': 'английского', 'de': 'немецкого', 'it': 'итальянского', 'hi': 'хинди', 'zh-Hans': 'китайского',
        'zh-Hant': 'китайского', 'sr-Latn': 'сербского', 'sr-Cyrl': 'сербского', 'fr': 'французского',
        'ja': 'японского', 'es': 'испанского', 'ko': 'корейского', 'pt': 'португальского'}
BAD = {'truncated': 'копия усечена', 'fragment': 'сохранён фрагмент', 'boilerplate': 'служебная страница',
       'wrong-page': 'сохранена не та страница'}
META_FORMATS = {'directory', 'repository', 'civitai', 'source_data'}
STOP = {'## Связанные материалы', '## Источники', '## Источники и локальные копии', '## Локальные копии источников'}


def read(p):
    return json.loads((ROOT / p).read_text(encoding='utf-8'))


def split(text):
    if text.startswith('---\n') and '\n---\n' in text[3:]:
        head, body = text[4:].split('\n---\n', 1)
        return yaml.load(head, Loader=LOADER) or {}, body
    return {}, text


def front(p):
    return split((ROOT / p).read_text(encoding='utf-8'))[0]


def rel(target, base):
    return os.path.relpath(ROOT / target, ROOT / base).replace(os.sep, '/')


def num(n):
    return f'{n:,}'.replace(',', ' ')


def day(d):
    d = datetime.date.fromisoformat(str(d)[:10])
    return f'{d.day} {MONTHS[d.month - 1]} {d.year}'


def span(a, b):
    a, b = datetime.date.fromisoformat(str(a)), datetime.date.fromisoformat(str(b))
    if a.month == b.month:
        return f'{a.day}–{b.day} {MONTHS[b.month - 1]} {b.year}'
    return f'{a.day} {MONTHS[a.month - 1]} — {b.day} {MONTHS[b.month - 1]} {b.year}'


def words(text):
    return len(re.findall(r'\w+', text))


def reading(n):
    m = max(1, round(n / 180))
    return f'{m} мин' if m < 90 else f'{m // 60} ч {m % 60} мин' if m % 60 else f'{m // 60} ч'


def clean(s):
    return ' '.join(str(s).split()).replace('[', '(').replace(']', ')').replace('|', '/')


def plural(n, one, few, many):
    n = abs(n) % 100
    if 10 < n < 20:
        return many
    return one if n % 10 == 1 else few if 2 <= n % 10 <= 4 else many


def week_of(d):
    y, w, _ = datetime.date.fromisoformat(str(d)[:10]).isocalendar()
    return f'{y}-W{w:02d}'


def page(path, title, body, tags, extra=None):
    """Write a generated index page and keep its first `added` date."""
    p = ROOT / path
    added = str(TODAY)
    if p.exists():
        old = front(path)
        if old.get('generated_by') != 'pages.py':
            raise RuntimeError('manual file: ' + path)
        added = str(old.get('added', added))
    head = {'kind': 'index', 'title': title, 'added': added, **(extra or {}), 'sources': [], 'tags': tags,
            'generated_by': 'pages.py'}
    text = '---\n' + yaml.safe_dump(head, allow_unicode=True, sort_keys=False) + '---\n\n' + body.rstrip() + '\n'
    p.parent.mkdir(parents=True, exist_ok=True)
    if not p.exists() or p.read_text(encoding='utf-8') != text:
        p.write_text(text, encoding='utf-8')
        return 1
    return 0


def put(text, name, block, where):
    """Replace the text between <!-- name --> markers, or insert the block at the offset `where` returns."""
    pat = re.compile(rf'<!-- {name} -->\n.*?<!-- /{name} -->\n\n?', re.S)
    if pat.search(text):
        return pat.sub(lambda m: block + '\n' if block else '', text, count=1)
    if not block:
        return text
    i = where(text)
    return text[:i] + block + '\n' + text[i:]


# Registries
import accept  # noqa: E402

plan = read('_agent/translations/jobs.json')['jobs']
jobs = {j['id']: j for j in plan}
records = read('_agent/translations/capture.json')
assets = read('_agent/assets.json')
overrides = read('_agent/translations/access.json')['overrides']
rec_by_url, asset_by_url = {}, {}
for r in records:
    for k in ('source_url', 'retrieved_from', 'resolved_url'):
        if r.get(k):
            rec_by_url.setdefault(r[k].split('#')[0], r)
    raw = r.get('retrieved_from', '')
    rec_by_url.setdefault(raw.replace('/raw/main/README.md', '/blob/main/README.md'), r)
for a in assets:
    asset_by_url.setdefault(a['url'].split('#')[0], a)
job_by_url = {j['source_url'].split('#')[0]: j for j in plan if j.get('source_url')}
job_by_part = {}  # addresses whose text is kept inside another saved copy, e.g. a project page next to its discussion
for j in plan:
    if j.get('original_path'):
        for k in j.get('also_at') or []:
            if k.startswith('http'):
                job_by_part.setdefault(k.split('#')[0], j)
job_by_file = {}  # the same text saved under another record: by path and by SHA-256
for j in plan:
    if j['status'] in ('translated', 'russian', 'catalog'):
        for k in [j.get('original_path'), j.get('sha256')] + list(j.get('also_at') or []):
            if k:
                job_by_file.setdefault(k, j)


def same_job(r):
    """Job of a record: its own id, a catalog it is a dated edition of, or a job holding the same file."""
    if not r:
        return None
    if r['id'] in jobs:
        return jobs[r['id']]
    stem = r['id'].rsplit('-', 1)[0]
    if stem in jobs and jobs[stem]['status'] == 'catalog':
        return jobs[stem]
    return job_by_file.get(r.get('path')) or job_by_file.get(r.get('sha256'))
held = {}
for u, o in overrides.items():
    if o.get('hold'):
        held[u] = o
        if o.get('evidence'):
            held[o['evidence']] = o
translation_meta = {}


def translation(path):
    if path not in translation_meta:
        meta, body = split((ROOT / path).read_text(encoding='utf-8'))
        translation_meta[path] = (meta, words(body))
    return translation_meta[path]


def reason(r):
    if not r or not r.get('attempts'):
        return 'адрес не сохранялся'
    s = r['attempts'][-1].get('result', '')
    return {'short_or_empty': 'после загрузки текст не найден', 'partial_response': 'неполный ответ',
            'URLError': 'сайт не отвечает', 'http_401': 'нужен вход (HTTP 401)',
            'http_403': 'сайт отклоняет загрузку (HTTP 403)', 'http_404': 'страница удалена (HTTP 404)',
            'http_502': 'ошибка сервера (HTTP 502)', 'http_503': 'сервер недоступен (HTTP 503)',
            'access_or_error_page': 'вместо текста страница входа или ошибки'}.get(s, s)


def entry(u, titles):
    """What the book holds for one cited address."""
    u = u.split('#')[0]
    r, a = rec_by_url.get(u), asset_by_url.get(u)
    j = same_job(r) or job_by_url.get(u) or (job_by_file.get((a or {}).get('path')) if a else None)
    if j and j.get('status') == 'duplicate':
        j = jobs.get(j.get('duplicate_of')) or j
    if not (j or {}).get('original_path') and not (r or {}).get('path') and not (a or {}).get('path'):
        j = job_by_part.get(u) or j
    j = j or {}
    path = j.get('original_path') if j.get('original_path') and (ROOT / j['original_path']).is_file() else None
    path = path or (r or {}).get('path') or (a or {}).get('path')
    if path and not (ROOT / path).is_file():
        path = None
    st = j.get('status')
    e = {'url': u, 'path': path, 'job': j, 'record': r or {},
         'text': (r or {}).get('text_path') or (a or {}).get('text_path'), 'key': path or j.get('id') or u}
    card = j.get('source_card')
    e['title'] = clean(titles.get(path) or titles.get(u) or (front(card)['title'] if card and (ROOT / card).is_file()
                       else (r or {}).get('page_title') or u.split('//')[-1].rstrip('/')))
    if st == 'ready' and re.fullmatch(r'\d{4}\.\d{4,5}', e['title']):  # a bare preprint number says nothing
        e['title'] = clean(j.get('original_title') or e['title'])
    if st == 'translated' and j.get('existing_translation') and (ROOT / j['existing_translation']).is_file():
        e['kind'] = 'tr'
        meta, n = translation(j['existing_translation'])
        e.update(tr=j['existing_translation'], words=n, title=clean(meta.get('title') or e['title']),
                 partial=j.get('existing_scope') == 'partial' or meta.get('translation_scope') == 'partial')
    elif st == 'russian' and path:
        e['kind'] = 'ru'
    elif path:
        fmt = (r or {}).get('format')
        if st == 'catalog':
            e['kind'] = 'catalog'
        elif path.startswith('_documents/feeds/') or path.endswith(('.json', '.csv')):
            e['kind'] = 'data'
        else:
            e['kind'] = 'meta' if fmt in META_FORMATS else 'orig'
    elif u in held:
        e['kind'] = 'hold'
    else:
        e['kind'] = 'missing'
    check = j.get('original_check') or {}
    e['verdict'], e['note'] = check.get('verdict'), check.get('note', '')
    e['lang'] = j.get('language') or (r or {}).get('language')
    return e


ORDER = {'tr': 0, 'ru': 1, 'orig': 2, 'catalog': 3, 'data': 4, 'hold': 5, 'missing': 6, 'meta': 7}


def entries(urls, titles):
    out, seen = [], set()
    for u in urls:
        e = entry(u, titles)
        if e['key'] in seen:
            continue
        seen.add(e['key'])
        out.append(e)
    return sorted(out, key=lambda e: ORDER[e['kind']])


def translation_label(items):
    """Deduplicate by original and count full texts using the same criteria as STATUS.md."""
    translations = {e['key']: e for a in items for e in a['entries'] if e['kind'] == 'tr'}
    counts = Counter('partial' if e['partial'] else accept.kind(e['job']) for e in translations.values())
    labels = [('full', ('полный перевод', 'полных перевода', 'полных переводов')),
              ('partial', ('частичный перевод', 'частичных перевода', 'частичных переводов')),
              ('flawed', ('перевод с неполной копии', 'перевода с неполных копий', 'переводов с неполных копий')),
              ('readme', ('сокращённый README', 'сокращённых README', 'сокращённых README')),
              ('abstract', ('перевод аннотации', 'перевода аннотаций', 'переводов аннотаций')),
              ('unchecked', ('перевод без сверки', 'перевода без сверки', 'переводов без сверки'))]
    return ' · '.join(f'{counts[k]} {plural(counts[k], *label)}' for k, label in labels if k == 'full' or counts[k])


def gap(u, r):
    """Show the last recorded check even when there is no local file."""
    access = overrides.get(u, {})
    checked = (r or {}).get('checked') or (((r or {}).get('attempts') or [{}])[-1].get('at') or '')[:10]
    if access.get('note') and (access.get('checked') or '') >= checked:
        return clean(access['note']).rstrip('.'), access.get('checked') or checked or '—'
    return clean(reason(r)), checked or '—'


def line(e, base):
    L = lambda p: rel(p, base)
    k = e['kind']
    pdf = (e['path'] or '').endswith('.pdf')
    if k == 'tr':
        lang = FROM.get(e['lang']) or FROM.get((e['lang'] or '').split('-')[0])
        s = f"[{e['title']}]({L(e['tr'])}) · {'перевод части' if e['partial'] else 'перевод'}"
        s += f" с {lang}" if lang else ''
        s += ' · ' + reading(e['words'])
        label = {'fragment': 'фрагмент', 'truncated': 'неполный текст', 'boilerplate': 'служебная страница',
                 'wrong-page': 'другая страница'}.get(e['verdict'], 'оригинал')
        s += f" · [{label}{', PDF' if pdf else ''}]({L(e['path'])})" if e['path'] else ''
        s += f" · [Markdown]({L(e['text'])})" if e['text'] else ''
        if e['partial'] and e['note'] and e['verdict'] not in BAD:
            s += ' · ' + e['note'].rstrip('.')
    elif k == 'ru':
        s = f"[{e['title']}]({L(e['path'])}) · оригинал на русском"
    elif k == 'orig':
        s = f"[{e['title']}]({L(e['path'])}) · оригинал{', PDF' if pdf else ''}, "
        s += 'перевод остановлен' if e['job'].get('status') == 'stopped' else 'перевода пока нет'
        s += f" · [Markdown]({L(e['text'])})" if e['text'] else ''
    elif k == 'catalog':
        s = f"[{e['title']}]({L(e['path'])}) · снимок ленты или каталога"
    elif k == 'data':
        s = f"[{e['title']}]({L(e['path'])}) · исходные данные, {e['path'].rsplit('.', 1)[-1].upper()}"
    elif k == 'hold':
        s = f"{e['title']} · копия не хранится: {held[e['url']].get('note', 'права не подтверждены').rstrip('.')}"
        s += f" · [на сайте]({e['url']})"
    else:
        why, _ = gap(e['url'], e['record'])
        s = f"{e['title']} · копии нет · {why} · [на сайте]({e['url']})"
    if k in ('tr', 'orig') and e['verdict'] in BAD:
        s += f" · {BAD[e['verdict']]}" + (f": {e['note'].rstrip('.')}" if e['note'] else '')
    return '- ' + s


def read_block(es, base, below):
    shown = [e for e in es if e['kind'] != 'meta']
    meta = len(es) - len(shown)
    if not shown and not meta:
        return ''
    complete = shown and all(e['kind'] in ('ru', 'orig', 'tr') and e['verdict'] == 'complete'
                             and (e['kind'] != 'tr' or (not e['partial'] and accept.kind(e['job']) == 'full'))
                             for e in shown)
    out = ['> **Читать полностью**' if complete else '> **Источники и переводы**', '>']
    out += ['> ' + line(e, base) for e in shown]
    if meta:
        out.append(f"> - Ещё {meta} {plural(meta, 'файл', 'файла', 'файлов')} с описаниями репозиториев и данными"
                   + (' · в разделе «Локальные копии источников» ниже' if below else ''))
    return '<!-- read -->\n' + '\n'.join(out) + '\n<!-- /read -->\n'


# Articles
topics = {}
for p in sorted(p for p in (ROOT / 'topics').glob('*.md') if p.stem.isdigit()):
    t = p.read_text(encoding='utf-8')
    topics[p.stem] = {'title': re.search(r'^# (.+)$', t, re.M).group(1),
                      'items': re.findall(r'\]\(\.\./articles/(\d{4}/[^)]+\.md)\)', t)}
weeks = {p.stem: front(p.relative_to(ROOT).as_posix()) for p in sorted((ROOT / 'weeks').glob('*.md'))
         if re.fullmatch(r'\d{4}-W\d\d', p.stem)}
READ_RE = re.compile(r'<!-- read -->\n.*?<!-- /read -->\n\n?', re.S)
TITLE_RE = re.compile(r'^# .*\n\n(?:(?=[^\n]*\]\(\.\./\.\./weeks/)[^\n]*\n\n)?', re.M)
articles = []
changed = 0
for p in sorted((ROOT / 'articles').glob('*/*.md')):
    name = p.relative_to(ROOT).as_posix()
    base = p.parent.relative_to(ROOT).as_posix()
    text = p.read_text(encoding='utf-8')
    meta, body = split(text)
    titles = {}
    local = body.split('<!-- local-sources -->')[1] if '<!-- local-sources -->' in body else ''
    for t, target in re.findall(r'^- \[([^\]]+)\]\(([^)\s]+)\)', local, re.M):
        key = target if target.startswith('http') else os.path.normpath(os.path.join(base, target))
        titles[key] = t
    es = entries(meta.get('sources', []), titles)
    block = read_block(es, base, bool(local))
    new = put(text, 'read', block, lambda t: (len(t) - len(body)) + TITLE_RE.search(body).end())
    if new != text:
        p.write_text(new, encoding='utf-8')
        changed += 1
    m = re.search(r'\]\(\.\./\.\./weeks/(\d{4}-W\d\d)\.md\)', body)
    head = body.split('\n\n', 3)[:3]
    first = next((t for t in re.findall(r'\]\(\.\./\.\./topics/(\d+)\.md\)', ' '.join(head))), None)
    first = first or next((k for k, v in topics.items() if name.split('/', 1)[1] in v['items']), None)
    articles.append({'path': name, 'meta': meta, 'body': READ_RE.sub('', body), 'entries': es,
                     'week': m.group(1) if m else week_of(meta['date']), 'topic': first})
print('articles: read block updated in', changed)


def article_text(a):
    """The analysis itself: no title, date line, related links or source lists. Links rewritten for digest/."""
    lines = a['body'].strip('\n').split('\n')
    i = next(i for i, l in enumerate(lines) if l.startswith('# '))
    rest = lines[i + 1:]
    while rest and not rest[0].strip():
        rest.pop(0)
    if rest and '](../../weeks/' in rest[0]:
        rest.pop(0)
    out = []
    for l in rest:
        if l.strip() in STOP or l.startswith('<!-- local-sources'):
            break
        out.append('#' * 2 + l if l.startswith('## ') or l.startswith('### ') else l)
    keep = []
    for i, l in enumerate(out):  # drop a subheading with nothing under it
        nxt = next((x for x in out[i + 1:] if x.strip()), None)
        if l.startswith('#') and (nxt is None or nxt.startswith('#')):
            continue
        keep.append(l)
    base = Path(a['path']).parent.as_posix()

    def fix(m):
        target = m.group(1)
        if re.match(r'(https?:|mailto:|#)', target):
            return m.group(0)
        path, _, frag = target.partition('#')
        return '](' + rel(os.path.normpath(os.path.join(base, path)), 'digest') + ('#' + frag if frag else '') + ')'
    return re.sub(r'\]\(([^)\s]+)\)', fix, '\n'.join(keep).strip())


def week_counts(w):
    """Papers, model cards and API events of a week, as its catalog pages count them."""
    out = []
    p = ROOT / 'catalog/papers' / (w + '.md')
    if p.is_file():
        m = re.search(r'\*\*(\d+)\*\*', p.read_text(encoding='utf-8'))
        if m:
            out.append((('препринт', 'препринта', 'препринтов'), int(m.group(1)), f'catalog/papers/{w}.md'))
    p = ROOT / 'catalog/models' / (w + '.md')
    if p.is_file():
        t = p.read_text(encoding='utf-8')
        n = sum(int(x.replace(' ', '')) for x in re.findall(
            r'^## (?:Модели из разборов|Сервисные маршруты|Репозитории Hugging Face|Civitai) · ([\d ]+)$', t, re.M))
        extra = re.search(r'^## Новые маршруты\n(.*?)(?=^## |\Z)', t, re.M | re.S)
        n += len(set(re.findall(r'\]\(\.\./\.\./_llms/([^/)]+)/index\.md\)', extra.group(1)))) if extra else 0
        out.append((('карточка моделей', 'карточки моделей', 'карточек моделей'), n, f'catalog/models/{w}.md'))
    p = ROOT / 'catalog/services' / (w + '.md')
    if p.is_file():
        n = len(re.findall(r'^### \d{4}-\d\d-\d\d · [^\[\n]', p.read_text(encoding='utf-8'), re.M))
        out.append((('событие API', 'события API', 'событий API'), n, f'catalog/services/{w}.md'))
    return out


week_row = {w: week_counts(w) for w in weeks}

# Updates from git history, grouped by Moscow date of the first-parent commits
def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def kind_of(path):
    name = path.rsplit('/', 1)[-1]
    if path.startswith('articles/') and path.endswith('.md'):
        return 'Разборы'
    if name.endswith('.ru.md'):
        return 'Переводы на русский'
    if name.endswith('.text.md'):
        return 'Текстовые версии PDF'
    if path.startswith('_documents/feeds/'):
        return 'Выгрузки каталогов'
    if path.startswith('_documents/') and '.original.' in name or path.startswith('_documents/') and name.endswith('.pdf'):
        return 'Копии оригиналов'
    if path.startswith('_sources/') and name.endswith('.md'):
        return 'Таблицы доменов' if '.' in name[:-3] or name in ('README.md', 'DOMAINS.md') else 'Карточки источников'
    if path.startswith('_llms/hf/') and name == 'index.md':
        return 'Карточки Hugging Face'
    if path.startswith('_llms/') and name == 'index.md':
        return 'Карточки моделей и маршрутов'
    if path.startswith('_llms/') and name.lower().startswith('readme') or name == 'LICENSE':
        return 'README и лицензии моделей'
    if path.startswith('_media/'):
        return 'Иллюстрации'
    if path.startswith(('feed/posts/', 'feed/podcasts/', 'feed/reels/')) and name != 'README.md':
        return 'Посты и сценарии'
    if path.startswith(('weeks/', 'digest/', 'catalog/', 'topics/', 'updates/')):
        return 'Выпуски, дайджесты и каталоги'
    return None


SHOWN = ['Разборы', 'Переводы на русский', 'Копии оригиналов', 'Текстовые версии PDF', 'Карточки источников',
         'Карточки моделей и маршрутов', 'Карточки Hugging Face', 'README и лицензии моделей', 'Иллюстрации',
         'Выгрузки каталогов', 'Посты и сценарии', 'Выпуски, дайджесты и каталоги']
commits = []
for row in git('log', '--first-parent', '--reverse', '--format=%H%x09%aI%x09%s').splitlines():
    h, t, s = row.split('\t', 2)
    commits.append((h, datetime.datetime.fromisoformat(t).astimezone(MSK), s))
days = defaultdict(list)
for c in commits:
    days[str(c[1].date())].append(c)
updates = []
prev = EMPTY_TREE
for d in sorted(days):
    head = days[d][-1][0]
    count = defaultdict(Counter)
    added = defaultdict(list)
    for row in git('diff', '--name-status', '--no-renames', prev, head).splitlines():
        st, path = row.split('\t', 1)
        k = kind_of(path)
        if k:
            count[k][st[0]] += 1
            if st[0] == 'A':
                added[k].append(path)
    prev = head
    updates.append({'date': d, 'commits': days[d], 'count': count, 'added': added, 'week': week_of(
        datetime.date.fromisoformat(d) - datetime.timedelta(days=1))})


def title_of(path, fallback=None):
    p = ROOT / path
    if not p.is_file():
        return fallback or path.rsplit('/', 1)[-1]
    return clean(front(path).get('title') or fallback or path.rsplit('/', 1)[-1])


def digest_link(w, base):
    return f'[Дайджест {span(weeks[w]["period_start"], weeks[w]["period_end"])}]({rel("digest/" + w + ".md", base)})' \
        if w in weeks else ''


# Digests
week_articles = defaultdict(list)
for a in articles:
    week_articles[a['week']].append(a)
latest_update = {}
for u in updates:
    latest_update[u['week']] = u['date']
written = 0
order = sorted(weeks)
for i, w in enumerate(order):
    info = weeks[w]
    items = sorted(week_articles.get(w, []), key=lambda a: (a['topic'] or '99', str(a['meta']['date'])), reverse=False)
    nav = ['[Книга](../README.md)', f'[Выпуск недели](../weeks/{w}.md)']
    if w in latest_update:
        nav.append(f'[Что нового](../updates/{latest_update[w]}.md)')
    nav.append('[Статус архива](../STATUS.md)')
    if i:
        nav.append(f'[← {span(weeks[order[i - 1]]["period_start"], weeks[order[i - 1]]["period_end"])}]({order[i - 1]}.md)')
    if i + 1 < len(order):
        nav.append(f'[{span(weeks[order[i + 1]]["period_start"], weeks[order[i + 1]]["period_end"])} →]({order[i + 1]}.md)')
    facts = [f'{len(items)} {plural(len(items), "разбор", "разбора", "разборов")}',
             translation_label(items)]
    facts += [f'[{num(n)} {plural(n, *label)}](../{link})' for label, n, link in week_row.get(w, [])]
    body = [f'# Дайджест недели · {span(info["period_start"], info["period_end"])}', '', ' · '.join(nav), '',
            '**' + ' · '.join(facts) + '.**' + (' Выпуск предварительный, неделя ещё дополняется.'
                                                 if info.get('status') == 'partial' else ''), '',
            'Разборы сгруппированы по темам. Рядом с каждым указаны доступные оригиналы и переводы. '
            'Если копии нет, приведена ссылка на источник.', '']
    by_topic = defaultdict(list)
    for a in items:
        by_topic[a['topic']].append(a)
    if items:
        body += ['| Раздел | Разборы |', '| --- | ---: |']
        body += [f'| {topics[t]["title"] if t in topics else "Без раздела"} | {len(v)} |' for t, v in by_topic.items()]
        body.append('')
    for t, group in by_topic.items():
        body += [f'## {topics[t]["title"] if t in topics else "Без раздела"}', '']
        for a in sorted(group, key=lambda a: str(a['meta']['date']), reverse=True):
            m = a['meta']
            body += [f'### [{clean(m["title"])}](../{a["path"]})', '',
                     ' · '.join(x for x in [day(m['date']), m.get('date_kind') or ''] if x), '',
                     article_text(a), '']
            block = read_block(a['entries'], 'digest', False)
            if block:
                body += [block.split('\n', 1)[1].rsplit('<!-- /read -->', 1)[0].rstrip(), '']
    if not items:
        body += ['Разборов за эту неделю нет. Каталоги недели перечислены в выпуске.', '']
    written += page(f'digest/{w}.md', f'Дайджест {w} · {span(info["period_start"], info["period_end"])}',
                    '\n'.join(body), ['weekly'],
                    {'period_start': str(info['period_start']), 'period_end': str(info['period_end'])})
print('digests written', written)

# Update notes
written = 0
for i, u in enumerate(updates):
    d, c, add = u['date'], u['count'], u['added']
    nav = ['[Все обновления](README.md)']
    if u['week'] in weeks:
        nav.append(digest_link(u['week'], 'updates'))
    nav += ['[Статус архива](../STATUS.md)', '[Книга](../README.md)']
    if i:
        nav.append(f'[← {day(updates[i - 1]["date"])}]({updates[i - 1]["date"]}.md)')
    if i + 1 < len(updates):
        nav.append(f'[{day(updates[i + 1]["date"])} →]({updates[i + 1]["date"]}.md)')
    body = [f'# Обновление {day(d)}', '', ' · '.join(nav), '',
            f'{len(u["commits"])} {plural(len(u["commits"]), "коммит", "коммита", "коммитов")}. '
            'Числа посчитаны по файлам, добавленным и изменённым за день. Страница собирается из истории Git.', '',
            '| Что | Добавлено | Изменено |', '| --- | ---: | ---: |']
    for k in SHOWN:
        if c[k]['A'] or c[k]['M']:
            body.append(f'| {k} | {num(c[k]["A"])} | {num(c[k]["M"])} |')
    if body[-1].startswith('| ---'):
        body[-2:] = ['Новых материалов нет. Изменены реестры, инструкции или инструменты.']
    body.append('')
    if add['Разборы']:
        body += [f'## Новые разборы · {len(add["Разборы"])}', '']
        rows = sorted(((str(front(p).get('date', '')), p) for p in add['Разборы'] if (ROOT / p).is_file()), reverse=True)
        body += [f'- {dt} · [{title_of(p)}](../{p})' for dt, p in rows] + ['']
    if add['Переводы на русский']:
        body += [f'## Новые переводы · {len(add["Переводы на русский"])}', '']
        for p in sorted(add['Переводы на русский'], key=lambda p: title_of(p)):
            if (ROOT / p).is_file():
                lang = next((x for x in front(p).get('languages', []) if x != 'ru'), '') or ''
                lang = FROM.get(lang) or FROM.get(lang.split('-')[0])
                body.append(f'- [{title_of(p)}](../{p})' + (f' · с {lang}' if lang else ''))
        body.append('')
    cards = [p for p in add['Карточки источников'] if (ROOT / p).is_file()]
    if cards:
        body += [f'## Новые карточки источников · {len(cards)}', '']
        body += [' · '.join(f'[{title_of(p)}](../{p})' for p in sorted(cards, key=title_of)), '']
    body += ['## Коммиты', '']
    body += [f'- {t:%H:%M} · [{h[:10]}]({REPO}/commit/{h}) · {s}' for h, t, s in u['commits']]
    written += page(f'updates/{d}.md', f'Обновление {day(d)}', '\n'.join(body), ['catalog'])
rows = ['# Обновления книги', '', '[Книга](../README.md) · [Статус архива](../STATUS.md)', '',
        'Каждое обновление описано отдельной страницей: что добавлено в книгу и какими коммитами. Рядом дайджест '
        'недели, к которой относится обновление.', '',
        '| Дата | Что нового | Дайджест | Разборы | Переводы | Копии оригиналов | Карточки HF |',
        '| --- | --- | --- | ---: | ---: | ---: | ---: |']
for u in reversed(updates):
    c = u['count']
    rows.append(f'| {u["date"]} | [Обновление {day(u["date"])}]({u["date"]}.md) | {digest_link(u["week"], "updates")} | '
                f'{num(c["Разборы"]["A"])} | {num(c["Переводы на русский"]["A"])} | {num(c["Копии оригиналов"]["A"])} | '
                f'{num(c["Карточки Hugging Face"]["A"])} |')
written += page('updates/README.md', 'Обновления книги', '\n'.join(rows), ['catalog'])
print('update notes written', written)

# Status
import archive  # noqa: E402

extra = read('_agent/translations/extra.json')
have = archive.known_copies({r['id']: r for r in records}, assets, plan + extra)
cited = {u: w for u, w in archive.cited_urls().items() if not any(f in u for f in archive.FEEDS)}
missing = [(u, w) for u, w in cited.items() if u not in have and u not in held]
held_cited = {}
for u, w in cited.items():
    if u in held and u not in have:
        held_cited.setdefault(w, []).append(u)
st = Counter(j['status'] for j in plan)
covers = Counter(accept.kind(j) for j in plan if j['status'] == 'translated')
covers['abstract'] += sum(bool(j.get('abstract_translation')) for j in plan)
tr_words = sum(translation(j['existing_translation'])[1] for j in plan
               if j['status'] == 'translated' and (ROOT / j['existing_translation']).is_file())
done = {j['id'] for j in plan if j['status'] in ('translated', 'russian', 'duplicate', 'catalog')}
_originals = []


def translated_texts():
    if not _originals:
        for j in plan:
            p = ROOT / (j.get('original_path') or '')
            if j['status'] == 'translated' and p.is_file() and p.suffix == '.md':
                _originals.append(p.read_text(encoding='utf-8', errors='replace'))
    return _originals


waiting, texts = [], set()
for r in records:
    p = r.get('path')
    if not p or not (ROOT / p).is_file() or r['id'] in done or r.get('format') in META_FORMATS:
        continue
    j = same_job(r)
    if j and j['status'] in ('translated', 'russian', 'catalog', 'duplicate', 'unavailable', 'stopped'):
        continue
    if p.startswith('_documents/feeds/') or p.endswith(('.json', '.csv')):
        continue
    if (r.get('sha256') or p) in texts:
        continue
    texts.add(r.get('sha256') or p)
    src = (ROOT / (r.get('text_path') or p))
    content = src.read_text(encoding='utf-8', errors='replace') if src.suffix == '.md' else None
    if content and any(abs(len(content) - len(o)) < 0.05 * len(o)
                       and difflib.SequenceMatcher(None, content, o, autojunk=False).quick_ratio() > 0.97
                       for o in translated_texts()):
        continue  # another copy of a text that is already translated, e.g. a README on the Hub and on GitHub
    waiting.append((r, words(content) if content else None, cited.get(r['source_url'].split('#')[0])))
stopped = [j for j in plan if j['status'] == 'stopped']  # saved, but must not be offered for translation again
flawed = [j for j in plan if (j.get('original_check') or {}).get('verdict') in BAD]
CLOSED = {'linked', 'rejected', 'duplicate', 'closed'}
PROGRESS = ['linked', 'rejected', 'duplicate', 'closed', 'later', 'retrieved', 'retry', 'candidate']  # the furthest state counts


def canonical(u):
    s = urlsplit(u.strip())
    return f'{s.scheme.lower()}://{(s.hostname or "").removeprefix("www.")}{s.path.rstrip("/")}' + (f'?{s.query}' if s.query else '')


# One address may be found by several queries and in several logs: count it once, keep every row in its log.
leads, lead_urls = [], {}
for p in sorted((ROOT / '_agent/log').glob('*-leads.jsonl')):
    items = [json.loads(x) for x in p.read_text(encoding='utf-8').splitlines() if x.strip()]
    leads.append((p.relative_to(ROOT).as_posix(), len(items), Counter(x.get('status') for x in items)))
    for x in items:
        lead_urls.setdefault(canonical(x['url']), []).append(x.get('status'))
in_book = {canonical(u) for u in cited}
lead_state = Counter('linked' if u in in_book else min(ss, key=lambda s: PROGRESS.index(s) if s in PROGRESS else 99)
                     for u, ss in lead_urls.items())
lead_open = sum(n for s, n in lead_state.items() if s not in CLOSED)
lead_rows = sum(n for _, n, _ in leads)
LEAD = {'retrieved': 'текст получен', 'retry': 'повторить загрузку', 'linked': 'взято в книгу',
        'candidate': 'не просмотрено', 'later': 'отложено до следующего выпуска', 'duplicate': 'событие уже в книге',
        'rejected': 'не берём', 'closed': 'закрыто'}
state = read('_agent/state.json')
total_cards = state['current_totals']['model_cards_in_git']
main_cards = state['current_totals']['models_and_routes']
civitai_cards = sum(v['catalog'] for k, v in state.items() if k.startswith('civitai_w'))
last = sorted(weeks)[-1]
# «Что нового» leads to the latest update that brought something to read, not to a day of technical commits.
news = next((u for u in reversed(updates) if any(u['count'][k]['A'] for k in (
    'Разборы', 'Переводы на русский', 'Копии оригиналов', 'Карточки Hugging Face'))), updates[-1] if updates else None)
monday = TODAY + datetime.timedelta(days=(7 - TODAY.weekday()) % 7 or 7)


def where(w):
    return f'[{title_of(w, w)}]({w})' if w else '—'


body = ['# Статус архива', '',
        '[Книга](README.md) · ' + (f'[Что нового](updates/{news["date"]}.md) · ' if news else '')
        + digest_link(last, '.') + ' · [Переводы](_translations/README.md) · [Копии по доменам](_sources/DOMAINS.md)'
        ' · [Журнал и очередь](_agent/QUEUE.md)', '',
        f'На {day(TODAY)}. Следующее обновление: понедельник, {day(monday)}. Сначала сохраняем доступные оригиналы. '
        'Перед переводом проверяем полноту и контрольные суммы в main. Страница собирается скриптом из '
        'реестров.', '',
        '## Сводка', '', '| | Сейчас | Пояснение |', '| --- | ---: | --- |',
        f'| Разборы | {len(articles)} | {len(weeks)} {plural(len(weeks), "неделя", "недели", "недель")}, последняя '
        f'[{last}](weeks/{last}.md) {"открыта" if weeks[last].get("status") == "partial" else "закрыта"} |',
        f'| Цитируемые адреса | {len(cited)} | с копией {len(cited) - len(missing) - sum(map(len, held_cited.values()))}, без копии '
        f'{len(missing)}. Отдельно приостановлена загрузка {sum(map(len, held_cited.values()))} адресов |',
        f'| Переводы на русский | {st["translated"]} | {accept.summary(covers)} Всего около '
        f'{num(round(tr_words, -3))} слов |',
        f'| Источники на русском | {st["russian"]} | перевод не нужен |',
        f'| Ждут перевода | {len(waiting)} | сохранены, перевода пока нет |',
        f'| Перевод остановлен | {len(stopped)} | сохранены на языке оригинала, в работу не берутся |',
        f'| Неполные копии | {len(flawed)} | перевод сделан с того, что сохранено, в число полных не входит |',
        f'| Кандидаты в новости | {num(lead_open)} | адреса из поиска без окончательного решения. Всего найдено '
        f'{num(len(lead_urls))}, взято в книгу {num(lead_state["linked"])} |',
        f'| Препринты в указателе | {num(state["current_totals"]["arxiv_ids"])} | библиография, не переводится |',
        f'| Карточки моделей | {num(state["current_totals"]["model_cards_in_git"])} | основных '
        f'{num(main_cards)}, из [каталога Civitai](catalog/models/civitai-W52.md) {num(civitai_cards)}, '
        f'из [выгрузок Hugging Face](_llms/hf/README.md) {num(total_cards - main_cards - civitai_cards)} |', '',
        '## По неделям', '', '| Неделя | Дайджест | Разборы | Источники | Переведено или на русском | Только оригинал | Без копии |',
        '| --- | --- | ---: | ---: | ---: | ---: | ---: |']
for w in sorted(weeks, reverse=True):
    es = {e['key']: e for a in week_articles.get(w, []) for e in a['entries'] if e['kind'] != 'meta'}
    k = Counter(e['kind'] for e in es.values())
    body.append(f'| [{w}](weeks/{w}.md) | {digest_link(w, ".")} | {len(week_articles.get(w, []))} | {len(es)} | '
                f'{k["tr"] + k["ru"]} | {k["orig"] + k["catalog"]} | {k["missing"] + k["hold"]} |')
body += ['', '«Источники» считаются по разборам недели. Каталоги и описания репозиториев не учитываются. Переводы с '
         'неполных копий входят в столбец «Переведено», их список ниже.', '',
         f'## Без копии · {len(missing)}', '', '| Адрес | Где цитируется | Причина | Проверено |', '| --- | --- | --- | --- |']
for u, w in missing:
    r = rec_by_url.get(u)
    why, when = gap(u, r)
    body.append(f'| [{clean(u.split("//")[-1])[:70]}]({u}) | {where(w)} | {why} | {when} |')
if held_cited:
    body += ['', f'## Отложено по правам · {len(held_cited)}', '', '| Источник | Адреса | Почему |', '| --- | --- | --- |']
    body += [f'| {where(w)} | ' + ' · '.join(f'[{clean(u.split("//")[-1])}]({u})' for u in us)
             + f' | {clean(held[us[0]].get("note", ""))} |' for w, us in held_cited.items()]
body += ['', f'## Неполные копии · {len(flawed)}', '', '| Источник | Что не так | Перевод |', '| --- | --- | --- |']
for j in flawed:
    card = j.get('source_card')
    t = where(card) if card else j['id']
    tr_link = f'[перевод]({j["existing_translation"]})' if j.get('existing_translation') else '—'
    body.append(f'| {t} | {BAD[j["original_check"]["verdict"]]}: {clean(j["original_check"].get("note", ""))} | {tr_link} |')
body += ['', f'## Ждут перевода · {len(waiting)}', '', '| Оригинал | Где используется | Слов |', '| --- | --- | ---: |']
for r, n, w in sorted(waiting, key=lambda x: (x[2] or '', x[0]['id'])):
    t = clean(r.get('page_title') or r['source_url'].split('//')[-1])[:90]
    body.append(f'| [{t}]({r["path"]}) | {where(w)} | {num(n) if n is not None else "—"} |')
if stopped:
    body += ['', f'## Перевод остановлен · {len(stopped)}', '', '| Оригинал | Где используется | Причина |', '| --- | --- | --- |']
    body += [f'| [{clean(j["original_title"])}]({j["original_path"]}) | {where(j["source_card"])} | {clean(j["note"])} |'
             for j in sorted(stopped, key=lambda j: j['id'])]
body += ['', f'## Кандидаты в новости · {num(lead_open)}', '',
         f'В журналах {num(lead_rows)} {plural(lead_rows, "строка", "строки", "строк")} и {num(len(lead_urls))} разных '
         f'{plural(len(lead_urls), "адрес", "адреса", "адресов")}: один адрес попадает в несколько журналов, если его '
         'нашли повторно. Запросы, по которым он найден, записаны в поле `queries` каждой строки. Состояние разных '
         'адресов: ' + ', '.join(f'{LEAD.get(k, k)} {num(v)}' for k, v in lead_state.most_common()) + '. '
         'Решение важнее прежней отметки, поэтому сумма по журналам в таблице с этими числами не совпадает.', '',
         '| Журнал | Строк | Состояние |', '| --- | ---: | --- |']
for p, n, c in leads:
    body.append(f'| [{p.rsplit("/", 1)[-1]}]({p}) | {num(n)} | '
                + ', '.join(f'{LEAD.get(k, k)} {num(v)}' for k, v in c.most_common()) + ' |')
body += ['', 'Кандидаты не скачиваются и не переводятся, пока агент новостей не возьмёт их в книгу.']
print('status written', page('STATUS.md', 'Статус архива', '\n'.join(body), ['catalog']))

# Front page, week list, sections and week pages
copies = len(cited) - len(missing) - sum(map(len, held_cited.values()))
if news:
    u = news
    c = u['count']
    parts = [f'{num(c[k]["A"])} {plural(c[k]["A"], *label)}' for k, label in (
        ('Разборы', ('разбор', 'разбора', 'разборов')), ('Переводы на русский', ('перевод', 'перевода', 'переводов')),
        ('Копии оригиналов', ('копия оригинала', 'копии оригиналов', 'копий оригиналов')),
        ('Карточки Hugging Face', ('карточка HF', 'карточки HF', 'карточек HF'))) if c[k]['A']]
    latest = week_articles.get(last, [])
    n = len(latest)
    first = weeks[sorted(weeks)[0]]['period_start']
    block = '\n'.join([
        '<!-- latest -->',
        f'**{span(first, weeks[last]["period_end"])}** · обновляется по понедельникам · последнее обновление '
        f'{day(updates[-1]["date"])}', '', '## Читать', '',
        f'- **[Дайджест недели · {span(weeks[last]["period_start"], weeks[last]["period_end"])}](digest/{last}.md)**. '
        f'{n} {plural(n, "разбор", "разбора", "разборов")} · {translation_label(latest)}.'
        + (' Выпуск ещё дополняется.' if weeks[last].get('status') == 'partial' else '')
        + (f' Предыдущий выпуск · [{span(weeks[order[-2]]["period_start"], weeks[order[-2]]["period_end"])}]'
           f'(digest/{order[-2]}.md), {len(week_articles.get(order[-2], []))} '
           f'{plural(len(week_articles.get(order[-2], [])), "разбор", "разбора", "разборов")}.'
           if weeks[last].get('status') == 'partial' and len(order) > 1 else ''),
        f'- **[Что нового](updates/{u["date"]})** в обновлении {day(u["date"])}'
        + (f': {", ".join(parts)}.' if parts else '.'),
        f'- **[Статус архива](STATUS.md)**. Сохранено {copies} из {len(cited)} цитируемых адресов, переведено '
        f'{st["translated"]} {plural(st["translated"], "материал", "материала", "материалов")}, '
        f'{covers["flawed"]} из них с неполных копий, ждут перевода {len(waiting)}.', '<!-- /latest -->', ''])
    block = block.replace(f'(updates/{u["date"]})', f'(updates/{u["date"]}.md)')
    p = ROOT / 'README.md'
    t = p.read_text(encoding='utf-8')
    new = put(t, 'latest', block, lambda t: re.search(r'^# .*\n\n[^\n]*\n\n', t, re.M).end())
    if new != t:
        p.write_text(new, encoding='utf-8')
        print('README.md updated')

totals = state['current_totals']
hf_days = read('_llms/hf/days.json')
rows = ['# Все недели', '',
        '[Книга](../README.md) · [Разделы](../topics/README.md) · [Все обновления](../updates/README.md) · '
        '[Статус архива](../STATUS.md)', '',
        f'В книге {len(articles)} {plural(len(articles), "разбор", "разбора", "разборов")} на русском языке, '
        f'[{num(totals["arxiv_ids"])} {plural(totals["arxiv_ids"], "публикация", "публикации", "публикаций")}]'
        f'(../topics/01.md) в научном указателе и [{num(totals["model_cards_in_git"])} '
        f'{plural(totals["model_cards_in_git"], "карточка", "карточки", "карточек")} моделей, адаптеров и маршрутов API]'
        f'(../_llms/README.md). Из них {num(hf_days["new"])} в [дневном каталоге Hugging Face](../_llms/hf/README.md). '
        'Начальная и текущая недели неполные. Выпуск недели перечисляет разборы и каталоги, дайджест собирает разборы '
        'одним текстом.', '',
        '| Выпуск | Даты | Дайджест | Разборы | Препринты | Карточки | События API |',
        '| --- | --- | --- | ---: | ---: | ---: | ---: |']
for w in sorted(weeks, reverse=True):
    a, b = (datetime.date.fromisoformat(str(weeks[w][k])) for k in ('period_start', 'period_end'))
    cells = [f'[{num(n)}](../{link})' for _, n, link in week_row.get(w, [])] + ['—'] * (3 - len(week_row.get(w, [])))
    rows.append(f'| [{w}]({w}.md) | {a:%d.%m} – {b:%d.%m} | [читать](../digest/{w}.md) | '
                f'{len(week_articles.get(w, []))} | ' + ' | '.join(cells) + ' |')
rows += ['', '## Каталоги', '']
links = [('_llms/hf/README.md', 'Модели Hugging Face по датам'),
         ('catalog/papers/hf.md', f'Связи {num(totals.get("papers_with_hf_tags", 0))} исследований с репозиториями'),
         ('catalog/models/lora.md', 'LoRA по неделям'), ('catalog/models/nsfw.md', 'NSFW по неделям')]
civ = sorted((ROOT / 'catalog/models').glob('civitai-W*.md'))
if civ:
    links.append((civ[-1].relative_to(ROOT).as_posix(), title_of(civ[-1].relative_to(ROOT).as_posix())))
links.append(('_sources/kie-log.md', 'Журнал обновлений Kie.ai'))
rows += [f'- [{t}](../{p})' for p, t in links if (ROOT / p).is_file()]
print('week list written', page('weeks/README.md', 'Все недели', '\n'.join(rows), ['weekly']))

p = ROOT / 'topics/README.md'
if p.is_file():
    t = p.read_text(encoding='utf-8')
    block = '<!-- sections -->\n' + '\n'.join(
        f'{int(k)}. [{v["title"]}]({k}.md) · {len(v["items"])}' for k, v in topics.items() if k.isdigit()) \
        + '\n<!-- /sections -->\n'
    new = put(t, 'sections', block, lambda t: re.search(r'^# .*\n\n[^\n]*\n\n', t, re.M).end())
    if new != t:
        p.write_text(new, encoding='utf-8')
        print('topics/README.md updated')

for w in weeks:
    p = ROOT / 'weeks' / (w + '.md')
    t = p.read_text(encoding='utf-8')
    block = ('<!-- digest -->\n' + f'[Дайджест недели: все разборы одним текстом](../digest/{w}.md) · '
             '[Все недели](README.md) · [Статус архива](../STATUS.md)\n<!-- /digest -->\n')
    new = put(t, 'digest', block, lambda t: re.search(r'^# .*\n\n[^\n]*\n\n', t, re.M).end())
    if new != t:
        p.write_text(new, encoding='utf-8')
