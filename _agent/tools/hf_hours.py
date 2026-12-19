"""Import hourly GHLists data. Python 3.10+. All output is staged, never overwrites notes."""
import csv, hashlib, json, re, sys
from collections import Counter, defaultdict
from pathlib import Path
from datetime import date
from urllib.parse import quote

TASKS = {
 'text-generation':('Генерация текста','text','text'),
 'text2text-generation':('Преобразование текста','text','text'),
 'sentence-similarity':('Оценка сходства предложений','text','score'),
 'token-classification':('Классификация токенов','text','labels'),
 'text-classification':('Классификация текста','text','labels'),
 'question-answering':('Ответы на вопросы','text','text'),
 'translation':('Перевод','text','text'),
 'fill-mask':('Восстановление пропусков','text','text'),
 'text-to-image':('Генерация изображений','text','image'),
 'text-to-video':('Генерация видео','text','video'),
 'image-to-image':('Преобразование изображений','image','image'),
 'image-to-video':('Видеосинтез по изображению','image','video'),
 'image-to-text':('Описание изображений','image','text'),
 'image-text-to-text':('Ответы по изображению','text image','text'),
 'image-classification':('Классификация изображений','image','labels'),
 'image-segmentation':('Сегментация','image','mask'),
 'object-detection':('Распознавание объектов','image','boxes'),
 'feature-extraction':('Извлечение признаков','','embedding'),
 'automatic-speech-recognition':('Распознавание речи','audio','text'),
 'text-to-speech':('Синтез речи','text','audio'),
 'text-to-audio':('Синтез звука','text','audio'),
 'audio-classification':('Классификация аудио','audio','labels'),
 'audio-to-audio':('Преобразование звука','audio','audio'),
 'audio-text-to-text':('Ответы по аудиозаписи','audio text','text'),
 'video-classification':('Классификация видео','video','labels'),
 'tabular-classification':('Классификация таблиц','table','labels'),
 'tabular-regression':('Регрессия на таблицах','table','values'),
 'summarization':('Резюмирование','text','text'),
 'reinforcement-learning':('Обучение с подкреплением','',''),
 'unconditional-image-generation':('Синтез изображений','','image'),
 'image-feature-extraction':('Визуальные признаки','image','embedding'),
 'zero-shot-image-classification':('Классификация по описанию','image text','labels'),
}
def js(s):
    return json.dumps(s,ensure_ascii=False,separators=(',',':'))
def gitsha(kind,b):
    return hashlib.sha1(kind.encode()+b' '+str(len(b)).encode()+b'\0'+b).hexdigest()
def tree(d):
    fields=[]
    for k,v in sorted(d.items(),key=lambda kv:kv[0]+('/' if isinstance(kv[1],dict) else '')):
        sub=isinstance(v,dict)
        fields.append((('40000 ' if sub else '100644 ')+k).encode()+b'\0'+bytes.fromhex(tree(v) if sub else v))
    return gitsha('tree',b''.join(fields))
def localtree(es):
    root={}
    for x in es:
        folders=root
        *parents,last=x['path'].split('/')
        for part in parents:folders=folders.setdefault(part,{})
        assert last not in folders
        folders[last]=x.get('sha') or gitsha('blob',x['content'].encode())
    return tree(root)
def attributes(ts):
    pick=next((x for x in ts if x in TASKS),None)
    purpose,i,o=TASKS.get(pick,(None,'',''))
    fmt=[t for t in ts if t in ('safetensors','gguf','pytorch','onnx','ggml','tf','coreml','tflite','flax')]
    refs=['https://arxiv.org/abs/'+t[6:] for t in ts if re.fullmatch(r'arxiv:\d{4}\.\d{4,5}(?:v\d+)?',t)]
    base=next((t[11:]for t in ts if re.fullmatch(r'base_model:[\w.-]+/[\w.-]+',t)),None)
    lic=next((t[8:]for t in ts if re.fullmatch(r'license:[\w.+-]+',t)),None)
    return purpose,i,o,fmt,refs,base,lic
