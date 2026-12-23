"""List what a saved copy lost from its web page. Needs lxml. Run from the root of a checkout:

    python3 -I _agent/tools/page_gaps.py page.html _documents/originals/<id>/<id>.original.md

The extractor used by snapshot_sources.py sometimes drops section headings, captions, lists or a block in the
middle of a page. This script takes headings, paragraphs, list items, captions and table cells inside <article>
or <main> of the page and prints those whose words are absent from the copy, in page order. Menus and "related"
links can appear in the list, so read it before calling a copy incomplete. Nothing is written.
snapshot_sources.py stores the number of such blocks as `gaps` in capture.json.
"""
import re, sys
from lxml import html

SKIP = {'nav', 'footer', 'aside', 'script', 'style', 'noscript', 'form', 'button', 'svg', 'template'}
BLOCKS = {'h1', 'h2', 'h3', 'h4', 'h5', 'h6', 'p', 'li', 'figcaption', 'blockquote', 'td', 'pre'}


def plain(text):
    """Letters and digits only: markup, quotes, spaces and link targets do not matter."""
    text = re.sub(r'\]\(<?[^)\s]*>?\)', ' ', text)
    return re.sub(r'[\W_]+', '', text).casefold()


def missing(page, copy):
    """Return [(tag, text)] for blocks of the page (str or bytes) that the copy (str) does not contain."""
    if isinstance(page, bytes):  # without a charset in the first bytes lxml guesses Latin-1
        try:
            page = page.decode('utf-8-sig')
        except UnicodeDecodeError:
            pass
    if isinstance(page, str):
        page = re.sub(r'^\s*<\?xml[^>]*\?>', '', page)
    doc = html.fromstring(page)
    roots = doc.xpath('//article') or doc.xpath('//main') or doc.xpath('//body')
    root = max(roots, key=lambda r: len(r.text_content()))
    mains = doc.xpath('//main')
    if mains and len(root.text_content()) < len(mains[0].text_content()) / 2:
        root = mains[0]
    saved, out, seen = plain(copy), [], set()
    for el in root.iter():
        if el.tag not in BLOCKS or any(a.tag in SKIP for a in el.iterancestors()) or el.xpath('.//p|.//li|.//td|.//h2|.//h3'):
            continue
        text = ' '.join(' '.join(el.xpath('.//text()[not(ancestor::script or ancestor::style)]')).split())
        key = plain(text)
        if len(key) < (4 if el.tag[0] == 'h' else 25) or key in seen:
            continue
        seen.add(key)
        # A long block counts as present when most of its 40-character pieces are there: small edits do not matter.
        parts = [key[i:i + 40] for i in range(0, max(1, len(key) - 39), 40)]
        if sum(p in saved for p in parts) < 0.6 * len(parts):
            out.append((el.tag, text))
    return out


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    with open(sys.argv[1], 'rb') as f, open(sys.argv[2], encoding='utf-8') as g:
        found = missing(f.read(), g.read())
    for tag, text in found:
        print(f'{tag:10} {text[:160]}')
    print('missing blocks:', len(found))
