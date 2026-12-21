"""Build the Obsidian source tables from editorial records. Run from a complete checkout.
Manual access overrides in _agent/translations/access.json are keyed by URL.
Keys: paid (true/false/null), note, checked (ISO), evidence (URL), login (true/false).
"""
from pathlib import Path
from urllib.parse import urlsplit
from collections import defaultdict, Counter
import json,re,yaml
ROOT=Path(__file__).resolve().parents[2]
S=ROOT/'_sources'
A=ROOT/'_agent/translations'
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def front(p):return yaml.load(p.read_text(encoding='utf-8').split('---\n',2)[1],Loader=getattr(yaml,'CSafeLoader',yaml.SafeLoader))
def clean(s):return ' '.join(s.split()).replace('|',r'\|').replace('[','〔').replace(']','〕')
def address(s):return s.replace('(','%28').replace(')','%29').replace('|','%7C').replace(' ','%20')
def host(u):
    h=urlsplit(u).hostname
    assert h and re.fullmatch('[a-z0-9.-]+',h) and '..' not in h and '.' in h
    return h
def link(title,url):return '['+clean(title)+']('+address(url)+')'
def write(p,title,lines):
    added=front(p)['added'] if p.exists() else today
    if p.exists() and front(p).get('generated_by')!='domains.py':raise RuntimeError('manual file: '+str(p))
    header={'kind':'index','title':title,'added':str(added),'sources':[],'tags':['source','catalog'],'generated_by':'domains.py'}
    p.write_text('---\n'+yaml.safe_dump(header,allow_unicode=True,sort_keys=False)+'---\n\n# '+title+'\n\n'+'\n'.join(lines).rstrip()+'\n',encoding='utf-8')
access=read(A/'access.json')
today=access['checked']
sources={p.stem:front(p) for p in sorted(S.glob('*.md')) if front(p).get('kind')=='source'}
jobs={j['id']:j for j in read(A/'jobs.json')['jobs']}
records={r['source_url']:r for r in read(A/'capture.json')}
files=defaultdict(list)
for item in read(ROOT/'_agent/assets.json'):files[item['url']].append(item)
cards=defaultdict(list)
titles={}
other={}
datasets=set()
def add(u,title,ref=None):
    titles.setdefault(u,title)
    if ref:other.setdefault(u,ref)
for k,x in sources.items():
    for u in x['sources']:
        cards[u].append(k)
        if k in ('cv','nlp','hf','hours'):
            add(u,u.split('/')[-1] if k!='hours' else x['title'])
            datasets.add(u)
        elif k in jobs and jobs[k]['source_url']==u:titles[u]=x['title']
        else:add(u,urlsplit(u).path.strip('/').split('/')[-1] or host(u))
for u,f in files.items():add(u,f[0]['path'].split('/')[-2]+' / '+u.split('/')[-1])

for section in ['articles/*/*.md','weeks/*.md','catalog/*/*.md','_documents/*.ru.md']:
    for p in sorted(ROOT.glob(section)):
        for u in front(p).get('sources',[]):
            if u not in titles:
                add(u,urlsplit(u).path.strip('/').split('/')[-1],p)
                if section.startswith('catalog/'):datasets.add(u)
        if section.startswith('articles/'):
            for u in re.findall(r'\]\((https?://[^)\s]+)\)',p.read_text(encoding='utf-8')):
                add(u,u.split('/')[-1] or host(u),p)
# Include supplementary editorial URLs, such as a portal linked from an article's source card.
for k in sources:
    page=(S/(k+'.md')).read_text(encoding='utf-8').split('<!-- source-ledger -->')[0]
    for u in re.findall(r'\]\((https?://[^)\s]+)\)',page):
        if k not in cards[u]:cards[u].append(k)
        add(u,u.split('/')[-1] or host(u))
# The raw model feed remains in its existing daily indexes. Include all individually edited cards.
for p in sorted(ROOT.glob('_llms/*/index.md')):
    x=front(p)
    if x.get('status')=='catalog':continue
    for u in set(x.get('sources',[]))|set(re.findall(r'\]\((https?://[^)\s]+)\)',p.read_text(encoding='utf-8'))):
        if '/GHLists/new-huggingface-models/blob/' in u:continue
        add(u,x['name']+' · '+(urlsplit(u).path.split('/')[-1] or host(u)),p)
