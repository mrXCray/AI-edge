"""Add new sources to the Obsidian tables by domain. Run from a complete checkout.

    python3 _agent/tools/domains.py --dry-run  # show the lines that would be added or replaced
    python3 _agent/tools/domains.py

Existing rows, notes and links are kept: the script adds rows for new addresses, replaces a row whose
copy was missing and is now saved, and appends a link when a newer edition is saved. DOMAINS.md is counted
from the resulting tables. Nothing is written when any file would lose a link. Safe to repeat.

Manual access overrides in _agent/translations/access.json are keyed by URL.
Keys: paid (true/false/null), note, checked (ISO), evidence (URL), login (true/false).
"""
from pathlib import Path
from urllib.parse import urlsplit
from collections import defaultdict, Counter
import datetime,json,re,sys,yaml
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
DRY='--dry-run' in sys.argv
today=str(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date())
out={}
def current(p):return out[p] if p in out else p.read_text(encoding='utf-8') if p.exists() else ''
def targets(text):return set(re.findall(r'\]\(([^)\s]+)\)',text))
def new_page(title,lines):
    header={'kind':'index','title':title,'added':today,'sources':[],'tags':['source','catalog'],'generated_by':'domains.py'}
    return '---\n'+yaml.safe_dump(header,allow_unicode=True,sort_keys=False)+'---\n\n# '+title+'\n\n'+'\n'.join(lines).rstrip()+'\n'
access=read(A/'access.json')
sources={p.stem:front(p) for p in sorted(S.glob('*.md')) if front(p).get('kind')=='source'}
jobs={j['id']:j for j in read(A/'jobs.json')['jobs']}
captured=read(A/'capture.json')
records={r['source_url']:r for r in captured}
editions=defaultdict(set)  # every saved file of an address, earlier editions included
for r in captured:
    editions[r['source_url']].update(x['path'] for x in [r,*r.get('previous',[])] if x.get('path'))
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
    """Saved files of an address: the captured document first, then attachments."""
    first=[records[u]['path']] if records.get(u,{}).get('path') else []
    return first+[f['path'] for f in files.get(u,[]) if f['path'] not in first]
versions={x['path']:x['text_path'] for x in captured+[f for fs in files.values() for f in fs] if x.get('path') and x.get('text_path')}
translated={}
for j in jobs.values():
    t=j.get('existing_translation')
    if j.get('status')=='translated' and t and (ROOT/t).is_file():
        for path in [j.get('original_path'),*j.get('also_at',[])]:translated[path]=('Перевод части' if j.get('existing_scope')=='partial' else 'Перевод',t)
def companions(u):
    """Markdown version of a PDF and an accepted Russian translation, as (label, path) pairs."""
    pairs=[]
    for path in local(u):
        pairs+=[('Таблицы' if versions[path].endswith('.tables.text.md') else 'Markdown',versions[path])] if path in versions else []
        pairs+=[translated[path]] if path in translated else []
    return list(dict.fromkeys(pairs))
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
        if c.get('path','').endswith('.pdf') and not c.get('pages'):label='PDF'
        elif c.get('pages'):label='PDF, '+str(c['pages'])+' стр.'
        elif c.get('format')=='web_text':label='Снимок страницы'
        elif c.get('format')=='source_data':label=Path(saved[0]).suffix.upper()[1:]
        elif c.get('format') in ('directory','repository','civitai'):label='Метаданные JSON'
        elif c:label='Markdown'
        else:label=Path(saved[0]).name
        if status=='partial':label='Частично'
        repo=' · '.join([link(label if not i else 'копия '+str(i+1),'../'+p) for i,p in enumerate(saved)]+[link(a,'../'+b) for a,b in companions(u)])
        if status in ('ready','translated','stopped'):note='Есть перевод' if status=='translated' else 'Полный текст'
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
    return [link(p.stem if p.name!='README.md' else p.parent.name,'../'+p.relative_to(ROOT).as_posix()) for p in sorted(ROOT.glob(glob))]
def cells(line):return [x.strip() for x in re.split(r'(?<!\\)\|',line)[1:-1]]
def table(lines,head):
    """First and last line numbers of the rows under a table header."""
    i=next(n for n,x in enumerate(lines) if x.startswith(head))+2
    j=i
    while j<len(lines) and lines[j].startswith('|'):j+=1
    return i,j
