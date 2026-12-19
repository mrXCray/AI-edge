from pathlib import Path
import json,hashlib
from pypdf import PdfReader
log=Path('_agent/translations/capture.json')
caps=json.loads(log.read_text())
by_hash={}
for c in caps:
    if 'path' not in c:continue
    p=Path(c['path'])
    assert hashlib.sha256(p.read_bytes()).hexdigest()==c['sha256']
    if c['sha256'] in by_hash:
        prev=by_hash[c['sha256']]
        if p!=Path(prev['path']):
            p.unlink()
            c.update(path=prev['path'],duplicate_of=prev['id'])
    else:by_hash[c['sha256']]=c
    if p.suffix=='.pdf':
        try:
            r=PdfReader(p)
            c['pages']=len(r.pages)
            c['first_page_heading']=' '.join(r.pages[0].extract_text().split())[:110]
        except Exception:c['pdf_review']='manual'
log.write_text(json.dumps(caps,ensure_ascii=False,indent=2)+'\n')
