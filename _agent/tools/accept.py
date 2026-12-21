"""Accept finished Russian translations into the book. Run from the root of a checkout:

    python3 _agent/tools/accept.py [notes.json]

A translation is accepted when the file at the job's `destination` (or the exact `delivery` name in
_translations/inbox/) has `kind: translation`, the job's `source_id` and the SHA-256 of the original.
The job then gets `status: translated`, `existing_translation`, `existing_scope`, `delivery: null`.
An inbox file is moved to `destination` first. Optional notes.json maps job id to
{"verdict": complete|truncated|boilerplate|fragment|wrong-page, "note": "..."} from the check of the
original; it is stored as `original_check` and the capture record leaves `review`.
Afterwards the script writes the index _translations/README.md and runs link_companions.py.
"""
import datetime, hashlib, json, subprocess, sys
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
A = ROOT / '_agent/translations'
TODAY = str(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date())
LANG = {'en': 'английский', 'de': 'немецкий', 'it': 'итальянский', 'hi': 'хинди', 'zh-Hans': 'китайский (упр.)',
        'zh-Hant': 'китайский (трад.)', 'sr-Cyrl': 'сербский (кир.)', 'sr-Latn': 'сербский (лат.)', 'ru': 'русский'}


def front(p):
    t = p.read_text(encoding='utf-8')
    return yaml.safe_load(t.split('---\n', 2)[1]) if t.startswith('---\n') else {}


def main(notes_path=None):
    plan = json.loads((A / 'jobs.json').read_text(encoding='utf-8'))
    records = {r['id']: r for r in json.loads((A / 'capture.json').read_text(encoding='utf-8'))}
    notes = json.loads(Path(notes_path).read_text(encoding='utf-8')) if notes_path else {}
    accepted = []
    for j in plan['jobs']:
        k = j['id']
        dest = j.get('destination') or (f'_documents/originals/{k}/{k}.ru.md' if (j.get('original_path') or '').startswith('_documents/originals/') else None)
        if not dest:
            continue
        inbox = ROOT / '_translations/inbox' / (k + '.ru.md')
        if inbox.is_file() and not (ROOT / dest).is_file():
            inbox.rename(ROOT / dest)
        p = ROOT / dest
        if not p.is_file():
            continue
        m = front(p)
        orig = ROOT / j['original_path']
        sha = hashlib.sha256(orig.read_bytes()).hexdigest()
        if m.get('kind') != 'translation' or m.get('source_id') != k or m.get('original_sha256') != sha:
            print('skip', k, '— YAML does not match the job or the original')
            continue
        if j.get('sha256') and j['sha256'] != sha:
            print('skip', k, '— the original changed since the job was created')
            continue
        old = j.get('existing_translation')
        if old and old != dest and j.get('existing_scope') == 'abstract':
            j['abstract_translation'] = old
        j.update(status='translated', sha256=sha, destination=dest, existing_translation=dest,
                 existing_scope=m.get('translation_scope', 'full'), delivery=None, translated=str(m.get('added', TODAY)))
        if k in notes:
            j['original_check'] = dict(notes[k], checked=TODAY)
            rec = records.get(k)
            if rec and rec.get('status') == 'review':
                rec['status'] = 'verified' if notes[k]['verdict'] in ('complete', 'fragment') else 'incomplete'
        accepted.append(k)
    (A / 'jobs.json').write_text(json.dumps(plan, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (A / 'capture.json').write_text(json.dumps(sorted(records.values(), key=lambda x: x['id']), ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    write_index(plan['jobs'])
    subprocess.run([sys.executable, str(ROOT / '_agent/tools/link_companions.py')], check=True, cwd=ROOT)
    print('accepted:', len(accepted), ' '.join(accepted))


def write_index(jobs):
    done = [j for j in jobs if j['status'] == 'translated' and j.get('existing_translation') and (ROOT / j['existing_translation']).is_file()]
    rows = []
    for j in sorted(done, key=lambda j: (str(j.get('source_date') or ''), j['id']), reverse=True):
        t = ROOT / j['existing_translation']
        m = front(t) if t.suffix == '.md' else {}
        title = (m.get('title') or j.get('original_title') or j['id']).replace('|', '/')
        orig = (j.get('original_title') or '').replace('|', '/')
        scope = {'full': 'полный', 'partial': 'часть', 'readme': 'README'}.get(j.get('existing_scope'), j.get('existing_scope') or '')
        check = j.get('original_check', {}).get('verdict', '')
        flag = {'truncated': ' · оригинал неполный', 'fragment': ' · фрагмент оригинала', 'boilerplate': ''}.get(check, '')
        rows.append(f"| {j.get('source_date') or '—'} | [{title}](../{j['existing_translation']}) | {orig} | "
                    f"{LANG.get(j.get('language'), j.get('language') or '')} | {scope}{flag} | "
                    f"[оригинал](../{j['original_path']}) · [карточка](../{j['source_card']}) |")
    body = ['---', 'kind: index', 'title: Переводы на русский', f"added: '2026-12-21'", 'sources: []',
            'tags:', '- source', '- catalog', 'generated_by: accept.py', '---', '',
            '# Переводы на русский', '',
            '[Книга](../README.md) · [Порядок перевода и приёмки](../_agent/TRANSLATIONS.md) · [Реестр заданий](../_agent/translations/jobs.json) · [Документы](../_documents/README.md)', '',
            f'Принято переводов: {len(done)}. Каждый перевод лежит рядом с сохранённым оригиналом и сверен с ним по SHA-256. '
            'Перевод сделан с локальной копии, а не с текущей версии страницы. Код, команды, идентификаторы и список литературы оставлены как в оригинале. '
            'Пометка «оригинал неполный» означает, что в сохранённой копии чего-то не хватает. Это указано в примечании переводчика.', '',
            '| Дата | Перевод | Оригинальный заголовок | Язык | Объём | Файлы |', '| --- | --- | --- | --- | --- | --- |', *rows, '']
    (ROOT / '_translations/README.md').write_text('\n'.join(body), encoding='utf-8')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