for u,c in records.items():add(u,c.get('page_title') or u.split('/')[-1])
csv={}
for p in sorted(ROOT.glob('catalog/models/hours-*.md')):
    for day,h,u in re.findall(r'\| (\d{4}-\d\d-\d\d) \| \[([\d:]+)\]\((https://github\.com/[^)]+\.csv)\)',p.read_text(encoding='utf-8')):
        csv[u]=(day,h,p)
for u in csv:titles.pop(u,None)
# A README on the Hub and the raw URL are two views of the same upstream text.
for c in list(records.values()):
    raw=c.get('retrieved_from','')
    alt=raw.replace('/raw/main/README.md','/blob/main/README.md')
    if alt!=raw and alt in titles and alt not in records:records[alt]=c
def local(u):
    if u in files:return [f['path'] for f in files[u]]
    return [records[u]['path']] if records.get(u,{}).get('path') else []
job_by_url={j['source_url']:j for j in jobs.values()}
def companions(u):
    """Markdown version of a PDF and an accepted Russian translation, as (label, path) pairs."""
    out=[]
    item=records.get(u) or (files[u][0] if u in files else {})
    if item.get('text_path'):out.append(('Markdown',item['text_path']))
    j=jobs.get(records.get(u,{}).get('id')) or job_by_url.get(u) or {}
    t=j.get('existing_translation')
    if j.get('status')=='translated' and t and (ROOT/t).is_file():
        out.append(('Перевод' if j.get('existing_scope')!='partial' else 'Перевод части',t))
    return out
def reason(c):
    if not c.get('attempts'):return ''
    s=c['attempts'][-1]['result']
    return {'short_or_empty':'Текст не извлечён','partial_response':'Неполный ответ','URLError':'Ошибка соединения','http_401':'HTTP 401, нужна авторизация','http_403':'HTTP 403, доступ отклонён','http_404':'HTTP 404, адрес не найден'}.get(s,s)
def row(u):
    c=records.get(u,{})
    override=access['overrides'].get(u,{})
    saved=local(u)
    status=jobs.get(c.get('id'),{}).get('status')
    dt=(files[u][0]['added'] if u in files else c.get('retrieved_at','')[:10] or ('2026-12-19' if u in datasets else '—'))
    if c.get('retrieved_at'):
        from datetime import datetime
        from zoneinfo import ZoneInfo
        dt=str(datetime.fromisoformat(c['retrieved_at']).astimezone(ZoneInfo('Europe/Moscow')).date())
    dt=override.get('checked',c.get('checked',dt))
    paid=override.get('paid',False if saved or u in datasets else None)
    if paid is True:assert override.get('evidence') or override.get('note')
    pay={True:'Да',False:'Нет',None:'Неизвестно'}[paid]
    if override.get('login'):pay+=' · вход'
    title=link(override.get('title',titles[u]),u)
    if c.get('retrieved_from') and c['retrieved_from']!=u:title+=' · '+link('файл у автора',c['retrieved_from'])
    refs=' · '.join(link(k,k+'.md') for k in cards[u])
    if not refs and u in other:refs=link('в книге','../'+other[u].relative_to(ROOT).as_posix())
    if not refs and u in files:refs=link('вложения','../_agent/assets.json')
    note=''
    if saved:
        if c.get('pages'):label='PDF, '+str(c['pages'])+' стр.'
        elif c.get('format')=='web_text':label='Снимок страницы'
        elif c.get('format')=='source_data':label=Path(saved[0]).suffix.upper()[1:]
        elif c.get('format') in ('directory','repository','civitai'):label='Метаданные JSON'
        elif c:label='Markdown'
        else:label=Path(saved[0]).name
        if status=='partial':label='Частично'
        repo=' · '.join([link(label if not i else 'копия '+str(i+1),'../'+p) for i,p in enumerate(saved)]+[link(a,'../'+b) for a,b in companions(u)])
        if status in ('ready','translated'):note='Полный текст' if status=='ready' else 'Есть перевод'
        elif status=='catalog':note='Каталог'
        elif c.get('format')=='markdown':note='Документация'
        elif c.get('format')=='source_data':note='Исходные данные'
        elif c.get('format')=='directory':note='Список файлов'
        elif c.get('format')=='repository':note='Описание репозитория'
        elif c.get('format')=='civitai':note='Только основные поля модели'
        elif c and c.get('format')=='web_text':note='Полнота не проверена'
    else:
        repo='Нет'
        note=reason(c) or ('Данные импортированы' if u in datasets else 'Ссылка на ресурс')
    note=clean(override.get('note',note))
    if override.get('evidence'):note+=' '+link('основание',override['evidence'])
    return f'| {title} | {repo} | {pay} | {note} | {refs or "—"} | {dt} |', bool(saved),paid
