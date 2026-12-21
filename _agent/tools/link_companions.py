"""Add links to the Markdown version of a PDF and to an accepted Russian translation next to every
existing link to the original. Only appends ` · [label](path)` after the link, so manual rows, labels
and notes in tables, cards and articles stay as they are. Safe to run repeatedly.

    python3 _agent/tools/link_companions.py

Companions come from text_path in _agent/translations/capture.json and _agent/assets.json, and from
existing_translation of jobs with status `translated` in _agent/translations/jobs.json.
"""
import json, os, re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[2]
A = ROOT / '_agent/translations'


def read(p):
    return json.loads(p.read_text(encoding='utf-8'))


def companions():
    pairs = {}
    for item in read(A / 'capture.json') + read(ROOT / '_agent/assets.json'):
        if item.get('path') and item.get('text_path') and ('Markdown', item['text_path']) not in pairs.get(item['path'], []):
            pairs.setdefault(item['path'], []).append(('Markdown', item['text_path']))
    for j in read(A / 'jobs.json')['jobs']:
        t, o = j.get('existing_translation'), j.get('original_path')
        if j.get('status') == 'translated' and t and o and (ROOT / t).is_file() and j.get('existing_scope') in ('full', 'partial'):
            label = 'Перевод' if j['existing_scope'] == 'full' else 'Перевод части'
            for path in [o] + j.get('also_at', []):
                if (label, t) not in pairs.get(path, []):
                    pairs.setdefault(path, []).append((label, t))
    return pairs


def targets():
    for pattern in ('_sources/*.md', 'articles/*/*.md', 'weeks/*.md', '_documents/README.md', '_documents/*.ru.md', '_llms/*/index.md'):
        for p in sorted(ROOT.glob(pattern)):
            if p.name == 'index.md' and '"catalog"' in p.read_text(encoding='utf-8')[:2000]:
                continue
            yield p


def main():
    pairs = companions()
    by_abs = {(ROOT / k).resolve(): v for k, v in pairs.items()}
    changed = 0
    link = re.compile(r'\]\(([^)\s]+)\)')
    for p in targets():
        text = p.read_text(encoding='utf-8')
        if not any(Path(k).name in text for k in pairs):
            continue
        out = []
        for line in text.split('\n'):
            if '](' in line:
                pos = 0
                while True:
                    m = link.search(line, pos)
                    if not m:
                        break
                    ref = m.group(1)
                    pos = m.end()
                    if ref.startswith(('http://', 'https://', '#', 'mailto:')):
                        continue
                    target = (p.parent / unquote(ref.split('#')[0])).resolve()
                    if target not in by_abs:
                        continue
                    add = ''
                    for label, comp in by_abs[target]:
                        rel = os.path.relpath(ROOT / comp, p.parent)
                        if '](' + rel + ')' not in line and (ROOT / comp).resolve() != p.resolve():
                            add += ' · [' + label + '](' + rel + ')'
                    if add:
                        line = line[:m.end()] + add + line[m.end():]
                        pos = m.end() + len(add)
            out.append(line)
        new = '\n'.join(out)
        if new != text:
            p.write_text(new, encoding='utf-8')
            changed += 1
            print('linked', p.relative_to(ROOT))
    print('files changed:', changed)


if __name__ == '__main__':
    main()