def merge(lines,head,items):
    """Add rows for (address, generated row, saved path or None) and keep the rows that are there."""
    i,j=table(lines,head)
    rows=lines[i:j]
    where={u:n for n,row in enumerate(rows) for u in targets(cells(row)[0])}
    fresh=[]
    for u,line,path in items:
        n=where.get(address(u))
        if n is None:
            fresh.append(line)
            where.update({x:len(rows)+len(fresh)-1 for x in targets(cells(line)[0])})
        elif path and n<len(rows):
            row=rows[n]
            if cells(row)[1]=='Нет':
                kept=[x for x in targets(row) if x not in targets(line)]
                rows[n]=line if not kept else line[:-2]+' · '+' · '.join('['+(host(x) if '://' in x else x)+']('+x+')' for x in kept)+' |'
            elif '](../'+path+')' not in row and records.get(u,{}).get('path')==path:
                parts=re.split(r'(?<!\\)\|',row)
                parts[2]=parts[2].rstrip()+' · '+link('Редакция '+records[u].get('retrieved_at','')[:10],'../'+path)+' '
                rows[n]='|'.join(parts)
    lines[i:j]=rows+fresh
def extend(lines,title,links):
    """Append the missing links to the line under a bold title."""
    n=next(n for n,x in enumerate(lines) if x==title)+2
    have=targets('\n'.join(lines))
    add=[x for x in links if not targets(x)<=have]
    if add:lines[n]=' · '.join([lines[n],*add])
HEAD='| Материал |'
HOURS='| Окно UTC и ссылка на CSV |'
def hour_rows():
    for u,(day,hour,p) in sorted(csv.items()):
        loc='_documents/feeds/hours/'+u.split('/')[-1]
        copied=(ROOT/loc).is_file()
        yield u,'| '+link(day+' '+hour,u)+' | '+(link('CSV','../'+loc) if copied else 'Нет')+' | Нет | '+link(p.stem[-3:],'../'+p.relative_to(ROOT).as_posix())+' |',loc if copied else None
SECTIONS={'arxiv.org':[('**Работы и код по дням**','catalog/papers/????-??-??.md')],'github.com':[('**Работы и код по дням**','catalog/papers/????-??-??.md')],
          'huggingface.co':[('**Модели по неделям**','catalog/models/????-W??.md'),('**Импорт по дням**','_llms/hf/*/README.md')]}
summary=[]
totals=Counter()
manual={p.stem for p in S.glob('*.md') if p.name!='DOMAINS.md' and front(p).get('generated_by')=='domains.py'}
for h in sorted(set(hosts)|manual):
    p=S/(h+'.md')
    if p.exists() and h not in manual:raise RuntimeError('manual file: '+str(p))
    items=[]
    for u in hosts.get(h,[]):
        line,saved,pay=row(u)
        items.append((not saved,pay is True,line,u))
    items=[(u,line,(local(u) or [None])[0]) for _,__,line,u in sorted(items)]
    if p.exists():text=current(p)
    else:
        lines=['[Все домены](DOMAINS.md) · [Карточки источников](README.md)','',
               'В названии открывается исходный адрес. В колонке «В Git» открывается сохранённый файл. Дата относится к проверке доступа или получению копии.','',
               HEAD+' В Git | Платный доступ | Примечание | Связь | Дата |','| --- | --- | --- | --- | --- | --- |']
        text=new_page(h,lines)
    lines=text.rstrip('\n').split('\n')
    merge(lines,HEAD,items)
    if h=='github.com':merge(lines,HOURS,list(hour_rows()))
    for title,glob in SECTIONS.get(h,[]):extend(lines,title,daily(glob))
    out[p]='\n'.join(lines)+'\n'
    cnt=Counter()
    i,j=table(lines,HEAD)
    for x in lines[i:j]:
        c=cells(x)
        saved=c[1]!='Нет'
        cnt.update(total=1,saved=int(saved),paid=int(c[2].startswith('Да')),unknown=int(c[2].startswith('Неизвестно')),
                   failed=int(not saved and any(address(u) in targets(c[0]) for u in records if host(u)==h)))
    if h=='github.com':
        i,j=table(lines,HOURS)
        cnt.update(total=j-i,saved=sum(cells(x)[1]!='Нет' for x in lines[i:j]))
        hours=j-i
    totals.update(cnt)
    summary.append('| '+link(h,h+'.md')+' | '+' | '.join(str(cnt[k]) for k in ('total','saved','failed','paid','unknown'))+' |')
