#!/usr/bin/env python3
"""Reference of publishers and authors, rebuilt from _agent/publishers.json.

    python3 _agent/tools/publishers.py [--check]

Writes:
- publishers/<id>.md: who the publisher is, how to read it, its sites, feeds and source cards;
- publishers/README.md: the list by kind, sites checked by hand, rejected feeds and gaps;
- the <!-- publisher --> line of every source card in _sources/.

A card belongs to the publisher that names it in `cards`, otherwise to the one whose `sites` hold its first
address. Cards, feeds and domains without a publisher are printed: add them to the registry. A page whose
publisher left the registry is reported, not deleted. --check prints problems and writes nothing. Run after
domains.py, before pages.py.
"""
import json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import urlsplit

import yaml

ROOT = Path(__file__).resolve().parents[2]
LOADER = getattr(yaml, 'CSafeLoader', yaml.SafeLoader)
OUT = ROOT / 'publishers'
KINDS = {
    'lab': ('Разработчики моделей', 'Первоисточник о своих моделях и заинтересованная сторона.'),
    'company': ('Компании', 'Продукты, внедрения и отчётность.'),
    'gov': ('Государство и международные организации', 'Законы, рекомендации и статистика.'),
    'eval': ('Независимые оценщики', 'Проверяют чужие модели.'),
    'uni': ('Наука и университеты', 'Статьи, доклады и конференции.'),
    'sec': ('Безопасность', 'Угрозы, инциденты и защита.'),
    'press': ('Пресса', 'Помогает найти событие. Факты подтверждаем у первоисточника.'),
    'blog': ('Авторские блоги и обзоры', 'Объясняют и отбирают. Мнение автора отделяем от фактов.'),
    'community': ('Сообщество', 'Проекты обычных людей, подборки и каналы со ссылками на первоисточники.'),
    'platform': ('Площадки', 'Здесь публикуют другие. Смотрите на автора, а не на площадку.'),
    'catalog': ('Каталоги и посредники', 'Цены и доступность чужих моделей.')}
TOPICS = {1: 'исследования', 2: 'модели', 3: 'генерация', 4: 'внедрения', 5: 'безопасность', 6: 'продукты и ИТ',
          7: 'сообщество'}


def read(p):
    return json.loads((ROOT / p).read_text(encoding='utf-8'))


def host(url):
    return urlsplit(url).netloc.lower()


def front(text):
    return yaml.load(text[4:text.index('\n---\n', 3)], Loader=LOADER) if text.startswith('---\n') else {}


def plural(n, one, few, many):
    word = many if n % 100 in range(11, 15) else one if n % 10 == 1 else few if n % 10 in (2, 3, 4) else many
    return f'{n} {word}'


def cell(s):
    return str(s).replace('|', '\\|')


def head(title, tags, added='2026-12-26'):
    return (f"---\nkind: index\ntitle: {json.dumps(title, ensure_ascii=False)}\nadded: '{added}'\nsources: []\n"
            f"tags: [{', '.join(tags)}]\ngenerated_by: publishers.py\n---\n\n# {title}\n\n")


def write(path, text, dry):
    if path.exists() and path.read_text(encoding='utf-8') == text:
        return 0
    if not dry:
        path.write_text(text, encoding='utf-8')
    return 1


