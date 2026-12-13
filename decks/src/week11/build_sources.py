# Chapter 11's own documents for the document view (z): the Garfield sources, from the research vault's
# archive.org OCR texts (all public domain: Smith 1925, Hinsdale 1882). Writes decks/src/week11/sources/*.html.
# Micah, 2026-12-12: "find the documents for Garfield's letter, so I have access to them from the slides".
#   python3 decks/src/week11/build_sources.py
import os, re, html

_H = os.path.dirname(os.path.abspath(__file__))
VAULT = os.path.expanduser('~/Dropbox/3/research/stone-campbell-research/91 Extracted Text/')

# (key, file, first line, last line (1-based, inclusive), page of the first line, note)
GROUPS = [
    ('gsm', 'The Life and Letters of James Abram Garfield Vol 1 (T. C. Smith 1925).txt', 5979, 6736, 122,
     'Theodore Clarke Smith, <i>The Life and Letters of James Abram Garfield</i>, vol. I (1925), pp. 122&ndash;137: '
     'the Denton debate, Dec. 1858 &ndash; Jan. 1859, in Garfield&rsquo;s letters'),
    ('ghe', 'President Garfield and Education (B. A. Hinsdale 1882).txt', 1001, 1576, 36,
     'B. A. Hinsdale, <i>President Garfield and Education</i> (1882), pp. 36&ndash;53: Garfield the Hiram student and principal'),
    ('gwk', 'The Works of James Abram Garfield Vol 1 (ed. B. A. Hinsdale 1882).txt', 22396, 22688, 443,
     'Garfield, &ldquo;The Ninth Census,&rdquo; House of Representatives, April 6, 1869, in <i>The Works of James Abram Garfield</i>, '
     'ed. B. A. Hinsdale, vol. I (1882), pp. 443&ndash;449'),
]

HEAD = re.compile(r'^(\d{2,3}\s+[A-Z][A-Z“”"\'?.,\s]+|[A-Z][A-Z“”"\'?.,\s]+\s\d{2,3})\.?\s*$')

def extract(fn, a, b, page):
    L = open(VAULT + fn, encoding='utf-8', errors='replace').read().split('\n')[a - 1:b]
    paras, cur, first = [], [], True
    def flush():
        if cur:
            t = ' '.join(cur)
            t = re.sub(r'(\w)- (\w)', r'\1\2', t)          # line-break hyphens
            t = re.sub(r'\s+', ' ', t).strip()
            paras.append(t); cur.clear()
    if not HEAD.match(L[0].strip()):                      # starts at a chapter opening, which has no running head
        cur.append('[p. %d]' % page); first = False
    for raw in L:
        l = raw.strip()
        if HEAD.match(l) and len(l) < 70:
            n = int(re.search(r'\d{2,3}', l).group())
            # trust the printed number when it is plausible (a running head can be missing or misread)
            page = n if (first and abs(n - page) <= 2) or (not first and 0 < n - page <= 3) else page + 1
            first = False
            cur.append('[p. %d]' % page)
            continue
        if not l: flush(); continue
        cur.append(l)
    flush()
    return paras

if __name__ == '__main__':
    os.makedirs(os.path.join(_H, 'sources'), exist_ok=True)
    for key, fn, a, b, page, note in GROUPS:
        ps = extract(fn, a, b, page)
        out = ['<p class=src-note>%s. Machine-read text (archive.org OCR, in the research vault&rsquo;s 91 Extracted Text), '
               'line-break hyphens removed; [p. N] marks the printed page. Public domain.</p>' % note]
        out += ['<p>%s</p>' % html.escape(p, quote=False) for p in ps]
        open(os.path.join(_H, 'sources', key + '.html'), 'w').write('\n'.join(out) + '\n')
        print(key, len(ps), 'paragraphs')