# The counts of DOMAINS.md. The text around them stays as it is.
p=S/'DOMAINS.md'
lines=current(p).rstrip('\n').split('\n')
i,j=table(lines,'| Домен |')
lines[i:j]=summary+['| **Всего** | '+' | '.join(str(totals[k]) for k in ('total','saved','failed','paid','unknown'))+' |']
n=next(n for n,x in enumerate(lines) if re.match(r'На \d{4}-\d\d-\d\d в реестре ',x))
numbers=(f"в реестре {totals['total']} адресов по {len(summary)} доменам. Ссылок с локальным файлом, включая метаданные — {totals['saved']}. "
         f"Без файла — {totals['total']-totals['saved']}, из них с ошибкой загрузки — {totals['failed']}. В число адресов входят {hours} исходных CSV из GHLists.")
if not lines[n].endswith(numbers):lines[n]='На '+today+' '+numbers
out[p]='\n'.join(lines)+'\n'

# Copies in the block of every source card.
for k in sources:
    p=S/(k+'.md')
    text=current(p)
    us=sorted(u for u,ids in cards.items() if k in ids)
    links=[link(h,h+'.md') for h in sorted(set(map(host,us)))]
    for u in us:
        if not local(u):continue
        loc=local(u)[0]
        name=titles.get(u,k) if len(us)>1 else k
        label=Path(loc).suffix[1:].upper() if loc.endswith(('.json','.csv','.pdf')) else 'Снимок' if records.get(u,{}).get('format')=='web_text' else 'Markdown'
        links+=[link(label+' · '+name,'../'+loc)]+[link(a+' · '+name,'../'+b) for a,b in companions(u)]
    links=[x for x in dict.fromkeys(links) if not targets(x)<=targets(text)]
    if '<!-- source-ledger -->' not in text:
        text=text.rstrip()+'\n\n<!-- source-ledger -->\n## Копии и доступ\n\n'+' · '.join(links or [link(h,h+'.md') for h in sorted(set(map(host,us)))])+'\n<!-- /source-ledger -->\n'
    elif links:
        before,rest=text.split('\n<!-- /source-ledger -->',1)
        text=before+' · '+' · '.join(links)+'\n<!-- /source-ledger -->'+rest
    out[p]=text

# Keep article links usable offline. A line is added for a source the article does not cover yet.
for p in sorted(ROOT.glob('articles/*/*.md')):
    text=current(p)
    found=re.search(r'<!-- local-sources -->\n.*?(?=\n<!-- /local-sources -->)',text,re.S)
    block=found[0].split('\n') if found else []
    fresh=[]
    for u in dict.fromkeys(front(p)['sources']):
        paths=local(u)
        rec=records.get(u,{})
        if any('](../../'+x+')' in text for x in editions[u]|set(paths)):continue
        title=access['overrides'].get(u,{}).get('title',titles.get(u,host(u)))
        old=next((n for n,x in enumerate(block) if address(u) in targets(x)),None)
        if old is not None and not paths:continue
        if paths:
            lab='Снимок страницы' if rec.get('format')=='web_text' else Path(paths[0]).suffix.upper()[1:]
            line=link(title,'../../'+paths[0])+' · '+lab+''.join(' · '+link(a,'../../'+b) for a,b in companions(u))
            if old is not None:line+=' · '+link('у издателя',u)
        else:
            line=link(title,u)+' · копии нет, '+(reason(rec) or 'нужна проверка')
        line='- '+line+' · '+link(host(u),'../../_sources/'+host(u)+'.md')
        if old is None:fresh.append(line)
        else:block[old]=line
    if found:
        while block and not block[-1].strip():block.pop()
        text=text[:found.start()]+'\n'.join(block+fresh)+text[found.end():]
    elif fresh:
        text=text.rstrip()+'\n\n<!-- local-sources -->\n## Локальные копии источников\n\n'+'\n'.join(fresh)+'\n<!-- /local-sources -->\n'
    out[p]=text

changed,lost={},{}
for p,text in out.items():
    old=p.read_text(encoding='utf-8') if p.exists() else ''
    if text==old:continue
    changed[p]=(old,text)
    if targets(old)-targets(text):lost[p]=targets(old)-targets(text)
for p,(old,text) in changed.items():
    print(('new ' if not old else '')+p.relative_to(ROOT).as_posix())
    if DRY:
        for x in text.split('\n'):
            if x not in old.split('\n'):print('   +',x[:260])
if lost:
    sys.exit('nothing written, links would be lost: '+'; '.join(p.name+' '+' '.join(sorted(x)) for p,x in lost.items()))
if not DRY:
    for p,(_,text) in changed.items():p.write_text(text,encoding='utf-8')
print(dict(totals,hosts=len(summary),csv=hours,changed=len(changed),dry_run=DRY))