def main():
    dry = '--check' in sys.argv
    reg, feeds = read('_agent/publishers.json'), read('_agent/feeds.json')
    pubs, feed = reg['publishers'], {f['id']: f for f in feeds['feeds']}
    problems, by_id, by_site, by_card, by_feed = [], {}, {}, {}, {}
    for p in pubs:
        if p['id'] in by_id or not re.fullmatch(r'[a-z0-9-]+', p['id']) or p['kind'] not in KINDS:
            problems.append(f"плохая запись: {p['id']}")
        by_id[p['id']] = p
        for key, index in (('sites', by_site), ('cards', by_card), ('feeds', by_feed)):
            for x in p.get(key, []):
                if x in index:
                    problems.append(f"{key}: {x} есть у {index[x]} и {p['id']}")
                index[x] = p['id']
    cards, text = defaultdict(list), {}
    for path in sorted((ROOT / '_sources').glob('*.md')):
        body = path.read_text(encoding='utf-8')
        meta = front(body)
        if meta.get('kind') != 'source':
            continue
        text[path.stem] = body
        urls = [u for u in meta.get('sources') or []]
        owner = by_card.get(path.stem) or next((by_site[host(u)] for u in urls if host(u) in by_site), None)
        if not owner:
            problems.append(f'карточка без издателя: {path.stem} {urls[:1]}')
            continue
        arts = list(dict.fromkeys(re.findall(r'\]\(\.\./(articles/\d{4}/[\w.-]+\.md)\)', body)))
        cards[owner].append((str(meta.get('date') or ''), path.stem, meta['title'], arts))
    problems += [f'нет карточки: {c} у {by_card[c]}' for c in by_card if c not in text]
    problems += [f'нет ленты: {f} у {by_feed[f]}' for f in by_feed if f not in feed]
    problems += [f'лента без издателя: {f}' for f in feed if f not in by_feed]
    domains = {p.stem for p in (ROOT / '_sources').glob('*.md') if '.' in p.stem}
    problems += [f'домен без издателя: {d}' for d in sorted(domains) if d not in by_site]
    titles = {}

    def art(path):
        if path not in titles:
            titles[path] = front((ROOT / path).read_text(encoding='utf-8'))['title']
        return f'[{titles[path]}](../{path})'

    changed = 0
    if not dry:
        OUT.mkdir(exist_ok=True)
    for p in pubs:
        own = sorted(cards[p['id']], key=lambda c: (c[0], c[1]), reverse=True)
        sites = [f'[{s}](../_sources/{s}.md)' if s in domains else f'[{s}](https://{s})' for s in p.get('sites', [])]
        t = head(p['name'], ['source', 'catalog'] + (['community'] if p['kind'] == 'community' else []),
                 p.get('added', '2026-12-26'))
        t += '[Книга](../README.md) · [Все издатели](README.md) · [Карточки источников](../_sources/README.md)\n\n'
        t += f"{p['who']}\n\n**Вид** · {KINDS[p['kind']][0]}  \n**Страна или язык** · {p['country']}"
        t += f"  \n**Сайты** · {' · '.join(sites)}\n\n" if sites else '\n\n'
        t += f"## Как читать\n\n{p['how']}\n\n"
        if p.get('access'):
            t += f"## Доступ\n\n{p['access']}\n\n"
        if p.get('feeds'):
            t += '## Ленты\n\nЕженедельный поиск читает их программой.\n\n| Лента | Темы | Особенности |\n| --- | --- | --- |\n'
            for f in (feed[x] for x in p['feeds'] if x in feed):
                notes = ['только записи об ИИ'] * bool(f.get('words')) + ['только со ссылками'] * bool(f.get('links_only'))
                notes += [f['note']] if f.get('note') else []
                topics = ', '.join(TOPICS[n] for n in f['topics'])
                t += f"| [{cell(f['name'])}]({f['url']}) | {topics} | {cell('; '.join(notes)) or '—'} |\n"
            t += '\n'
        t += f'## В книге · {len(own)}\n\n'
        if own:
            t += '| Дата | Источник | Разборы |\n| --- | --- | --- |\n'
            for date, cid, title, arts in own:
                links = '<br>'.join(cell(art(a)) for a in arts)
                t += f"| {date or '—'} | [{cell(title)}](../_sources/{cid}.md) | {links or '—'} |\n"
        else:
            t += 'Отдельных карточек пока нет.' + (' Ссылки собраны на страницах доменов.' if any(
                s in domains for s in p.get('sites', [])) else ' Издатель подключён к еженедельному поиску.') + '\n'
        changed += write(OUT / f"{p['id']}.md", t, dry)
        for _, cid, _, _ in own:
            body = text[cid]
            line = f"<!-- publisher -->\nИздатель · [{p['name']}](../publishers/{p['id']}.md)\n<!-- /publisher -->\n"
            body, n = re.subn(r'<!-- publisher -->\n.*?<!-- /publisher -->\n', lambda m: line, body, flags=re.S)
            if not n:
                mark = '<!-- source-ledger -->'
                body = body.replace(mark, line + '\n' + mark, 1) if mark in body else body.rstrip('\n') + '\n\n' + line
            changed += write(ROOT / f'_sources/{cid}.md', body, dry)
    count = Counter(p['kind'] for p in pubs)
    t = head('Издатели и авторы', ['source', 'catalog'])
    t += '[Книга](../README.md) · [Карточки источников](../_sources/README.md) · [Все домены](../_sources/DOMAINS.md)\n\n'
    t += (f'Кто пишет то, на что опирается книга: {plural(len(pubs), "издатель или автор", "издателя и автора", "издателей и авторов")}, '
          f'{plural(sum(map(len, cards.values())), "карточка", "карточки", "карточек")} источников и '
          f'{plural(len(feed), "лента", "ленты", "лент")}. На странице издателя сказано, кто это, насколько ему можно доверять и что из '
          'его публикаций разобрано.\n\n')
    t += '**Как пользоваться.** Издатель отвечает за свои слова, но не всегда за независимую проверку. Утверждение ' \
         'разработчика о своей модели сверяйте с оценщиком, новость из прессы — с первоисточником.\n\n'
    t += ' · '.join(f'[{KINDS[k][0]}](#{KINDS[k][0].lower().replace(" ", "-")}--{count[k]})' for k in KINDS if count[k]) + '\n\n'
    for k, (title, about) in KINDS.items():
        rows = [p for p in pubs if p['kind'] == k]
        if not rows:
            continue
        t += f'## {title} · {len(rows)}\n\n{about}\n\n| Издатель | Страна или язык | О чём | Карточек | Лент |\n| --- | --- | --- | ---: | ---: |\n'
        for p in sorted(rows, key=lambda p: (-len(cards[p['id']]), -len(p.get('feeds', [])), p['name'].lower())):
            t += (f"| [{cell(p['name'])}]({p['id']}.md) | {p['country']} | {cell(p['who'])} | {len(cards[p['id']]) or '—'} | "
                  f"{len(p.get('feeds', [])) or '—'} |\n")
        t += '\n'
    t += '## Проверяются вручную\n\nЭти сайты закрыты для программ или не ведут ленту. Отказ сайта не обходим.\n\n'
    t += '| Сайт | Почему |\n| --- | --- |\n' + ''.join(
        f"| [{cell(x['name'])}]({x['url']}) | {cell(x['reason'])} |\n" for x in feeds['by_hand'])
    t += '\n## Проверены и не подключены\n\nЧтобы не проверять их каждый раз заново.\n\n| Лента | Почему |\n| --- | --- |\n'
    t += ''.join(f"| [{cell(x['name'])}]({x['url']}) | {cell(x['reason'])} |\n" for x in reg['rejected'])
    t += '\n## Чего не хватает\n\n' + ''.join(f'- {x}\n' for x in reg['gaps'])
    t += ('\n## Как добавить издателя\n\n1. Впишите строку в [реестр](../_agent/publishers.json): кто это, как читать, сайты и ленты.\n'
          '2. Ленту добавьте в [список лент](../_agent/feeds.json).\n3. Запустите `python3 _agent/tools/publishers.py`. '
          'Программа назовёт карточки, ленты и домены, у которых издателя ещё нет.\n')
    changed += write(OUT / 'README.md', t, dry)
    problems += [f'страница без записи в реестре: {p.name}' for p in OUT.glob('*.md') if p.stem not in by_id and p.stem != 'README']
    print(f'publishers {len(pubs)}, cards {sum(map(len, cards.values()))}, feeds {len(feed)}, files changed {changed}')
    for x in problems:
        print('!', x)
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
