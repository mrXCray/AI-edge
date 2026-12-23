"""Collect primary documents for the private AI-edge vault. Python 3.11+, lxml, trafilatura.
Run from the root of a clean checkout. Only public HTTPS, no credentials or browser state.
New captures stay in review until a human or the book editor checks the document."""
import concurrent.futures, datetime, hashlib, json, os, re, socket, ipaddress, time
from pathlib import Path
from urllib import request, parse, error
from collections import defaultdict
from lxml import html
import trafilatura
from page_gaps import missing

root=Path('_documents/originals')
plan=Path('_agent/translations/jobs.json')
log=Path('_agent/translations/capture.json')
limit=75*1024*1024
hosts=set()
def check(url):
    u=parse.urlsplit(url)
    if u.scheme!='https' or u.port not in (443,None) or not u.hostname or u.username or u.password or u.hostname not in hosts:
        raise ValueError('unexpected_url')
    if not all(ipaddress.ip_address(a[4][0]).is_global for a in socket.getaddrinfo(u.hostname,443,type=socket.SOCK_STREAM)):
        raise ValueError('nonpublic_address')
class SafeRedirect(request.HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        check(newurl)
        return super().redirect_request(req,fp,code,msg,headers,newurl)
def download(url):
    check(url)
    ua='AI-edge/1.0 (private offline reading; public documents only)'
    with request.build_opener(request.ProxyHandler({}),SafeRedirect()).open(request.Request(url,headers={'User-Agent':ua,'Accept-Encoding':'identity'}),timeout=23) as fh:
        b=fh.read(limit+1)
        if len(b)>limit:raise ValueError('oversize')
        if fh.status!=200:raise ValueError('partial_response')
        return b,fh.geturl(),fh.headers.get_content_type()
def route(j):
    k=j['id'];url=j['source_url'].split('#')[0]
    u=parse.urlsplit(url);p=u.path.strip('/')
    if k=='embed':return [(url,'web')]
    if k=='mossreport':return [('https://raw.githubusercontent.com/OpenMOSS/MOSS-Image/a8b4ca1e2b4b6e863fb9ba054addf084fa5a4484/paper/MOSS_Image_Technical_Report.pdf','pdf'),('https://arxiv.org/pdf/2610.23374','pdf')]
    if u.hostname=='arxiv.org':return [('https://arxiv.org/pdf/'+p.split('/')[-1],'pdf')]
    if k in ('asi','italy','srs-pdf','tsec','tcs-study') or p.endswith('.pdf'):return [(url,'pdf')]
    if u.hostname=='github.com' and '/blob/' in p:return [('https://raw.githubusercontent.com/'+p.replace('/blob/','/'),'md')]
    if k=='hfass':return [('https://arxiv.org/pdf/2612.25636','pdf')]
    # A list of weight files is kept as the JSON answer of the public API, not as a page.
    if u.hostname=='huggingface.co' and re.fullmatch(r'[^/]+/[^/]+/tree/.+',p):return [('https://huggingface.co/api/models/'+p,'files')]
    if u.hostname=='huggingface.co' and k not in ('apriel','srhf'):
        return [('https://huggingface.co/'+p.split('/blob/')[0]+'/raw/main/README.md','md')]
    if u.hostname=='docs.kie.ai':return [(url+'.md','md'),(url,'web')]
    return [(url,'web')]
def parse_document(b,mime,fmt,url):
    meta={}
    if fmt=='pdf' or b.startswith(b'%PDF-'):
        if not b.startswith(b'%PDF-') or b'%%EOF' not in b[-16384:] or len(b)<5000:raise ValueError('invalid_pdf')
        return b,'pdf',meta
    if fmt=='files':
        if not (isinstance(json.loads(b),list) and json.loads(b)):raise ValueError('short_or_empty')
        return b,'json',{'format':'directory'}
    if fmt=='md':
        if b.lstrip().lower().startswith((b'<!doctype',b'<html',b'{"error"',b'version https://git-lfs')) or len(b)<100:raise ValueError('invalid_markdown')
        txt=b.decode('utf-8-sig')
        meta['format']='markdown'
    else:
        if 'html' not in mime:raise ValueError('unexpected_type')
        try:doc=html.fromstring(b.decode('utf-8-sig'))
        except UnicodeDecodeError:doc=html.fromstring(b)
        meta['page_title']=' '.join(doc.xpath('//title/text()'))[:350].strip()
        meta['format']='web_text'
        txt=trafilatura.extract(html.tostring(doc,encoding='unicode'),url=url,include_comments=False,
           output_format='markdown',include_links=True,include_tables=True,include_images=False,
           favor_recall=True,deduplicate=False) or ''
        if len(txt.strip())<450 and 'stat.gov.rs' in url:
            txt='\n\n'.join(' '.join(t.itertext()).strip() for t in doc.xpath('//main//h1|//main//p|//main//li') if t.text_content().strip())
        if len(txt.strip())<450:raise ValueError('short_or_empty')
        # Headings, captions and lists the extractor lost. See page_gaps.py for the list itself.
        meta['gaps']=len(missing(html.tostring(doc,encoding='unicode'),txt))
    beginning=(meta.get('page_title','')+' '+txt[:300]).lower()
    if any(w in beginning for w in ['captcha','access denied','page not found','403 forbidden','just a moment...', 'enable javascript to continue','verify you are human','robot check','404 not found','checking your browser','you have been blocked']):raise ValueError('access_or_error_page')
    if '\x00' in txt:raise ValueError('invalid_text')
    meta['characters']=len(txt)
    meta['response_sha256']=hashlib.sha256(b).hexdigest()
    # Do not let third-party Markdown execute Obsidian embeds or plugins.
    safe=txt.replace('![' ,'\\![').replace('[[' ,'\\[[').replace('<%', '&lt;%')
    safe=re.sub(r'(?im)^([ \t>]*)(```|~~~)(dataview(js)?|tasks|tracker|templater|js-engine)\b',r'\1\2text',safe)
    safe=re.sub(r'(?i)\]\((javascript|file|obsidian|data):',r'](disabled-\1:',safe)
    pre='[Original]('+url+')\n\n'
    return (pre+safe.rstrip()+'\n').encode(),'md',meta
def capture(j):
    k=j['id']
    if not re.fullmatch('[a-z0-9][a-z0-9-]*',k):raise ValueError('bad_id')
    out={'id':k,'source_url':j['source_url'],'status':'unavailable','attempts':[]}
    for url,fmt in route(j):
        try:
            b,actual,mime=download(url)
            data,ext,meta=parse_document(b,mime,fmt,actual)
            sha=hashlib.sha256(data).hexdigest()
            p=Path('_documents/feeds/metadata')/(k+'.json') if ext=='json' else root/k/(k+'.original.'+ext)
            if (root.is_symlink() or p.parent.is_symlink() or p.is_symlink() or not p.resolve().is_relative_to(Path.cwd())):raise ValueError('bad_path')
            if p.exists() and p.read_bytes()!=data:p=p.with_name(k+'.'+sha[:12]+('.' if ext=='json' else '.original.')+ext)
            p.parent.mkdir(parents=True,exist_ok=True)
            if not p.exists():
                with p.open('xb') as f:f.write(data)
            if p.read_bytes()!=data:raise ValueError('conflict')
            out.update(meta,status='review',sha256=sha,bytes=len(data),path=str(p),retrieved_from=url,
                       retrieved_at=datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'))
            if '?' not in actual and actual!=url:out['resolved_url']=actual
            return out
        except error.HTTPError as e:
            reason='http_'+str(e.code)
        except ValueError as e:
            reason=str(e) if re.fullmatch('[a-z_]+',str(e)) else 'parse_error'
        except Exception as e:reason=type(e).__name__
        out['attempts'].append({'url':url,'result':reason})
    out['checked']=str(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date())
    return out
def process(group):
    results=[]
    for i,j in enumerate(group):
        if i:time.sleep(3.2 if 'arxiv.org' in j['source_url'] else 1)
        results.append(capture(j))
    return results
if __name__=='__main__':
    jobs=json.loads(plan.read_text())['jobs']
    records={r['id']:r for r in json.loads(log.read_text())} if log.exists() else {}
    more=plan.with_name('extra.json')
    if more.exists():jobs.extend(json.loads(more.read_text()))
    groups=defaultdict(list)
    for j in jobs:
        if records.get(j['id'],{}).get('path') or j.get('original_path') or j['status'] in ['translated','local','ready']:continue
        if j['id'] in ('cv','hf','hours','nlp'):continue
        for url,fmt in route(j):hosts.add(parse.urlsplit(url).hostname)
        groups[parse.urlsplit(route(j)[0][0]).hostname].append(j)
    hosts.update(['www.istat.it','istat.it','www.tum.de','huggingface.co','www.bacs.admin.ch','arxiv.org','www.research.google','research.google','www.stat.gov.rs','ec.europa.eu','www.tcs.com','www.github.com','raw.githubusercontent.com','www.siemens.com','www.ncs.admin.ch','www.ncsc.admin.ch'])
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        for batch in pool.map(process,groups.values()):
            for x in batch:
                prior=records.get(x['id'],{})
                x['attempts']=prior.get('attempts',[])+x['attempts']
                records[x['id']]=x
    log.write_text(json.dumps(sorted(records.values(),key=lambda x:x['id']),ensure_ascii=False,indent=2)+'\n')
    print('Documents in review:',sum(1 for v in records.values() if v['status']=='review'))