def create(r,src,added):
    fullname=r['model'];org,name=fullname.split('/')
    assert re.fullmatch(r'[\w.-]+/[\w.-]+',fullname) and len(fullname)<220,fullname
    slug=fullname.lower().replace('/','--')
    dig=hashlib.sha256(fullname.casefold().encode()).hexdigest()
    shard=dig[:2]
    if '--' in fullname:slug+='-'+dig[:10]
    stamp=r['created_at']
    d=stamp[:10]
    ts=r['tags'].split('; ')
    purpose,i,o,fmt,refs,base,lic=attributes(ts)
    tags=['models','catalog']
    if 'lora' in ts or re.search(r'(^|[_.-])lora([_.-]|$)',name,re.I):tags.append('lora')
    if 'nsfw' in ts:tags.append('nsfw')
    if len(i.split())>1:tags.append('multimodal')
    if fmt:tags.append('weights')
    url='https://huggingface.co/'+fullname
    key='hf/'+d+'/'+shard+'/'+slug
    fields=dict(kind='model',id=key,title=name,name=name,author=org,author_role='repository_owner',hf_id=fullname,info_url=url,
        research=refs,repositories=[url],parameters={'total_b':None,'active_b':None},purpose=purpose,
        modalities={'input':i.split(),'output':o.split()},weights=fmt,base_model=base,license=lic,
        history=[{'date':d,'event':'repository_created','utc':stamp}],added=added,sources=[url,src],tags=tags,status='catalog')
    text='---\n'+''.join(k+': '+js(v)+'\n' for k,v in fields.items())+'---\n\n# '+name+'\n\n'
    text+=(purpose or 'Задача не указана')+' · '+d+' · '+org+'\n\n'
    text+='[Карточка и README]('+url+') · [Файлы]('+url+'/tree/main) · [День](../../README.md)\n'
    if refs:text+='\n'+ ' · '.join('[arXiv '+u.split('/')[-1]+']('+u+')' for u in refs)+'\n'
    return shard+'/'+slug+'/index.md',text,tags
def build(manifest,folder,existing,out,added,start,end):
    lines=Path(manifest).read_text().strip().splitlines()
    rev=lines[0];assert re.fullmatch('[0-9a-f]{40}',rev)
    existing=json.loads(Path(existing).read_text())
    known={v['n'].casefold():k for k,v in existing.items()}
    ids=set();groups=defaultdict(list);dupes=Counter();counts={};matched=defaultdict(list);missing=[];skips=0
    out=Path(out);out.mkdir(exist_ok=True,parents=True)
    for j,line in enumerate(lines[1:]):
        f,sha,size=line.split('\t')
        file=Path(folder)/(str(j)+'.csv')
        if not file.exists():missing.append(j);continue
        assert gitsha('blob',file.read_bytes())==sha
        url='https://github.com/GHLists/new-huggingface-models/blob/'+rev+'/'+f
        count=0
        with file.open(encoding='utf-8-sig',newline='') as h:
            for r in csv.DictReader(h):
                count+=1;d=r['created_at'][:10];date.fromisoformat(d)
                if not start<=d<=end:skips+=1;continue
                key=r['model'].casefold()
                if key in ids:dupes[d]+=1;continue
                ids.add(key)
                if key in known:matched[d].append((r['model'],known[key]));continue
                groups[d].append((r,url))
        counts[f]=count
    stats={}
    for d,rs in sorted(groups.items()):
        rows=[];details=[];c=Counter();files=set()
        for r,url in sorted(rs,key=lambda t:t[0]['model'].casefold()):
            p,t,tags=create(r,url,added)
            assert p.casefold() not in files
            files.add(p.casefold());c.update(tags)
            rows.append({'path':p,'mode':'100644','type':'blob','content':t})
            details.append('- ['+r['model']+']('+p+')'+(' · LoRA' if 'lora' in tags else '')+(' · NSFW' if 'nsfw' in tags else ''))
        n=len(rows);ov=len(matched[d])
        heading='Hugging Face · '+d
        page='---\nkind: index\ntitle: '+js(heading)+'\nadded: '+js(added)+'\ndate: '+js(d)+'\ntags: [models, catalog]\nsources: ["https://github.com/GHLists/new-huggingface-models/tree/'+rev+'/data"]\n---\n\n# '+heading+'\n\n[Все даты](../README.md) · [Источник](../../../_sources/hours.md)\n\n'
        page+=f'По времени создания репозитория в UTC. Отдельных новых карточек {n}, ранее учтённых {ov}. Данные из меток, файлы и лицензии требуют сверки с автором.\n\n'
        if ov:page+='## Уже в книге\n\n'+'\n'.join('- ['+k+'](../../'+v+'/index.md)'for k,v in sorted(matched[d]))+'\n\n'
        page+='## Новые карточки\n\n'+'\n'.join(details)+'\n'
        rows.append({'path':'README.md','mode':'100644','type':'blob','content':page})
        s=js(rows);dest=out/(d+'.json')
        dest.write_text(s)
        stats[d]=dict(n=n,existing=ov,duplicates=dupes[d],lora=c['lora'],nsfw=c['nsfw'],tree=localtree(rows),size=dest.stat().st_size)
    total=dict(dates=stats,unique=len(ids),read=sum(counts.values()),filtered=skips,missing=missing,counts=counts)
    (out/'stats.json').write_text(js(total))
    print(len(counts),len(ids),list(stats.items())[:1],len(missing))
if __name__=='__main__':build(*sys.argv[1:])
