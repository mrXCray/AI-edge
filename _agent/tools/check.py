"""Проверка книги из корня репозитория. Python 3.10+ и PyYAML."""
from collections import Counter
from datetime import date
from pathlib import Path
from urllib.parse import unquote, urlsplit
from hashlib import sha256
import json
import multiprocessing
import re
import sys
import os
import yaml

ROOT = Path(__file__).resolve().parents[2]
tags = set(re.findall(r'^\| ([a-z][a-z-]+) \|', (ROOT / '_agent/TAGS.md').read_text(encoding='utf-8'), re.M))
seen, models, counts, errors = {}, {}, Counter(), []
FORMAT_FROM = '2026-12-21'  # разборы, добавленные позже, следуют _agent/ARTICLE.md
ARTICLE_PARTS = ('## Что произошло', '## Цифры и условия', '## Границы доказанного', '## Что проверить')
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

files = set()  # абсолютные пути файлов книги: ссылка на такой файл не требует обращения к диску

todo = []
for path in book_files():
    if not path.is_file() or '.git' in path.parts:
        continue
    name = path.relative_to(ROOT).as_posix()
    check(name.casefold() not in seen, 'конфликт регистра с ' + seen.get(name.casefold(), ''))
    seen[name.casefold()] = name
    files.add(str(path))
    check(path.suffix.lower() not in {'.zip','.7z','.rar','.tar','.tgz','.gz','.xz','.bz2','.zst'}, 'архив вместо открытых файлов')
    todo.append(path)

def inspect(paths):
    """Проверяет часть файлов. Возвращает ошибки, счётчики и модели этой части."""
    global name
    errors.clear(); counts.clear(); found = []
    for path in paths:
        name = path.relative_to(ROOT).as_posix()
        # Исходный файл издателя сохраняется без редактирования.
        if name.startswith('_documents/feeds/catalogs/') and path.suffix=='.md':continue
        if name.startswith('_documents/') and path.name.endswith(('.original.md', '.text.md')):
            continue  # Third-party text or its Markdown version. Integrity is verified against capture.json and assets.json below.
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
                if str(m.get('added')) > FORMAT_FROM or m.get('revised'):  # _agent/ARTICLE.md
                    main = re.sub(r'<!-- read -->.*?<!-- /read -->', '', text, flags=re.S).split('\n## Связанные материалы')[0]
                    for part in ARTICLE_PARTS:
                        check(re.search(r'^'+part+r'\s*$', main, re.M) is not None, 'нет раздела '+part)
                if str(m.get('added')) > FORMAT_FROM:
                    lead = re.sub(r'^#[^\n]*\n|^\d{4}-\d\d-\d\d · [^\n]*\n', '', main.strip(), count=2, flags=re.M)
                    check(len(re.findall(r'\w+', re.sub(r'\]\([^)]*\)', ']', lead))) >= 350, 'разбор короче 350 слов')
            if kind == 'model':
                for k in ('name','author','info_url','research','repositories','parameters','purpose','modalities','weights','history'):
                    check(k in m, 'нет '+k)
                mid = m.get('id',path.parent.name).casefold()
                found.append((mid, name))
                check(bool(m.get('sources')), 'нет источника модели')
            if kind == 'source':
                check(bool(m.get('sources')), 'не указан URL')
        text = re.sub(r'```.*?```|`[^`\n]*`','',text,flags=re.S)
        for ref in re.findall(r'\]\(([^)\n]+)\)',text):
            if ref.startswith(('http://','https://','#','mailto:')): continue
            q = os.path.normpath(f"{path.parent}/{unquote(ref.split('#')[0])}")
            if q not in files:
                q = Path(q).resolve()
                check(q.is_relative_to(ROOT) and q.is_file(), 'битая ссылка '+ref)
        for ref in re.findall(r'\[\[([^#|\]]+)',text):
            q = (ROOT/ref)
            check(q.is_file() or (ROOT/(ref+'.md')).is_file(), 'битая wikilink '+ref)
    return list(errors), Counter(counts), found

# Карточек моделей сотни тысяч, поэтому файлы читаются в нескольких процессах. Без fork (Windows) проверка идёт в одном.
parts = [todo[i:i+4000] for i in range(0, len(todo), 4000)]
before, totals, merged = list(errors), Counter(), []
if 'fork' in multiprocessing.get_all_start_methods():
    with multiprocessing.get_context('fork').Pool() as pool:
        results = pool.map(inspect, parts, chunksize=1)
