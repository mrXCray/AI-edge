"""Build Russian reference pages from saved OpenAPI documentation (docs.kie.ai). Run from the root of a checkout:

    python3 _agent/tools/openapi_ru.py --missing out.json [id ...]   # English text that has no translation yet
    python3 _agent/tools/openapi_ru.py --add done.json               # check translated text and store it
    python3 _agent/tools/openapi_ru.py [id ...]                      # write <original>.ru.md for jobs with status `ready`

The site publishes one OpenAPI file per page. Most sentences repeat from page to page, so the translation is kept
by paragraph in _agent/translations/openapi-ru.json (English → Russian) and every page is assembled from it.
Request samples, field names and code stay as published. A page with untranslated text is not written.
done.json has the shape of out.json with Russian text in the values. `--add` refuses a value that lost code, a link
or a number of the source text.
"""
import datetime, hashlib, json, re, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
A = ROOT / '_agent/translations'
MEMORY = A / 'openapi-ru.json'
SITE = 'https://docs.kie.ai'
TODAY = str(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date())
TYPES = {'string': 'строка', 'integer': 'целое число', 'number': 'число', 'boolean': 'да или нет', 'array': 'массив',
         'object': 'объект', 'null': 'null'}
NOTES = {'tip': 'Совет', 'note': 'Примечание', 'info': 'Примечание', 'warning': 'Внимание', 'danger': 'Внимание',
         'caution': 'Внимание', 'highlight': 'Важно', 'check': 'Готово'}
memory = json.loads(MEMORY.read_text(encoding='utf-8')) if MEMORY.is_file() else {}
missing = {}


def plain(text):
    """Apidog markup → Markdown: cards become links, callouts become quotes, site links become absolute."""
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    text = re.sub(r'</?(CardGroup|Columns?|Steps?|Tabs?|Accordion(Group)?|Frame)\b[^>]*>', '', text)

    def card(m):
        at = dict(re.findall(r'(\w+)="([^"]*)"', m.group(1)))
        body = ' '.join(m.group(2).split())
        link = f'[{at.get("title", "")}]({at["href"]})' if at.get('href') else at.get('title', '')
        return f'\n\n- {link}' + (f': {body}' if body else '') + '\n\n'
    text = re.sub(r'<Card\b([^>]*?)/?>(.*?)</Card>', card, text, flags=re.S)

    def note(m):
        title, body = (m.group(2) or m.group(3) or '').strip(), m.group(4).strip()
        head = f'**{title}**\n\n' if title else ''
        return f'\n\n\x01{m.group(1)}\n\n{head}{body}\n\n\x02\n\n'
    text = re.sub(r'^:::+ *(\w+)(?:\[([^\]]*)\]|[ \t]+([^\n]+))?[ \t]*$(.*?)^:::+ *$', note, text, flags=re.S | re.M)
    text = re.sub(r'\]\((/[^)\s]*)\)', lambda m: f']({SITE}{m.group(1)})', text)
    text = re.sub(r'<br ?/?>', '<br>', text)
    return text


def blocks(text):
    """Units of translation: a paragraph, one list item, a whole table. Code fences are separate."""
    out = []
    for i, part in enumerate(re.split(r'(^[ \t]*```.*?^[ \t]*```[ \t]*$)', text, flags=re.S | re.M)):
        if i % 2:
            out.append(('code', part.strip('\n')))
            continue
        for p in re.split(r'\n\s*\n', part):
            p = p.strip('\n').rstrip()
            if not p.strip():
                continue
            lines = p.split('\n')
            if re.match(r'\s*([-*•]|\d+[.)])\s', lines[0]):
                item = []
                for line in lines + [None]:
                    if line is None or (item and re.match(r'\s*([-*•]|\d+[.)])\s', line)):
                        out.append(('item', '\n'.join(item)))
                        item = []
                    if line is not None:
                        item.append(line)
            elif lines[0].lstrip().startswith('|'):
                out.append(('table', '\n'.join(x.strip() for x in lines)))
            else:
                for line in re.split(r'\n(?=\s*(?:[-*•]|\d+[.)])\s)|\n(?=\s*#{1,6} )|(?<=\n)(?=\|)', p):
                    s = line.strip('\n')
                    if re.match(r'\s*([-*•]|\d+[.)])\s', s):
                        out.append(('item', s))
                    elif re.match(r'\s*#{1,6} ', s) and '\n' in s:
                        head, rest = s.split('\n', 1)
                        out += [('text', head.strip()), ('text', rest.strip())]
                    elif s.strip():
                        out.append(('table' if s.lstrip().startswith('|') else 'text', s.strip()))
    return out


