"""Accept finished Russian translations into the book. Run from the root of a checkout:

    python3 _agent/tools/accept.py [notes.json]

Only jobs with status `ready` are accepted. The file is taken from the job's `delivery` name in
_translations/inbox/ or, when the inbox has none, from `destination`. Everything is checked before the
file is moved: `kind: translation`, `source_id`, `original_path`, `original_sha256` against the saved
original and the job, `translation_scope` full or partial, and the verdict `complete` on the original.
A file that fails stays where it is and the reason is printed. An existing file at `destination` is never
overwritten. An accepted job gets `status: translated`, `existing_translation`, `existing_scope`,
`delivery: null`.

Optional notes.json maps job id to {"verdict": complete|truncated|boilerplate|fragment|wrong-page,
"note": "..."} from the check of the original. It is stored as `original_check` of ready and of already
translated jobs, and the capture record leaves `review`. The script does not judge the translation itself.
Afterwards it writes the index _translations/README.md and runs link_companions.py. Safe to repeat.
"""
import datetime, hashlib, json, subprocess, sys
from collections import Counter
from pathlib import Path
import yaml

ROOT = Path(__file__).resolve().parents[2]
A = ROOT / '_agent/translations'
TODAY = str(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=3))).date())
LANG = {'en': 'английский', 'de': 'немецкий', 'it': 'итальянский', 'hi': 'хинди', 'zh-Hans': 'китайский (упр.)',
        'zh-Hant': 'китайский (трад.)', 'sr-Cyrl': 'сербский (кир.)', 'sr-Latn': 'сербский (лат.)', 'ru': 'русский'}
BAD = {'truncated', 'fragment', 'boilerplate', 'wrong-page'}  # verdicts on an original that is not complete
COVERS = {'full': 'полный', 'partial': 'часть документа', 'readme': 'README в сокращении', 'abstract': 'аннотация',
          'unchecked': 'оригинал не сверен'}
FLAWED = {'truncated': 'неполная копия: текст усечён', 'fragment': 'неполная копия: фрагмент',
          'boilerplate': 'неполная копия: служебная страница', 'wrong-page': 'сохранена не та страница'}


def front(p):
    t = p.read_text(encoding='utf-8')
    return yaml.safe_load(t.split('---\n', 2)[1]) if t.startswith('---\n') else {}


def kind(j):
    """What an accepted translation covers: full, partial, readme, abstract, flawed or unchecked."""
    verdict = (j.get('original_check') or {}).get('verdict')
    if verdict in BAD:
        return 'flawed'
    return j.get('existing_scope') or 'unchecked' if verdict == 'complete' else 'unchecked'


def problem(p, j, verdict):
    """Why this file cannot be accepted for this job, or None."""
    try:
        m = front(p)
    except (yaml.YAMLError, IndexError, UnicodeDecodeError) as e:
        return f'YAML is not readable ({type(e).__name__})'
    if not isinstance(m, dict) or m.get('kind') != 'translation':
        return 'not a translation: no `kind: translation`'
    if m.get('source_id') != j['id']:
        return f'source_id is {m.get("source_id")!r}'
    if m.get('original_path') != j.get('original_path'):
        return f'original_path is {m.get("original_path")!r}, the job has {j.get("original_path")!r}'
    orig = ROOT / (j.get('original_path') or '')
    if not orig.is_file():
        return 'the original is not saved'
    sha = hashlib.sha256(orig.read_bytes()).hexdigest()
    if j.get('sha256') != sha:
        return 'the original changed since the job was created'
    if m.get('original_sha256') != sha:
        return 'translated from another edition: original_sha256 differs'
    if m.get('translation_scope') not in ('full', 'partial'):
        return f'translation_scope is {m.get("translation_scope")!r}'
    if verdict != 'complete':
        return f'the original is not confirmed as complete (verdict: {verdict})'
    return None


def save(p, data):
    text = json.dumps(data, ensure_ascii=False, indent=2) + '\n'
    if p.read_text(encoding='utf-8') != text:
        p.write_text(text, encoding='utf-8')


