"""Posts, podcast and reel scripts of the news feed: reading and checking. Used by newsfeed.py.

A script is feed/<folder>/<news id>.md: YAML front matter, the text, then a line `Источник:` or `Источники:` with links.
Spoken text has no digits and no Latin letters, so numbers written in words are parsed and compared with the news.
"""
import hashlib, re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[2]
LOADER = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
FORMS = {'post': 'feed/posts', 'podcast': 'feed/podcasts', 'reel': 'feed/reels'}
SIZE = {'post': (400, 950), 'podcast': (180, 340), 'reel': (65, 115)}  # characters for a post, spoken words for the others
PACE = {'podcast': 130, 'reel': 140}  # spoken words a minute
SCENES = (5, 8)
SCREEN = 70  # characters of text on one screen
HYPE = re.compile(r'революц|прорывн|сенсаци|шокиру|взорвал', re.I)

SCALE = {'тысяч': 1e3, 'тыс': 1e3, 'миллион': 1e6, 'млн': 1e6, 'миллиард': 1e9, 'млрд': 1e9, 'триллион': 1e12, 'трлн': 1e12}
ABOUT = {'почти', 'около', 'примерно', 'больше', 'более', 'свыше', 'меньше', 'менее', 'чуть', 'порядка', 'приблизительно', 'лишним'}


def _words():
    out = {}
    def add(n, forms):
        for f in forms.split():
            out[f] = n
    add(0, 'ноль нуль ноля нуля')
    add(1, 'один одна одно одного одной одному одним одну одном')
    add(2, 'два две двух двум двумя')
    add(3, 'три трех трем тремя')
    add(4, 'четыре четырех четырем четырьмя')
    for n, s in enumerate('пят шест сем вос девят десят'.split(), 5):
        add(n, f'{s}емь {s}ьми {s}емью {s}ьмью' if s == 'вос' else f'{s}ь {s}и {s}ью')
    teens = 'один две три четыр пят шест сем восем девят'
    for n, s in enumerate(teens.split(), 11):
        add(n, f'{s}надцать {s}надцати {s}надцатью')
    add(20, 'двадцать двадцати двадцатью')
    add(30, 'тридцать тридцати тридцатью')
    add(40, 'сорок сорока')
    for n, a, b, c in ((50, 'пять', 'пяти', 'пятью'), (60, 'шесть', 'шести', 'шестью'), (70, 'семь', 'семи', 'семью'), (80, 'восемь', 'восьми', 'восемью')):
        add(n, f'{a}десят {b}десяти {c}десятью')
    add(90, 'девяносто девяноста')
    add(100, 'сто ста')
    add(200, 'двести двухсот двумстам двумястами двухстах')
    add(300, 'триста трехсот тремстам тремястами трехстах')
    add(400, 'четыреста четырехсот четыремстам четырьмястами четырехстах')
    for n, a, b, c in ((500, 'пять', 'пяти', 'пятью'), (600, 'шесть', 'шести', 'шестью'), (700, 'семь', 'семи', 'семью'), (800, 'восемь', 'восьми', 'восемью'), (900, 'девять', 'девяти', 'девятью')):
        add(n, f'{a}сот {b}сот {b}стам {c}стами {b}стах')
    ends = 'ый ой ий ого его ому ему ым им ом ем ая яя ую юю ое ее ые ие ых их ыми ими ей'.split()
    order = {}
    for n, stems in {1: 'перв', 2: 'втор', 3: 'трет треть', 4: 'четверт', 5: 'пят', 6: 'шест', 7: 'седьм', 8: 'восьм', 9: 'девят', 10: 'десят',
                     40: 'сороков', 50: 'пятидесят', 60: 'шестидесят', 70: 'семидесят', 80: 'восьмидесят', 90: 'девяност', 100: 'сот',
                     20: 'двадцат', 30: 'тридцат', **{n: s + 'надцат' for n, s in enumerate(teens.split(), 11)}}.items():
        for s in stems.split():
            for e in ends:
                order.setdefault(s + e, n)
    return out, order


CARDINAL, ORDINAL = _words()
PART = re.compile(r'^(десят|сот|тысячн)(ых|ая|ые|ую|ой)$')
PART_OF = {'десят': 10, 'сот': 100, 'тысячн': 1000}