hosts=defaultdict(list)
for u in sorted(titles):hosts[host(u)].append(u)
def daily(glob):
    return ' · '.join(link(p.stem if p.name!='README.md' else p.parent.name,'../'+p.relative_to(ROOT).as_posix()) for p in sorted(ROOT.glob(glob)))
summary=[]
totals=Counter()
for h,urls in sorted(hosts.items()):
    rows=[];cnt=Counter()
    for u in urls:
        line,saved,pay=row(u)
        cnt.update(total=1,saved=int(saved),paid=int(pay is True),unknown=int(pay is None),failed=int(not saved and u in records))
        rows.append((saved,pay is not True,line))
    lines=['[Все домены](DOMAINS.md) · [Карточки источников](README.md)','',
           'В названии открывается исходный адрес. В колонке «В Git» открывается сохранённый файл. Дата относится к проверке доступа или получению копии.','',
           '| Материал | В Git | Платный доступ | Примечание | Связь | Дата |','| --- | --- | --- | --- | --- | --- |']
    lines.extend(line for _,__,line in sorted(rows))
    if h=='github.com':
        lines+=['','## Исходные CSV из GHLists','','Файлы прочитаны без оплаты и проверены по Git SHA. В книге сохранены результаты импорта. Для каждой строки доступны исходный CSV и журнал обработки.','',
                '| Окно UTC и ссылка на CSV | В Git | Платный доступ | Журнал |','| --- | --- | --- | --- |']
        for u,(day,hour,p) in sorted(csv.items()):
            loc='_documents/feeds/hours/'+u.split('/')[-1]
            copied=(ROOT/loc).is_file()
            cnt.update(saved=int(copied))
            lines.append('| '+link(day+' '+hour,u)+' | '+(link('CSV','../'+loc) if copied else 'Нет')+' | Нет | '+link(p.stem[-3:],'../'+p.relative_to(ROOT).as_posix())+' |')
        cnt.update(total=len(csv))
    if h in ('arxiv.org','huggingface.co','github.com'):
        lines+=['','## Записи массового каталога','','Вне таблицы выше для записей каталога по умолчанию сохранены только метаданные. Платность полного текста неизвестна. Ссылки на отдельные работы, код и модели открываются из указателей ниже.','']
        if h!='huggingface.co':lines+=['**Работы и код по дням**','',daily('catalog/papers/????-??-??.md'),'']
        if h=='huggingface.co':lines+=['**Модели по неделям**','',daily('catalog/models/????-W??.md'),'','**Импорт по дням**','',daily('_llms/hf/*/README.md')]
    write(S/(h+'.md'),h,lines)
    totals.update(cnt)
    summary.append('| '+link(h,h+'.md')+' | '+' | '.join(str(cnt[k]) for k in ('total','saved','failed','paid','unknown'))+' |')
