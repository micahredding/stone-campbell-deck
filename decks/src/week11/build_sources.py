# Chapter 11's own documents for the document view (z), from the research vault's archive.org OCR texts
# (all public domain: Smith 1925, Hinsdale 1882, Campbell 1847 and 1861). Writes decks/src/week11/sources/*.html.
# Micah, 2026-12-12: "find the documents for Garfield's letter, so I have access to them from the slides";
# then "can I get the document functionality for 19-20" and "and the letters to his daughter".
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
    ('csf', 'Popular Lectures and Addresses (Alexander Campbell 1863).md', 6584, 7670, 141,
     'Alexander Campbell, &ldquo;Supernatural Facts,&rdquo; an address to the Maysville Lyceum, 1839, in <i>Popular Lectures and Addresses</i> '
     '(Philadelphia, 1861; archive.org popularlecturesa00camp), pp. 141&ndash;164'),
    ('cl3', 'Campbell, Letters from Europe No. III, to Clarinda (Millennial Harbinger 1847, pp. 453-463).txt', 6, 527, 453,
     'Alexander Campbell, &ldquo;Letters from Europe&rdquo; No. III, to his daughter Clarinda, at sea, May 26, 1847, '
     '<i>Millennial Harbinger</i> 1847, pp. 453&ndash;463'),
    ('cl18', 'Campbell, Letters from Europe No. XVIII, to Clarinda (Millennial Harbinger 1847, pp. 686-695).txt', 6, 522, 686,
     'Alexander Campbell, &ldquo;Letters from Europe&rdquo; No. XVIII, to his daughter Clarinda, London, 1847, '
     '<i>Millennial Harbinger</i> 1847, pp. 686&ndash;695'),
]

# Popular Lectures prints the page number on its own line, above the running head on even pages and below it
# on odd ones; some pages have only one of the two, and the OCR misreads some numbers (149 as 119).
BARE = {'csf'}
RHEAD = re.compile(r'^S[A-Z]{8,}\s+FACTS\.?$')
NUM = re.compile(r'^\d{1,3}$')

def bare_marks(L, page):
    out = [None] * len(L)                      # per line: a page number to mark there, or 'drop'
    def near(i, d):
        k = i + d
        while 0 <= k < len(L) and abs(k - i) <= 4:
            if L[k].strip():
                return k if NUM.match(L[k].strip()) else None
            k += d
        return None
    for i, raw in enumerate(L):
        if i == 0 or not RHEAD.match(raw.strip()):
            continue
        b, a = near(i, -1), near(i, 1)
        nb = int(L[b].strip()) if b is not None else None
        na = int(L[a].strip()) if a is not None else None
        if nb is not None and 0 < nb - page <= 2:
            page = nb; out[i] = page
            if na is not None and na == page + 1:
                page = na; out[a] = page
        elif na is not None and 0 < na - page <= 2:
            page = na; out[i] = page
        else:
            page += 1; out[i] = page
        for k in (b, a):
            if k is not None and out[k] is None: out[k] = 'drop'
    for i, raw in enumerate(L):
        if out[i] is None and NUM.match(raw.strip()):
            out[i] = 'drop'                    # stray numbers: page numbers already used, signature marks
    return out

HEAD = re.compile(r'^(\d{2,3}\s+[A-Z][A-Z“”"\'?.,\s]+|[A-Z][A-Z“”"\'?.,\s]+\s\d{2,3})\.?\s*$')

def extract(fn, a, b, page, bare=False):
    L = open(VAULT + fn, encoding='utf-8', errors='replace').read().split('\n')[a - 1:b]
    paras, cur, first = [], [], True
    marks = bare_marks(L, page) if bare else None
    def flush():
        if cur:
            t = ' '.join(cur)
            t = re.sub(r'(\w)- (\w)', r'\1\2', t)          # line-break hyphens
            t = re.sub(r'\s+', ' ', t).strip()
            paras.append(t); cur.clear()
    if bare or not HEAD.match(L[0].strip()):              # starts at a chapter opening, which has no running head
        cur.append('[p. %d]' % page); first = False
    for i, raw in enumerate(L):
        l = raw.strip()
        if bare:
            m = marks[i]
            if m == 'drop': continue
            if m is not None:
                flush(); cur.append('[p. %d]' % m); continue
        elif HEAD.match(l) and len(l) < 70:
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
        ps = extract(fn, a, b, page, key in BARE)
        out = ['<p class=src-note>%s. Machine-read text (archive.org OCR, in the research vault&rsquo;s 91 Extracted Text), '
               'line-break hyphens removed; [p. N] marks the printed page. Public domain.</p>' % note]
        out += ['<p>%s</p>' % html.escape(p, quote=False) for p in ps]
        open(os.path.join(_H, 'sources', key + '.html'), 'w').write('\n'.join(out) + '\n')
        print(key, len(ps), 'paragraphs')