def translatable(s):
    s = re.sub(r'`[^`]*`|https?://\S+|\b[a-z]+(?:_[a-z0-9]+)+\b', '', s)
    return bool(re.search(r'[A-Za-z]{2,}|[一-龥]{2,}', s))


def tr(s):
    """Translate one unit. Leading list marker and indent stay outside of the memory."""
    m = re.match(r'^(\s*(?:[-*•]|\d+[.)])\s+|\s*#{1,6}\s+|\s*)(.*)$', s, re.S)
    head, body = m.groups()
    body = body.strip()
    if not translatable(body):
        return head + body
    if body in memory:
        return head + memory[body]
    missing[body] = missing.get(body, 0) + 1
    return head + body


def md(text, base=2):
    """A description as Russian Markdown. Headings are shifted so that the page has one tree."""
    if not isinstance(text, str) or not text.strip():
        return ''
    parts, quote, prev = [], None, None
    levels = [len(h) for h in re.findall(r'^\s*(#{1,6}) ', re.sub(r'```.*?```', '', text, flags=re.S), re.M)]
    shift = base - min(levels) if levels else 0
    for kind, s in blocks(plain(text)):
        if s.startswith('\x01'):
            quote = NOTES.get(s[1:].strip(), 'Примечание')
            continue
        if s.startswith('\x02'):
            quote = None
            continue
        if kind == 'code':
            r = s
        else:
            h = re.match(r'(#{1,6}) (.*)', s, re.S)
            r = '#' * min(6, max(2, len(h.group(1)) + shift)) + ' ' + tr(h.group(2)) if h else tr(s)
        if quote is not None:
            if quote:
                r = f'**{quote}.** {r}' if kind == 'text' else f'**{quote}.**\n\n{r}'
                quote = ''
                prev = None
            r = '\n'.join('> ' + x if x else '>' for x in r.split('\n'))
            if parts and parts[-1].startswith('> ') and prev == ('item', True) and kind == 'item':
                parts[-1] += '\n' + r
            elif parts and parts[-1].startswith('> ') and prev and prev[1]:
                parts[-1] += '\n>\n' + r
            else:
                parts.append(r)
        elif kind == 'item' and prev == ('item', False):
            parts[-1] += '\n' + r
        else:
            parts.append(r)
        prev = (kind, quote is not None)
    return '\n\n'.join(parts)


def merge(x, spec, depth=0):
    """Resolve $ref and allOf. Properties of all parts are put together."""
    if not isinstance(x, dict) or depth > 12:
        return x
    if '$ref' in x:
        from urllib.parse import unquote
        node = spec
        for k in x['$ref'].lstrip('#/').split('/'):
            node = node.get(unquote(k).replace('~1', '/'), {}) if isinstance(node, dict) else {}
        return merge({**node, **{k: v for k, v in x.items() if k != '$ref'}}, spec, depth + 1)
    if 'allOf' in x:
        out = {k: v for k, v in x.items() if k != 'allOf'}
        for part in x['allOf']:
            part = merge(part, spec, depth + 1)
            for k, v in part.items():
                if k == 'properties':
                    out['properties'] = {**out.get('properties', {}), **v}
                elif k == 'required':
                    out['required'] = [*out.get('required', []), *v]
                else:
                    out.setdefault(k, v)
        return out
    return x


def code(v):
    s = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)
    return '`` ' + s + ' ``' if '`' in s else f'`{s}`' if s else 'пустая строка'