lines=['[Книга](../README.md) · [Карточки](README.md) · [Передача переводов](../_agent/TRANSLATIONS.md) · [Журнал загрузок](../_agent/translations/capture.json)','',
       f"На {today} в реестре {totals['total']} адресов по {len(hosts)} доменам. Ссылок с локальным файлом, включая метаданные — {totals['saved']}. Неудачных загрузок — {totals['failed']}. В число адресов входят {len(csv)} исходных CSV из GHLists.",'',
       'Ссылка на домен открывает его таблицу. В ней название ведёт к издателю, а имя файла открывает локальную копию. Два адреса одной работы могут вести к одному PDF. Снимок веб-страницы может быть неполным. У страниц репозиториев и списков файлов сохранены метаданные. Веса моделей не скачивались.','','«Платный доступ» относится к чтению материала. «Нет» означает, что при получении оплата не требовалась. Стоимость API, лицензии и весов модели учитывается отдельно. При ошибке сети, HTTP 401 или 403 платность остаётся неизвестной без дополнительных подтверждений.','',
       '| Домен | Адреса | С копией | Ошибки загрузки | Платные | Платность неизвестна |','| --- | ---: | ---: | ---: | ---: | ---: |',*summary,'| **Всего** | '+' | '.join(str(totals[k]) for k in ('total','saved','failed','paid','unknown'))+' |','',
       '## Границы учёта','','В таблицах учтены использованные публикации, ссылки из карточек источников, справочные страницы редакционных карточек моделей, вложения и входные файлы каталогов. Ссылки из очереди поиска попадают сюда после использования. Для массовой библиографии и реестра моделей ссылки на каждую запись остаются в существующих указателях [arXiv](arxiv.org.md), [кода](github.com.md) и [Hugging Face](huggingface.co.md). Они не входят в итог адресов выше.']
write(S/'DOMAINS.md','Материалы по доменам',lines)
for k,x in sources.items():
    p=S/(k+'.md')
    before,_,tail=p.read_text(encoding='utf-8').partition('<!-- source-ledger -->')
    old=before.rstrip()
    extra=tail.partition('<!-- /source-ledger -->')[2]
    us=sorted(u for u,ids in cards.items() if k in ids)
    links=[link(h,h+'.md') for h in sorted(set(map(host,us)))]
    for u in us:
        if not local(u):continue
        loc=local(u)[0]
        if '](../'+loc+')' in old:continue
        label=Path(loc).suffix[1:].upper() if loc.endswith(('.json','.csv','.pdf')) else 'Снимок' if records.get(u,{}).get('format')=='web_text' else 'Markdown'
        links.append(link(label+' · '+(titles[u] if len(us)>1 else k),'../'+loc))
        links.extend(link(a+' · '+(titles[u] if len(us)>1 else k),'../'+b) for a,b in companions(u) if '](../'+b+')' not in old)
    p.write_text(old+'\n\n<!-- source-ledger -->\n## Копии и доступ\n\n'+' · '.join(links)+'\n<!-- /source-ledger -->'+(extra or '\n'),encoding='utf-8')
print(dict(totals,hosts=len(hosts),csv=len(csv)))

# Keep article links usable offline, preserving manually written notes.
for p in sorted(ROOT.glob('articles/*/*.md')):
    text=p.read_text(encoding='utf-8')
    before,_,tail=text.partition('<!-- local-sources -->')
    after=tail.partition('<!-- /local-sources -->')[2]
    lines=[]
    for u in dict.fromkeys(front(p)['sources']):
        paths=local(u)
        rec=records.get(u,{})
        title=access['overrides'].get(u,{}).get('title',titles.get(u,host(u)))
        if paths:
            lab='Снимок страницы' if rec.get('format')=='web_text' else Path(paths[0]).suffix.upper()[1:]
            if jobs.get(rec.get('id'),{}).get('status')=='partial':lab='Фрагмент'
            line=link(title,'../../'+paths[0])+' · '+lab+''.join(' · '+link(a,'../../'+b) for a,b in companions(u))
        else:
            line=link(title,u)+' · копии нет, '+(reason(rec) or 'нужна проверка')
        lines.append('- '+line+' · '+link(host(u),'../../_sources/'+host(u)+'.md'))
    p.write_text(before.rstrip()+'\n\n<!-- local-sources -->\n## Локальные копии источников\n\n'+'\n'.join(lines)+'\n<!-- /local-sources -->'+(after or '\n'),encoding='utf-8')