def scale_of(word):
    m = re.fullmatch(r'(тысяч|миллион|миллиард|триллион)(а|и|у|ей|ам|ами|ах|ов|ом|е|ью|)', word)
    return SCALE[m[1]] if m else None


def spoken_numbers(text):
    """Numbers written in words: [(value, said approximately)]."""
    words = re.findall(r'[а-я]+|[.!?;:,—]', text.lower().replace('ё', 'е').replace('-', ' '))
    out, i = [], 0
    while i < len(words):
        w = words[i]
        if w in ('полтора', 'полторы', 'полутора'):
            start, total, cur = i, 0, 1.5
            i += 1
        elif w in CARDINAL or w in ORDINAL or (scale_of(w) and i and words[i - 1] in ABOUT):
            start, total, cur, low, done = i, 0, None, 1000, False
            while i < len(words) and not done:
                w = words[i]
                if w in CARDINAL and CARDINAL[w] < low and (cur is None or low > 1):
                    v = CARDINAL[w]
                    cur = (cur or 0) + v
                    low = 100 if v >= 100 else 10 if v >= 20 else 1
                elif w in ORDINAL and ORDINAL[w] < low and not (cur is not None and PART.match(w)):
                    cur = (cur or 0) + ORDINAL[w]
                    done = True
                elif scale_of(w):
                    total += (1 if cur is None else cur) * scale_of(w)
                    cur, low = None, 1000
                else:
                    break
                i += 1
            cur = cur or 0
        else:
            i += 1
            continue
        # «две целых и пять десятых», «с половиной» and a scale word after them
        rest = words[i:i + 7]
        j = 0
        while j < len(rest) and rest[j] in ('целых', 'целая', 'целой', 'и'):
            j += 1
        if j < len(rest) and rest[j] in CARDINAL:
            v, top = 0, 1000
            while j < len(rest) and CARDINAL.get(rest[j], 1000) < top:
                v += CARDINAL[rest[j]]
                top = 100 if CARDINAL[rest[j]] >= 100 else 10 if CARDINAL[rest[j]] >= 20 else 0
                j += 1
            m = PART.match(rest[j]) if j < len(rest) else None
            if m:
                cur += v / PART_OF[m[1]]
                i += j + 1
        elif i < len(words) and PART.match(words[i]) and not total:  # «пять сотых»
            cur /= PART_OF[PART.match(words[i])[1]]
            i += 1
        elif rest[:2] == ['с', 'половиной']:
            if cur or not total:
                cur += .5
                i += 2
        if i < len(words) and scale_of(words[i]):
            total, cur = total + cur * scale_of(words[i]), 0
            i += 1
        out.append((round(total + cur, 6), bool(ABOUT & set(words[max(0, start - 3):start]))))
    return out


DIGITS = r'(?<![\d.,])(?:\d{1,3}(?:[ \u00a0\u202f]\d{3})+(?!\d)|\d+)(?:[.,]\d+)?'


def written_numbers(text):
    """Numbers written in digits."""
    out = []
    for m in re.finditer(DIGITS, re.sub(r'https?://\S+', '', text)):
        out.append(re.sub(r'\s', '', m[0]).replace(',', '.'))
    return out


def known_numbers(item):
    text = re.sub(r'https?://\S+', '', ' '.join([item['title'], item['lead'], *item['text'].values(), item['event_date'],
                                                 *(m['name'] for m in item['models'])]))
    out = set()
    for m in re.finditer(DIGITS + r'(?:[ \u00a0]?(тыс|тысяч|млн|миллион|млрд|миллиард|трлн|триллион|[KkКкMmМ](?![\w])|[BbTt](?![\w])))?', text):
        n = re.match(DIGITS, m[0])[0]
        v = float(re.sub(r'\s', '', n).replace(',', '.'))
        out.add(v)
        if m[1]:
            out.add(v * {'k': 1e3, 'к': 1e3, 'm': 1e6, 'м': 1e6, 'b': 1e9, 't': 1e12}.get(m[1].lower(), SCALE.get(m[1], 1)))
    for n in re.findall(r'\d+', text):  # parts of versions and dates
        out.add(float(n))
    return out | {v for v, _ in spoken_numbers(text)}