def limits(x):
    out = []
    lo, hi = x.get('minimum', x.get('exclusiveMinimum')), x.get('maximum', x.get('exclusiveMaximum'))
    for a, b, unit in ((lo, hi, ''), (x.get('minLength'), x.get('maxLength'), ' знаков'), (x.get('minItems'), x.get('maxItems'), ' элементов')):
        if a is not None and b is not None:
            out.append(f'{a}–{b}{unit}' if a != b else f'ровно {a}{unit}')
        elif b is not None:
            out.append(f'до {b}{unit}')
        elif a is not None:
            out.append(f'от {a}{unit}')
    if x.get('multipleOf'):
        out.append(f'кратно {x["multipleOf"]}')
    return out


def field(name, x, spec, required, out, depth=0):
    x = merge(x, spec)
    if not isinstance(x, dict):
        return
    kinds = x.get('type')
    kinds = [kinds] if isinstance(kinds, str) else list(kinds or [])
    items = merge(x.get('items') or {}, spec) if 'array' in kinds else {}
    if items.get('type') and isinstance(items['type'], str) and items['type'] in TYPES:
        what = 'массив, элементы: ' + TYPES[items['type']]
    else:
        what = ' или '.join(TYPES.get(k, k) for k in kinds) or ('варианты ниже' if x.get('oneOf') or x.get('anyOf') else 'любое значение')
    meta = [what]
    if x.get('format') == 'uri' or items.get('format') == 'uri':
        meta.append('URL')
    if required is not None:
        meta.append('обязательное' if required else 'необязательное')
    meta += limits(x)
    if x.get('nullable'):
        meta.append('может быть null')
    if x.get('default') not in (None, '', [], {}):
        meta.append('по умолчанию ' + code(x['default']))
    if 'const' in x:
        meta.append('всегда ' + code(x['const']))
    block = [f'**`{name}`** · ' + ' · '.join(meta)] if name else [' · '.join(meta).capitalize()]
    text = md(x.get('description'), 5)
    if text:
        block.append(text)
    if (items.get('description') or '').strip() and items['description'].strip() != (x.get('description') or '').strip():
        block.append('Элемент массива. ' + md(items['description'], 5))
    for y in (x, items):
        named = [e for e in y.get('x-apidog-enum') or [] if (e.get('description') or '').strip() or (e.get('name') or '').strip()]
        if named:
            block.append('\n'.join(f'- {code(e["value"])}: ' + '. '.join(tr(t.strip()) for t in dict.fromkeys((e.get('name') or '', e.get('description') or '')) if t.strip())
                                   for e in y['x-apidog-enum'] if (e.get('description') or '').strip() or (e.get('name') or '').strip()))
            rest = [v for v in y.get('enum') or [] if v not in [e['value'] for e in named]]
            if rest:
                block.append('Другие значения: ' + ', '.join(code(v) for v in rest) + '.')
        elif y.get('enum') and y['enum'] != [y.get('const')]:
            block.append(('Значения: ' if len(y['enum']) > 1 else 'Значение: ') + ', '.join(code(v) for v in y['enum']) + '.')
    out.append('\n\n'.join(block))
    inner(name + '[]' if 'array' in kinds else name, items if 'array' in kinds else x, spec, out, depth, required is not None)


def inner(name, x, spec, out, depth=0, mark=True):
    if depth > 8:
        return
    need = x.get('required') if isinstance(x.get('required'), list) else []
    prefix = name + '.' if name else ''
    for k, v in (x.get('properties') or {}).items():
        field(prefix + k, v, spec, (k in need) if mark else None, out, depth + 1)
    options = [merge(o, spec) for o in x.get('oneOf') or x.get('anyOf') or []]
    options = [o for o in options if isinstance(o, dict) and (o.get('type') or o.get('properties') or o.get('description'))]
    for n, o in enumerate(options, 1):
        title = tr(o['title'].strip()) if (o.get('title') or '').strip() else ''
        head = f'Вариант {n} для `{name}`' if name else f'Вариант {n}'
        part = []
        field('', o, spec, None, part, depth + 1) if not o.get('properties') else inner(name, o, spec, part, depth + 1, mark)
        text = md(o.get('description'), 5) if o.get('properties') else ''
        out.append(f'*{head}' + (f': {title}' if title else '') + '*' + (f'\n\n{text}' if text else ''))
        out += part