def main(notes_path=None):
    plan = json.loads((A / 'jobs.json').read_text(encoding='utf-8'))
    records = {r['id']: r for r in json.loads((A / 'capture.json').read_text(encoding='utf-8'))}
    notes = json.loads(Path(notes_path).read_text(encoding='utf-8')) if notes_path else {}
    wrong = {k: n.get('verdict') for k, n in notes.items() if n.get('verdict') not in BAD | {'complete'}}
    if wrong:
        sys.exit(f'unknown verdict in {notes_path}: {wrong}')
    inbox = ROOT / '_translations/inbox'
    left = {p.name for p in inbox.glob('*.md')} - {'README.md'}
    accepted, noted = [], []
    for j in plan['jobs']:
        k = j['id']
        if j['status'] == 'ready' and j.get('destination'):
            sent, dest = inbox / (k + '.ru.md'), ROOT / j['destination']
            if not sent.is_file() and not dest.is_file():
                continue
            left.discard(sent.name)
            if sent.is_file() and dest.exists():
                print('skip', k, '— a file already exists at', j['destination'])
                continue
            p = sent if sent.is_file() else dest
            why = problem(p, j, (notes.get(k) or j.get('original_check') or {}).get('verdict'))
            if why:
                print('skip', k, '—', why)
                continue
            m = front(p)
            if p is sent:
                dest.parent.mkdir(parents=True, exist_ok=True)
                sent.rename(dest)
            old = j.get('existing_translation')
            if old and old != j['destination'] and j.get('existing_scope') == 'abstract':
                j['abstract_translation'] = old
            j.update(status='translated', existing_translation=j['destination'], existing_scope=m['translation_scope'],
                     delivery=None, translated=str(m.get('added', TODAY)))
            accepted.append(k)
        if k in notes and j['status'] == 'translated':
            check = {x: notes[k].get(x) for x in ('verdict', 'note')}
            if {x: (j.get('original_check') or {}).get(x) for x in check} != check:
                j['original_check'] = dict(check, checked=TODAY)
                noted.append(k)
            rec = records.get(k)
            if rec and rec.get('status') == 'review':
                rec['status'] = 'verified' if notes[k]['verdict'] in ('complete', 'fragment') else 'incomplete'
    for name in sorted(left):
        print('left in the inbox', name, '— no job with status ready and this name')
    for k in sorted(set(notes) - {j['id'] for j in plan['jobs'] if j['status'] == 'translated'}):
        print('note not used', k, '— no translated job with this id')
    save(A / 'jobs.json', plan)
    save(A / 'capture.json', sorted(records.values(), key=lambda x: x['id']))
    write_index(plan['jobs'])
    subprocess.run([sys.executable, str(ROOT / '_agent/tools/link_companions.py')], check=True, cwd=ROOT)
    print('accepted:', len(accepted), *accepted)
    print('verdicts stored:', len(noted), *noted)


def summary(count):
    """The accepted translations by what they cover, in one sentence."""
    names = (('full', 'полные публикации'), ('partial', 'часть документа'), ('readme', 'README в сокращении'),
             ('flawed', 'с неполной копии'), ('unchecked', 'оригинал не сверен'))
    text = 'По объёму: ' + ', '.join(f'{name} — {count[k]}' for k, name in names if count[k]) + '.'
    return text + (f' Отдельно хранятся переводы аннотаций: {count["abstract"]}.' if count['abstract'] else '')


def write_index(jobs):
    done = [j for j in jobs if j['status'] == 'translated' and j.get('existing_translation') and (ROOT / j['existing_translation']).is_file()]
    rows, count = [], Counter()
    for j in sorted(done, key=lambda j: (str(j.get('source_date') or ''), j['id']), reverse=True):
        t = ROOT / j['existing_translation']
        m = front(t) if t.suffix == '.md' else {}
        title = (m.get('title') or j.get('original_title') or j['id']).replace('|', '/')
        orig = (j.get('original_title') or '').replace('|', '/')
        c = kind(j)
        count[c] += 1
        count['abstract'] += bool(j.get('abstract_translation'))
        scope = FLAWED[j['original_check']['verdict']] if c == 'flawed' else COVERS.get(c, c)
        rows.append(f"| {j.get('source_date') or '—'} | [{title}](../{j['existing_translation']}) | {orig} | "
                    f"{LANG.get(j.get('language'), j.get('language') or '')} | {scope} | "
                    f"[оригинал](../{j['original_path']}) · [карточка](../{j['source_card']}) |")
    body = ['---', 'kind: index', 'title: Переводы на русский', f"added: '2026-12-21'", 'sources: []',
            'tags:', '- source', '- catalog', 'generated_by: accept.py', '---', '',
            '# Переводы на русский', '',
            '[Книга](../README.md) · [Порядок перевода и приёмки](../_agent/TRANSLATIONS.md) · [Реестр заданий](../_agent/translations/jobs.json) · [Документы](../_documents/README.md)', '',
            f'Принято переводов: {len(done)}. ' + summary(count) + ' Каждый перевод лежит рядом с сохранённым оригиналом и '
            'сверен с ним по SHA-256. Перевод сделан с локальной копии, а не с текущей версии страницы. Код, команды, '
            'идентификаторы и список литературы оставлены как в оригинале.', '',
            'Пометка «неполная копия» означает, что сохранён не весь документ и переведено только то, что есть. '
            'Такие переводы не входят в число полных, их источники ждут повторного получения.', '',
            '| Дата | Перевод | Оригинальный заголовок | Язык | Объём | Файлы |', '| --- | --- | --- | --- | --- | --- |', *rows, '']
    (ROOT / '_translations/README.md').write_text('\n'.join(body), encoding='utf-8')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else None)