def lost_written(text, known):
    return sorted({n for n in written_numbers(text) if not any(round(k, len(n.partition('.')[2])) == float(n) for k in known)})


def lost_spoken(text, known):
    bad = set()
    for v, about in spoken_numbers(text):
        if v < 10 and v == int(v):
            continue
        d = len(f'{v:.6f}'.rstrip('0').partition('.')[2])
        near = .1 if about else .01 if v >= 1000 else 0
        if not any(round(k, d) == v or abs(k - v) <= near * k for k in known):
            bad.add(f'{v:g}')
    return sorted(bad)


def read(path):
    """Front matter, text without the sources, links and SHA-256 of a script."""
    raw = path.read_bytes()
    meta, body = raw.decode('utf-8')[4:].split('\n---\n', 1)
    text = re.split(r'^Источники?:', body, maxsplit=1, flags=re.M)[0].strip()
    return yaml.load(meta, Loader=LOADER) or {}, text, re.findall(r'https?://\S+', body), hashlib.sha256(raw).hexdigest()


def scenes(text):
    """Rows of a reel: seconds, voice, text on the screen, picture."""
    rows = [[c.strip() for c in l.strip().strip('|').split('|')] for l in text.split('\n') if l.startswith('|')]
    return rows[2:]


def voice(form, text):
    if form == 'reel':
        return ' '.join(r[1] for r in scenes(text) if len(r) == 4)
    return re.sub(r'^[АБ]: ', '', text, flags=re.M)


def count(text):
    return len(re.findall(r'[\w-]+', text))


def size(form, text):
    if form == 'post':
        return {'chars': len(text)}
    n = count(voice(form, text))
    return {'words': n, 'seconds': round(n / PACE[form] * 60)}


def errors(form, path, item):
    """What is wrong with a script of this news item."""
    try:
        meta, text, links, _ = read(path)
    except (ValueError, yaml.YAMLError) as e:
        return [f'не читается: {e}']
    bad = []
    if meta.get('kind') != form or meta.get('news') != item['article'] or not meta.get('checked') or not meta.get('title'):
        bad.append('проверьте шапку: kind, title, checked, news')
    n = len(text) if form == 'post' else count(voice(form, text))
    if not SIZE[form][0] <= n <= SIZE[form][1]:
        bad.append(f"{n} {'знаков' if form == 'post' else 'слов'} вместо {SIZE[form][0]}–{SIZE[form][1]}")
    if not links or set(links) - {s['url'] for s in item['sources'] if s['use'] != 'link_only'}:
        bad.append('ссылки должны вести на источники новости')
    if HYPE.search(text):
        bad.append('громкое слово: ' + HYPE.search(text)[0])
    known = known_numbers(item)
    if form == 'post':
        if not text.startswith(str(meta.get('title'))):
            bad.append('первая строка не совпадает с title')
        lost = lost_written(text, known)
    else:
        said = voice(form, text)
        foreign = re.findall(r'\S*[A-Za-z0-9]\S*', said)
        if foreign:
            bad.append('в озвучке цифры или латиница: ' + ', '.join(foreign[:5]))
        lost = lost_spoken(said, known)
        if form == 'podcast' and not all(re.match(r'[АБ]: \S', l) for l in text.split('\n') if l):
            bad.append('каждая реплика начинается с «А: » или «Б: »')
        if form == 'reel':
            rows = scenes(text)
            if not SCENES[0] <= len(rows) <= SCENES[1] or any(len(r) != 4 or not all(r) for r in rows):
                bad.append(f'нужно {SCENES[0]}–{SCENES[1]} кадров по четыре заполненные ячейки')
            else:
                wide = [r[2] for r in rows if len(r[2]) > SCREEN]
                if wide:
                    bad.append(f'текст на экране длиннее {SCREEN} знаков: {wide[0]}')
                lost += lost_written(' · '.join(r[2] for r in rows), known)
            note = re.search(r'^Подпись: (.+)', text, re.M)
            if not note:
                bad.append('нет строки «Подпись: »')
            else:
                lost += lost_written(note[1], known)
    if lost:
        bad.append('чисел нет в новости: ' + ', '.join(sorted(set(lost))))
    return bad