def samples(media, title):
    out = []
    items = [(None, media['example'])] if 'example' in media else [
        (v.get('summary') or k, v.get('value')) for k, v in (media.get('examples') or {}).items()]
    for name, v in items:
        if v in (None, {}, []):
            continue
        name = None if name is None or re.fullmatch(r'\d+|Example|Success|example-\d+', str(name)) else tr(str(name).strip())
        body = v if isinstance(v, str) else json.dumps(v, ensure_ascii=False, indent=2)
        out.append(f'### {title}' + (f': {name}' if name else '') + f'\n\n```{"text" if isinstance(v, str) and not v.lstrip().startswith(("{", "[")) else "json"}\n{body.strip()}\n```')
    return out


def fields(schema, spec, mark):
    out, schema = [], merge(schema or {}, spec)
    top = md(schema.get('description'), 4)
    if top:
        out.append(top)
    if not schema.get('properties') and schema.get('type') == 'array':
        field('[]', schema.get('items') or {}, spec, None, out)
    else:
        inner('', schema, spec, out, 0, mark)
    return out


def page(spec, original_title):
    (path, ops), = spec['paths'].items()
    (method, op), = ops.items()
    title = tr((op.get('summary') or original_title).strip())
    out = [md(op.get('description'), 2)]
    server = next((s['url'] for s in spec.get('servers') or [] if s.get('url')), 'https://api.kie.ai')
    # The site repeats the note on keys in Chinese.
    english = lambda s: '\n\n'.join(p for p in s.split('\n\n') if not re.search('[一-龥]', p))
    auth = '\n\n'.join(md(english(s['description']), 4) for s in (spec.get('components', {}).get('securitySchemes') or {}).values() if s.get('description'))
    out.append(f'## Запрос\n\n`{method.upper()} {server.rstrip("/")}{path}` · тело запроса в JSON · авторизация `Authorization: Bearer <ключ API>`')
    if auth:
        out.append(auth)
    for p in op.get('parameters') or []:
        field(p['name'], {**(p.get('schema') or {}), 'description': p.get('description')}, spec, bool(p.get('required')), out)
    media = next(iter(op['requestBody']['content'].values()))
    out.append('### Поля запроса')
    out += fields(media.get('schema'), spec, True)
    out += samples(media, 'Пример запроса')
    out.append('## Ответ')
    for status, r in op['responses'].items():
        r = merge(r, spec)
        media = next(iter((r.get('content') or {}).values()), {})
        name = (r.get('x-apidog-name') or '').strip()
        text = md(r.get('description'), 4)
        body = fields(media.get('schema'), spec, False) + samples(media, 'Пример ответа')
        if len(op['responses']) > 1 or text:
            out.append(f'### HTTP {status}' + (f' · {tr(name)}' if name and name.lower() not in ('success', str(status)) else ''))
        if text:
            out.append(text)
        out += body
    for name, call in (op.get('callbacks') or {}).items():
        for url, ops in call.items():
            for x in ops.values():
                x = merge(x, spec)
                media = next(iter((x.get('requestBody', {}).get('content') or {}).values()), {})
                out.append('## Обратный вызов')
                head = tr(x['summary'].strip()) if (x.get('summary') or '').strip() else ''
                out.append((f'{head}. ' if head else '') + f'Сервис отправляет `POST` на адрес из `callBackUrl`. Имя события в схеме: `{name}`.')
                out.append(md(x.get('description'), 3))
                out += fields(media.get('schema'), spec, False) + samples(media, 'Пример обратного вызова')
                for status, r in (x.get('responses') or {}).items():
                    r = merge(r, spec)
                    text = md(r.get('description'), 4)
                    reply = fields(next(iter((r.get('content') or {}).values()), {}).get('schema'), spec, False)
                    if text or reply:
                        out.append(f'### Ответ вашего сервера: HTTP {status}' + (f'\n\n{text}' if text else ''))
                        out += reply
    return title, '\n\n'.join(x for x in out if x) + '\n'


