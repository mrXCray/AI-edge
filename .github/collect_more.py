import sys,json,re,datetime,hashlib
from pathlib import Path as P
sys.path.insert(0,str(P('_agent/tools').resolve()))
import snapshot_sources as s
from lxml import html
log=P('_agent/translations/capture.json')
data=json.loads(log.read_text())
for c in data:
 if c.get('path') or c['attempts'][-1]['result']!='short_or_empty':continue
 u=c['source_url'];s.hosts.add(s.parse.urlsplit(u).hostname)
 try:
  b,url,mime=s.download(u)
  doc=html.fromstring(b.decode('utf-8-sig'))
  title=' '.join(doc.xpath('//title/text()')).strip()
  for el in doc.xpath('//script|//style|//noscript|//nav|//footer|//form|//iframe'):el.drop_tree()
  parts=doc.xpath('//article') or doc.xpath('//main') or doc.xpath('//body')
  lines=[re.sub(r'\s+',' ',x).strip() for e in parts for x in e.itertext() if x.strip()]
  txt='\n\n'.join(lines)
  if len(txt)<250 or re.search('captcha|blocked|access denied|enable javascript|just a moment|verify you|not found|security check|forbidden|unusual traffic',title+' '+txt[:450],re.I):continue
  k=c['id'];p=P('_documents/originals')/k/(k+'.original.md')
  text='[Original]('+u+')\n\n'+s.html.tostring if False else '[Original]('+u+')\n\n'
  import html as esc
  text+=esc.escape(title+'\n\n'+txt).replace('[','&#91;').replace('`','&#96;').replace('~','&#126;')+'\n'
  p.parent.mkdir(parents=True,exist_ok=True)
  with p.open('xb') as fh:fh.write(text.encode())
  c.update(status='review',page_title=title,path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),bytes=p.stat().st_size,format='web_text',retrieved_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),retrieved_from=u)
 except Exception:continue
log.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
