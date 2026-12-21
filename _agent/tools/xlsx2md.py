"""Convert the Eurostat source-data workbook into Markdown tables: xlsx2md.py <in.xlsx> <out.md> <first-line>"""
import sys, re, openpyxl
src, out, first = sys.argv[1], sys.argv[2], sys.argv[3]
wb = openpyxl.load_workbook(src, read_only=True, data_only=True)

def fmt(v):
    if isinstance(v, float):
        return ('%.2f' % round(v, 2)).rstrip('0').rstrip('.')
    return re.sub(r'\s+', ' ', str(v)).strip()

parts = [first, '']
for ws in wb.worksheets:
    rows = [dict((i, c) for i, c in enumerate(r) if c is not None) for r in ws.iter_rows(values_only=True)]
    rows = [r for r in rows if r]
    title, unit, label, header, data, notes, bookmark = None, None, None, None, [], [], None
    for k, r in enumerate(rows):
        keys = sorted(r)
        if title is None:
            title = fmt(r[keys[0]]); continue
        if unit is None and len(r) == 1 and keys[0] == 1 and not data:
            unit = fmt(r[1]); continue
        if 1 not in r and not data:
            if len(r) == 1 and isinstance(r[keys[0]], str) and header is None and label is None:
                label = fmt(r[keys[0]])
            else:
                header = {i: fmt(c) for i, c in r.items()}
            continue
        if 1 in r and isinstance(r[1], str) and any(isinstance(v, (int, float)) for i, v in r.items() if i > 1):
            data.append(r); continue
        if r.get(1) == 'Bookmark':
            continue
        if 1 in r and 2 in r and isinstance(r.get(2), str) and r[2].startswith('http'):
            bookmark = (fmt(r[1]), r[2].strip()); continue
        notes.append(' '.join(fmt(r[i]) for i in keys))
    cols = sorted({i for r in data for i in r if i > 1} | set(header or {}))
    cols = [i for i in cols if (header and i in header) or sum(i in r for r in data) * 2 > len(data)]
    parts += [f'## {title}', '']
    if unit: parts += [f'*{unit}*', '']
    if label: parts += [label, '']
    head = [(header or {}).get(i, '') for i in cols]
    if not header and len(cols) == 1: head = ['%']
    parts.append('| | ' + ' | '.join(h.replace('|', '/') for h in head) + ' |')
    parts.append('| --- |' + ' ---: |' * len(cols))
    for r in data:
        parts.append('| ' + fmt(r[1]).replace('|', '/') + ' | ' + ' | '.join(fmt(r[i]) if i in r else '' for i in cols) + ' |')
    parts.append('')
    for n in notes: parts += [n, '']
    if bookmark: parts += [f'Bookmark: [{bookmark[0]}]({bookmark[1]})', '']
open(out, 'w', encoding='utf-8').write('\n'.join(parts).rstrip('\n') + '\n')