else:
    results = [inspect(p) for p in parts]
for part_errors, part_counts, found in results:
    merged += part_errors
    totals += part_counts
    for mid, name in found:
        if mid in models: merged.append(f'{name} — повтор модели {mid}')
        models[mid] = name
errors[:] = before + merged
counts = totals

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
        if f.get('text_path'):
            t = ROOT/f['text_path']
            check(t.is_file() and sha256(t.read_bytes()).hexdigest()==f['text_sha256'], f['text_path'])
name = '_agent/translations/capture.json'
snapshots = {}
for rec in json.loads((ROOT/name).read_text(encoding='utf-8')):
    if not rec.get('path'):
        continue
    p=ROOT/rec['path']
    check(p.is_file() and p.stat().st_size==rec['bytes'] and sha256(p.read_bytes()).hexdigest()==rec['sha256'], rec['path'])
    if rec['path'].startswith('_documents/originals/'):snapshots[rec['path']]=rec['sha256']
    if rec.get('text_path'):
        t=ROOT/rec['text_path']
        check(t.is_file() and sha256(t.read_bytes()).hexdigest()==rec['text_sha256'], rec['text_path'])
    for old in rec.get('previous',[]):
        check((ROOT/old['path']).is_file() and sha256((ROOT/old['path']).read_bytes()).hexdigest()==old['sha256'], old['path'])
        snapshots[old['path']]=old['sha256']
actual={q.relative_to(ROOT).as_posix() for q in (ROOT/'_documents/originals').rglob('*.original.*') if q.is_file()}
check(actual==set(snapshots),'проверьте состав снимков')
name='_agent/translations/hours.tsv'
for row in (ROOT/name).read_text().splitlines()[1:]:
    src,blob,n,digest=row.split()
    p=ROOT/'_documents/feeds/hours'/Path(src).name
    check(p.is_file() and p.stat().st_size==int(n) and sha256(p.read_bytes()).hexdigest()==digest,src)
name = '_agent/translations/jobs.json'
jobs=json.loads((ROOT/name).read_text(encoding='utf-8'))['jobs']
check(len(jobs)==len({j['id'] for j in jobs}), 'повтор ID')
for job in jobs:
    key=job['id']
    check((ROOT/job['source_card']).is_file(),key+' — нет карточки')
    if job['status']=='stopped':
        doc=ROOT/(job.get('original_path') or '')
        check(doc.is_file() and sha256(doc.read_bytes()).hexdigest()==job.get('sha256'),key+' — проверьте оригинал')
        check(not job.get('delivery') and job.get('note'),key+' — у остановленного перевода нужна причина и пустой delivery')
    elif job['status']=='ready':
        doc=ROOT/(job.get('original_path') or '')
        check(doc.is_file() and sha256(doc.read_bytes()).hexdigest()==job.get('sha256'),key+' — проверьте оригинал')
        check(job.get('delivery')=='_translations/inbox/'+key+'.ru.md' and job.get('destination'),key+' — проверьте назначение')
    elif job['status']=='translated' and job.get('existing_translation'):
        t=ROOT/job['existing_translation']
        check(t.is_file(),key+' — нет перевода')
        if t.is_file() and job.get('existing_scope') in ('full','partial'):
            meta=yaml.safe_load(t.read_text(encoding='utf-8').split('---\n',2)[1])
            check(meta.get('source_id')==key and meta.get('original_sha256')==job.get('sha256'),key+' — перевод не совпадает с оригиналом')
            check(not job.get('delivery'),key+' — delivery после приёмки')
    else:
        check(not job.get('delivery'),key+' — преждевременная передача')
name='_sources/DOMAINS.md'
tables={}
for card in (ROOT/'_sources').glob('*.md'):
    data=yaml.safe_load(card.read_text(encoding='utf-8').split('---\n',2)[1])
    if data.get('kind')!='source':continue
    for url in data['sources']:
        domain=urlsplit(url).hostname
        if domain not in tables:
            tables[domain]=(ROOT/'_sources'/(domain+'.md')).read_text(encoding='utf-8')
        escaped=url.replace('(','%28').replace(')','%29').replace('|','%7C').replace(' ','%20')
        check(']('+escaped+')' in tables[domain],card.name+' — отсутствует в таблице '+domain)
import newsfeed
name=newsfeed.OUT
for problem in newsfeed.problems():
    check(False,problem)
print(dict(counts), 'errors',len(errors))
for error in errors[:30]:
    print(error,file=sys.stderr)
sys.exit(bool(errors))
