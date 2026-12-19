"""Проверка книги из корня репозитория. Python 3.10+ и PyYAML."""
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit
from hashlib import sha256
import json
import re
import sys
import os
import yaml

ROOT = Path(__file__).resolve().parents[2]
tags = set(re.findall(r'^\| ([a-z][a-z-]+) \|', (ROOT / '_agent/TAGS.md').read_text(encoding='utf-8'), re.M))
seen, models, counts, errors = {}, {}, Counter(), []
def check(ok, detail):
    if not ok:
        errors.append(f'{name} — {detail}')

def valid_date(s):
    try:
        return str(date.fromisoformat(str(s))) == str(s)
    except ValueError:
        return False

def book_files():
    for folder, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in ('.git','.obsidian','.trash','__pycache__')]
        for item in names:
            yield Path(folder)/item

for path in book_files():
    if not path.is_file() or '.git' in path.parts:
        continue
    name = path.relative_to(ROOT).as_posix()
    check(name.casefold() not in seen, 'конфликт регистра с ' + seen.get(name.casefold(), ''))
    seen[name.casefold()] = name
    check(path.suffix.lower() not in {'.zip','.7z','.rar','.tar','.tgz','.gz','.xz','.bz2','.zst'}, 'архив вместо открытых файлов')
    # Исходный файл издателя сохраняется без редактирования.
    if path.suffix != '.md' or (name.startswith('_llms/') and path.name == 'readme.md'):
        continue
    text = path.read_text(encoding='utf-8')
    if name.startswith(('articles/', 'weeks/', '_sources/', 'catalog/')) or (name.startswith('_llms/') and path.name == 'index.md'):
        check(text.startswith('---\n') and '\n---\n' in text, 'нет YAML')
    if text.startswith('---\n'):
        try:
            data, text = text[4:].split('\n---\n',1)
            m = yaml.load(data, Loader=getattr(yaml, 'CSafeLoader', yaml.SafeLoader))
            if not isinstance(m, dict):
                raise ValueError('ожидался словарь')
        except (ValueError, yaml.YAMLError) as e:
            errors.append(f'{name} — {e}')
            continue
        kind = m.get('kind', 'unknown')
        counts[kind] += 1
        check(valid_date(m.get('added')), 'added не в ISO 8601')
        check(isinstance(m.get('tags'),list) and bool(m['tags']) and not set(m['tags'])-tags, 'теги вне словаря')
        check(isinstance(m.get('sources'),list) and all(urlsplit(s).scheme in ('https','http') and urlsplit(s).netloc for s in m['sources']), 'проверьте источники')
        if kind == 'article':
            check(valid_date(m.get('date')) and bool(m.get('sources')), 'дата или источники')
            check(str(m.get('date')) <= str(m.get('added')), 'будущее событие')
            for model in m.get('models', []):
                check('_llms/'+model+'/index.md' in text, 'нет ссылки на '+model)
        if kind == 'model':
            for k in ('name','author','info_url','research','repositories','parameters','purpose','modalities','weights','history'):
                check(k in m, 'нет '+k)
            mid = m.get('id',path.parent.name).casefold()
            check(mid not in models, 'повтор модели '+mid)
            models[mid]=name
            check(bool(m.get('sources')), 'нет источника модели')
        if kind == 'source':
            check(bool(m.get('sources')), 'не указан URL')
    text = re.sub(r'```.*?```|`[^`\n]*`','',text,flags=re.S)
    for ref in re.findall(r'\]\(([^)\n]+)\)',text):
        if ref.startswith(('http://','https://','#','mailto:')): continue
        q = (path.parent/unquote(ref.split('#')[0])).resolve()
        check(q.is_relative_to(ROOT) and q.is_file(), 'битая ссылка '+ref)
    for ref in re.findall(r'\[\[([^#|\]]+)',text):
        q = (ROOT/ref)
        check(q.is_file() or (ROOT/(ref+'.md')).is_file(), 'битая wikilink '+ref)

name = '_llms/hf/days.json'
manifest = json.loads((ROOT/name).read_text(encoding='utf-8'))
total = 0
for day, item in manifest['dates'].items():
    name = '_llms/hf/' + day + '/README.md'
    page = (ROOT/name).read_text(encoding='utf-8')
    paths = re.findall(r'\]\(([0-9a-f]{2}/[^/]+/index\.md)\)', page)
    check(len(paths) == len(set(paths)) == item['n'], 'нарушен состав дневного каталога')
    total += len(paths)
check(total == manifest['direct'] == manifest['new'], 'проверьте итоги дней')
check(total == sum(p.startswith('_llms/hf/') for p in models.values()), 'число файлов и ссылок каталога различается')
name = '_agent/assets.json'
if (ROOT/name).exists():
    for f in json.loads((ROOT/name).read_text(encoding='utf-8')):
        p = ROOT/f['path']
        check(p.is_file() and sha256(p.read_bytes()).hexdigest()==f['sha256'], f['path'])
print(dict(counts), 'errors',len(errors))
for error in errors[:30]:
    print(error,file=sys.stderr)
sys.exit(bool(errors))
