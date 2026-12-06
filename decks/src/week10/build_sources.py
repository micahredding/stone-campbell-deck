# Chapter 10's source documents for the deck's document view (press the document key on a quote slide).
# For every on-screen quotation (data-chk=<key>), find it in its full text in the research database, take the
# surrounding passage (about a page), clean the OCR (running heads, line-break hyphens), and write one reading
# document per source to decks/src/week10/sources/. The map build then marks each quotation inside them.
#   python3 decks/src/week10/build_sources.py [DB]
import html, os, re, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(H, '..', '..', '..'))
DB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, '..', 'stone-campbell-database')
sys.argv = [sys.argv[0], DB, '/dev/null']
cq = {'__file__': os.path.join(H, 'check_quotes.py')}
exec(open(os.path.join(H, 'check_quotes.py')).read().split('spec = importlib')[0], cq)   # SRC table only
SRC = cq['SRC']
spec = importlib.util.spec_from_file_location('w10', os.path.join(H, 'slides.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)

GROUPS = [   # (doc key, title, sub, source keys)
    ('w10wil', 'J. A. Williams, <i>Life of Elder John Smith</i> (1870)', 'The passages quoted this morning, in their context &middot; machine-read from the Internet Archive scan', ['wil']),
    ('w10bax', 'William Baxter, <i>Life of Elder Walter Scott</i> (1874)', 'The passages quoted this morning, in their context &middot; machine-read from the scan', ['bax']),
    ('w10hay', 'A. S. Hayden, <i>Early History of the Disciples in the Western Reserve</i> (1875)', 'The passages quoted this morning, in their context &middot; machine-read from the scan', ['hay']),
    ('w10ac', 'Alexander Campbell and Richardson', '<i>Christian Baptist</i> (1827&ndash;28), <i>Millennial Harbinger</i> (1830, 1837), <i>The Christian System</i>, Richardson&rsquo;s <i>Memoirs</i> &middot; machine-read', ['cb4', 'cb5', 'mh30', 'mh37', 'cs', 'rich2']),
    ('w10oth', 'Other witnesses', 'Stone, Purviance, Finley, Rogers, Scott&rsquo;s <i>Evangelist</i>, the Orthodox service book &middot; machine-read', ['sto', 'pur', 'fin', 'rog', 'ev34', 'ev41', 'hap']),
]
NAMES = {'cb4': '<i>Christian Baptist</i>, vol. 4 (1827)', 'cb5': '<i>Christian Baptist</i>, vol. 5 (1828)', 'mh30': '<i>Millennial Harbinger</i> (1830)',
         'mh37': '<i>Millennial Harbinger</i> (1837)', 'cs': '<i>The Christian System</i> (1839)', 'rich2': 'Richardson, <i>Memoirs of Alexander Campbell</i>',
         'sto': 'Barton W. Stone, <i>Biography</i> (1847)', 'pur': 'Levi Purviance, <i>Biography of Elder David Purviance</i> (1848)',
         'fin': '<i>Autobiography of Rev. James B. Finley</i> (1855)', 'rog': '<i>Autobiography of Elder Samuel Rogers</i> (1880)',
         'ev34': 'Walter Scott, <i>The Evangelist</i>, April 1834', 'ev41': 'Walter Scott, <i>The Evangelist</i>, June 1841', 'hap': 'Hapgood, <i>Service Book</i> (1906)'}

def items(s):
    pairs = re.findall(r'<span class=q data-chk="([^"]+)">(.*?)</span></p>', s, re.S)
    if pairs: return pairs
    k = re.search(r'data-chk="([^"]+)"', s)
    if not k: return []
    q = re.search(r'<span class=q>(.*?)</span></p>', s, re.S)
    return [(k.group(1), q.group(1))] if q else []

HEAD = re.compile(r'^\s*(?:[\dIlO]{1,4}\s+)?[A-Z][A-Z\s.,\'’&;:\-^*]{10,}(?:\s+[\dIlO/]{1,4})?\s*$')
def raw_lines(path):
    return open(path, encoding='utf-8', errors='replace').read().split('\n')
def norm_index(text):
    n, mp = [], []
    for i, c in enumerate(text):
        if c.isalnum(): n.append(c.lower()); mp.append(i)
    return ''.join(n), mp
def nz(t): return ''.join(c.lower() for c in t if c.isalnum())

def clean_block(lines):
    out = []
    for l in lines:
        if HEAD.match(l) or re.match(r'^\s*(##\s*Page\s*\d+|\[Page \d+\]|[\d\s.•\-–—]{1,8})\s*$', l): continue
        out.append(l.rstrip())
    t = '\n'.join(out)
    t = re.sub(r'(\w)-\s*\n\s*(\w)', r'\1\2', t)            # line-break hyphens
    paras = [re.sub(r'\s+', ' ', p).strip() for p in re.split(r'\n\s*\n', t)]
    paras = [p for p in paras if len(p) > 1]
    joined = []
    for p in paras:                                   # rejoin a paragraph split by a page break
        if joined and (not re.search(r'[.!?:"”\')]$', joined[-1]) or p[:1].islower()):
            joined[-1] += ' ' + p
        else: joined.append(p)
    paras = joined
    if paras and paras[0][:1].islower():              # start at the first full sentence
        m0 = re.search(r'[.!?]["”]?\s+(?=["“A-Z])', paras[0])
        paras[0] = paras[0][m0.end():] if m0 else paras[0]
    t = '\n\n'.join(paras)
    t = re.sub(r'\s+([;:,.!?])', r'\1', t).replace('  ', ' ')
    return t

hits = {}   # source key -> list of (start_line, end_line, label)
for i, s in enumerate(m.S, 1):
    vis = re.sub(r'<aside class=notes>.*?</aside>', '', s, flags=re.S)
    page = re.search(r'pp?\.\s*([\d&ndash;\-–]+)', vis)
    eyebrow = re.search(r'<div class=eyebrow[^>]*>(.*?)</div>', vis, re.S)
    for k, q in items(s):
        if k not in SRC: continue
        q = html.unescape(re.sub(r'<[^>]+>', '', q))
        seg = max(re.split(r'…|\.\.\.', q), key=lambda x: len(nz(x)))
        L = raw_lines(SRC[k]); text = '\n'.join(L)
        n, mp = norm_index(text); t = nz(seg)
        j = n.find(t)
        if j < 0: j = n.find(t[:30])
        if j < 0:                                     # a page break inside the opening words: find the end instead
            e = n.find(t[-30:]); j = max(0, e - len(t) + 30) if e >= 0 else -1
        if j < 0: print('  not found:', k, q[:60]); continue
        line = text.count('\n', 0, mp[j])
        endc = mp[min(len(mp) - 1, j + len(t) - 1)] if n.find(t) >= 0 else mp[j]
        line2 = text.count('\n', 0, endc)
        a, b = max(0, line - 22), min(len(L) - 1, line2 + 22)
        while a > 0 and L[a].strip(): a -= 1          # back to a paragraph break
        while b < len(L) - 1 and L[b].strip(): b += 1   # on to a paragraph break
        label = html.unescape(re.sub(r'<[^>]+>', '', eyebrow.group(1))).strip() if eyebrow else ''
        pg = html.unescape(page.group(1)) if page else ''
        hits.setdefault(k, []).append([a, b, label, pg])

os.makedirs(os.path.join(H, 'sources'), exist_ok=True)
for key, title, sub, keys in GROUPS:
    body = ['<p class=src-note>%s. The passages around each quotation on this morning&rsquo;s slides, in the order they stand in the book; '
            'machine-read text, with running heads and line-break hyphens removed. Headings name the slide; page numbers are the slide&rsquo;s citation.</p>' % title]
    for k in keys:
        if k not in hits: continue
        L = raw_lines(SRC[k])
        hs = sorted(hits[k])
        merged = []
        for a, b, lab, pg in hs:
            if merged and a <= merged[-1][1] + 2:
                merged[-1][1] = max(merged[-1][1], b); merged[-1][2].append((lab, pg))
            else: merged.append([a, b, [(lab, pg)]])
        if len(keys) > 1: body.append('<h2>%s</h2>' % NAMES.get(k, k))
        for a, b, labs in merged:
            names = '; '.join(sorted(set(('%s (p. %s)' % (l, p) if p else l) for l, p in labs if l or p)))
            body.append('<h3>%s</h3>' % html.escape(names, quote=False))
            for p in clean_block(L[a:b + 1]).split('\n\n'):
                body.append('<p>%s</p>' % html.escape(p, quote=False))
    open(os.path.join(H, 'sources', key + '.html'), 'w').write('\n'.join(body) + '\n')
    print(key, sum(len(hits.get(k, [])) for k in keys), 'quotations')