def specs(ids):
    jobs = {j['id']: j for j in json.loads((A / 'jobs.json').read_text(encoding='utf-8'))['jobs']}
    for r in json.loads((A / 'capture.json').read_text(encoding='utf-8')):
        if not r.get('path', '').endswith('.original.md') or 'docs.kie.ai' not in r['source_url'] or ids and r['id'] not in ids:
            continue
        text = (ROOT / r['path']).read_text(encoding='utf-8')
        m = re.search(r'^```yaml\n(openapi:.*?)\n```', text, re.S | re.M)
        if m:
            h1 = re.search(r'^# (.*)$', text, re.M)
            yield r, jobs.get(r['id']), h1.group(1).strip() if h1 else r['id'], yaml.safe_load(m.group(1))


def lost(en, ru):
    """Code, links and numbers of the source that the translation does not have."""
    bad = [c for c in set(re.findall(r'`[^`\n]+`', en)) if c not in ru]
    bad += [u for u in set(re.findall(r'https?://[^\s)>\]"`]+', en)) if u.rstrip('.,;:') not in ru]
    clean = lambda s: re.sub(r'`[^`]*`|https?://\S+', ' ', s)
    norm = lambda s: re.sub(r'(?<=\d)[\s\u00a0\u202f,](?=\d{3}\b)', '', clean(s)).replace(',', '.')
    have = norm(ru)
    bad += [n for n in set(re.findall(r'\d+(?:\.\d+)?', norm(en))) if n not in have and n not in '012345']
    if en.count('|') and en.lstrip().startswith('|') and en.count('\n') != ru.count('\n'):
        bad.append('table rows')
    if not re.search('[а-яё]', ru, re.I) and not (ru.strip() == en.strip() and len(en.split()) <= 7):  # a bare name
        bad.append('no Russian text')
    return bad


def main(argv):
    if argv[:1] == ['--add']:
        done, bad = json.loads(Path(argv[1]).read_text(encoding='utf-8')), 0
        for en, ru in done.items():
            why = lost(en, ru)
            if why:
                bad += 1
                print('refused', why, '|', en[:90].replace('\n', ' '))
            else:
                memory[en] = ru.strip()
        MEMORY.write_text(json.dumps(dict(sorted(memory.items())), ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print('stored', len(done) - bad, 'refused', bad, 'in memory', len(memory))
        return bad
    out = None
    if argv[:1] == ['--missing']:
        out, argv = Path(argv[1]), argv[2:]
    written, waits = 0, 0
    for r, job, h1, spec in specs(set(argv)):
        before = len(missing)
        title, body = page(spec, h1)
        if out:
            continue
        if len(missing) > before:
            waits += 1
            print('untranslated text', len(missing) - before, r['id'], r['source_url'])
            continue
        if not job or job['status'] != 'ready' or (ROOT / job['destination']).exists():
            continue
        head = {'kind': 'translation', 'source_id': r['id'], 'source_card': job['source_card'], 'title': title,
                'original_title': h1, 'date': job.get('source_date'), 'added': TODAY, 'languages': ['en', 'ru'],
                'translation_scope': 'full', 'original_path': r['path'],
                'original_sha256': hashlib.sha256((ROOT / r['path']).read_bytes()).hexdigest(),
                'sources': [r['source_url']], 'tags': ['source', 'api', 'models'], 'translator': 'claude'}
        up = '../' * job['destination'].count('/')
        text = ('---\n' + yaml.safe_dump(head, allow_unicode=True, sort_keys=False, width=1000) + f'---\n\n# {title}\n\n'
                f'[Оригинал]({Path(r["path"]).name}) · [Источник]({up}{job["source_card"]}) · [Страница у поставщика]({r["source_url"]})\n\n'
                '> Примечание переводчика: страница собрана из схемы OpenAPI. Все описания переведены, поля представлены списком, '
                'служебные метки сайта опущены. Имена полей, значения и примеры запросов оставлены как у поставщика. '
                'Схема целиком есть в оригинале.\n\n' + re.sub(r'\n{3,}', '\n\n', body))
        (ROOT / job['destination']).write_text(text, encoding='utf-8')
        written += 1
    if out:
        out.write_text(json.dumps(missing, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
        print('to translate', len(missing), 'characters', sum(map(len, missing)), '→', out)
    else:
        print('written', written, 'waiting', waits)
    return bool(waits)


if __name__ == '__main__':
    sys.exit(bool(main(sys.argv[1:])))
