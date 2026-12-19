"""Проверка и открытие дневных пакетов HF. Нужен Python 3.10+, интернет не требуется."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import tarfile

BASE=Path(__file__).resolve().parents[2]/'_llms'/'hf'
SAFE=re.compile(r'[0-9a-f]{2}/[\w.-]+--[\w.-]+/index\.md')

def unpack(folder, meta, verify):
    if folder.is_symlink() or folder.resolve().parent != BASE.resolve():
        raise ValueError(folder)
    path=folder/'cards.tar.xz'
    if hashlib.sha256(path.read_bytes()).hexdigest()!=meta['sha256']:
        raise ValueError('Не совпала контрольная сумма '+str(path))
    seen=set()
    links=[]
    with tarfile.open(path,'r|xz') as tf:
        for entry in tf:
            p=entry.name
            if not entry.isfile() or not SAFE.fullmatch(p) or entry.size>1024*1024 or p.casefold() in seen:
                raise ValueError(p)
            seen.add(p.casefold())
            body=tf.extractfile(entry).read()
            name=json.loads(body.decode().split('\nhf_id: ',1)[1].splitlines()[0])
            if not re.fullmatch(r'[\w.-]+/[\w.-]+',name):
                raise ValueError(name)
            links.append('- ['+name+']('+p+')')
            if verify:continue
            target=folder/p
            if any(t.is_symlink() for t in (target,target.parent,target.parent.parent)):
                raise ValueError(target)
            target.parent.mkdir(exist_ok=True,parents=True)
            try:
                with target.open('xb') as f:f.write(body)
            except FileExistsError:
                if target.read_bytes()!=body:
                    print('Сохранена локальная редакция',target)
    if len(seen)!=meta['n']:raise ValueError('Неполный архив '+str(path))
    if not verify:
        index=folder/'local.md'
        if not index.exists():
            with index.open('x',encoding='utf-8') as f:
                f.write('# Карточки · '+folder.name+'\n\n[Каталог дня](README.md)\n\n'+'\n'.join(links)+'\n')
    return len(seen)

if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('day',help='ГГГГ-ММ-ДД, ГГГГ-ММ или all')
    cli.add_argument('--check',action='store_true',help='Только проверить архивы')
    args=cli.parse_args()
    dates=json.loads((BASE/'days.json').read_text(encoding='utf-8'))['dates']
    pick=[d for d in dates if d==args.day or d[:7]==args.day or args.day=='all']
    if not pick:cli.error('Нет такой даты в указателе')
    for day in pick:
        m=dates[day]
        if m.get('sha256'):
            print(day,unpack(BASE/day,m,args.check),'проверено' if args.check else 'карточек, см. local.md')
        else:
            print(day,'открытая папка, см. README.md')
