import sys,json,subprocess,hashlib,datetime,re,concurrent.futures,time,tempfile
from pathlib import Path as P
sys.path.insert(0,str(P('_agent/tools').resolve()))
import snapshot_sources as s
A=P('_agent/translations')
out=P('_documents/feeds')
log=A/'capture.json'
records={c['source_url']:c for c in json.loads(log.read_text())}
now=lambda:datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds')
def save(p,b):
 p.parent.mkdir(parents=True,exist_ok=True)
 if not p.exists():p.write_bytes(b)
 assert p.read_bytes()==b
 return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),retrieved_at=now(),status='review')
def hours():
 lines=P('.github/hours.tsv').read_text().splitlines()
 rev=lines.pop(0)
 with tempfile.TemporaryDirectory() as d:
  git=lambda *v:subprocess.check_output(['git','-C',d,*v])
  git('init','-q')
  git('fetch','-q','--depth=1','https://github.com/GHLists/new-huggingface-models.git',rev)
  assert git('rev-parse','FETCH_HEAD').decode().strip()==rev
  proc=subprocess.Popen(['git','-C',d,'cat-file','--batch'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
  manifest=[]
  for line in lines:
   path,sha,n=line.split()
   assert re.fullmatch(r'data/new-models-[0-9TZ-]+\.csv',path)
   proc.stdin.write((rev+':'+path+'\n').encode());proc.stdin.flush()
   assert proc.stdout.readline().decode().strip()==sha+' blob '+n
   b=proc.stdout.read(int(n));assert proc.stdout.read(1)==b'\n'
   assert hashlib.sha1(b'blob '+n.encode()+b'\0'+b).hexdigest()==sha
   info=save(out/'hours'/P(path).name,b)
   manifest.append(line+'\t'+info['sha256'])
  proc.stdin.close();proc.wait()
  save(A/'hours.tsv',(rev+'\n'+'\n'.join(manifest)+'\n').encode())
urls=json.loads(P('.github/missing.json').read_text())
s.hosts.update([s.parse.urlsplit(u).hostname for u in urls]+['raw.githubusercontent.com','api.github.com','huggingface.co','www.tcs.com','www.stat.gov.rs','www.kie.ai','www.omk.ru','www.modelscope.cn'])
def fetch(u):
 old=records.get(u,{})
 if old.get('path'):return
 k=old.get('id','ref-'+hashlib.sha256(u.encode()).hexdigest()[:12])
 j=dict(id=k,source_url=u)
 url=u
 fmt='web'
 if u.startswith('https://github.com/'):
  p=u[19:]
  if '/blob/' in p:
   url='https://raw.githubusercontent.com/'+p.replace('/blob/','/')
   fmt='source_data'
  elif '/tree/' in p:
   repo,rest=p.split('/tree/')
   rev,path=rest.split('/',1)
   url='https://api.github.com/repos/'+repo+'/git/trees/'+rev+'?recursive=1'
   fmt='directory'
  else:
   url='https://api.github.com/repos/'+p
   fmt='repository'
 elif 'huggingface.co/' in u and u.endswith('/tree/main'):
  url=u.replace('huggingface.co/','huggingface.co/api/models/');fmt='directory'
 elif 'modelscope.cn/models/' in u:
  url=u.replace('modelscope.cn/models/','modelscope.cn/api/v1/models/');fmt='repository'
 elif 'civitai.com/models/' in u:
  url=u.split('?')[0].replace('civitai.com/models/','civitai.com/api/v1/models/');fmt='civitai'
 if fmt=='web':
  r=s.capture(j)
 else:
  r=dict(**j,status='unavailable',attempts=[],checked='2026-12-20')
  try:
   b,actual,mime=s.download(url)
   if fmt=='source_data':
    suffix=P(url).suffix
    if suffix=='.json':json.loads(b)
    assert len(b)>100 and not b.startswith((b'<!DOCTYPE',b'<html',b'version https'))
    dest=out/'catalogs'/P(url).name
   else:
    x=json.loads(b)
    if fmt=='directory' and 'api.github.com' in url:
     x=[row for row in x['tree'] if row['path'].startswith(path+'/')]
    if fmt=='civitai':
     x={a:x[a] for a in ('id','name','type','nsfw') if a in x}
    if fmt=='repository' and 'modelscope' in url:
     assert x.get('Success') and x.get('Data')
     x={a:v for a,v in x['Data'].items() if a in ('Id','Name','Path','License','Description','Tags','ModelId')}
    assert x and 'error' not in x
    b=(json.dumps(x,ensure_ascii=False,indent=2)+'\n').encode()
    dest=out/'metadata'/(k+'.json')
   r.update(save(dest,b),format=fmt,retrieved_from=url)
  except Exception as e:r['attempts'].append(dict(url=url,result='http_'+str(e.code) if hasattr(e,'code') else type(e).__name__))
 r['attempts']=old.get('attempts',[])+r['attempts']
 records[u]=r
groups={}
for u in urls:groups.setdefault(s.parse.urlsplit(u).hostname,[]).append(u)
def process(group):
 for u in group:
  fetch(u);time.sleep(.55)
with concurrent.futures.ThreadPoolExecutor(6) as pool:
 h=pool.submit(hours)
 list(pool.map(process,groups.values()))
 try:h.result()
 except Exception as e:print('hours failed',repr(e))
log.write_text(json.dumps(sorted(records.values(),key=lambda r:r['id']),ensure_ascii=False,indent=2)+'\n')
print('Captured',sum('path' in c for c in records.values()))
