# Chapter 11, "Restoration and Science", as a map deck: the slides in decks/src/week11/slides.py.
# Same builder as Chapters 4-12 (decks/src/mapdeck.py).
#   python3 decks/src/week11map/build.py        ->  decks/chapter11.html
# Edit text in the page: python3 decks/edit.py 11 (decks/EDIT_MODE.md)
import os, re, sys
_H = os.path.dirname(os.path.abspath(__file__))
_HERE = _H   # kept: the research-copy block below rebinds _H to the html module
sys.path.insert(0, os.path.join(_H, '..'))
import mapdeck, resources as R

SIDE = [
    # (label, first-slide anchor, last-slide anchor)
    # Micah, 2026-12-11: the proposition, the reason-goes-on-without-the-church run, and Campbell to Rice go to side paths
    ('Deism, Atheism, Skepticism', 'data-a=deism', 'data-a=deism'),  # Micah 2026-12-13: a copy of Campbell 1829 (Owen debate) off 'No creed' (slide 34)
    ('The Iguanodon rebuilt', 'What the Iguanodon looked like', 'Its kind, mounted'),
    ('The Megalosaurus', 'The Megalosaurus jaw, 1824', 'Crystal Palace, 1854'),
    ('Our predecessors saw it', 'Our predecessors saw it', 'The antidote to unbelief'),
    ('Science of Scripture', 'Science of Scripture', 'the historical circumstances of the book'),  # Micah 2026-12-12: "science of the bible goes into side path"
    ('The reign of law', 'the reign of law;', 'the reign of law;'),  # Micah 2026-12-12: "40 on law goes into side path"
    ('The proposition', 'spontaneous generation and progressive development', 'spontaneous generation and progressive development'),
    ('Campbell to Rice', 'the march of mind has been onward and upward', 'the march of mind has been onward and upward'),
    ('More voices', 'The naturall Philosophie of Aristotle', 'the office of a true priest of the sense'),  # Micah 2026-12-12: V is evidence, no extra complexity
    ('The reform continues', 'The reform continues', 'ours to continue in our time'),
    ('Universal validity', 'What has universal validity', 'What has universal validity'),  # Micah 2026-12-13: "61 side path"
    ('Garrison, 1891', 'perpetual progress in the knowledge of our Lord Jesus Christ', 'perpetual progress in the knowledge of our Lord Jesus Christ'),  # Micah 2026-12-13: "side path garrison's first slide"
    ('The Bible in their hands', 'enshrouded in an impenetrable mystery', 'The Bible in their hands'),  # Micah 2026-12-12: Garrison's "Before" joins it
]
SECTIONS = [
    # anchors: a data-a marker on the slide, not its words, so editing the words (decks/edit.py) never breaks the build
    ('Opening', 'data-a=title'),
]
# Chapter 11's own documents: the Garfield sources, built by decks/src/week11/build_sources.py (public domain)
# Micah, 2026-12-12: "find the documents for Garfield's letter, so I have access to them from the slides"
_bs = open(os.path.join(_H, '..', 'week11', 'build_sources.py')).read()
_g0 = _bs.index('GROUPS = [') + len('GROUPS = ')
GROUPS = eval(_bs[_g0:_bs.index('\n]\n', _g0) + 2])
def docs(between, clean):
    return [{'key': k, 'title': t.split(':')[0] if False else t, 'sub': 'Archive.org OCR text from the research vault; [p. N] marks the printed page',
             'html': clean(open(os.path.join(_HERE, '..', 'week11', 'sources', k + '.html')).read())}
            for k, _f, _a, _b, _p, t in GROUPS]
def doc_order(vis, K):
    has = lambda *k: [K.index(x) for x in k if x in K]
    if '<i>Popular Lectures</i>' in vis: return has('csf')
    if re.search(r'Harbinger</i> 1847, pp?\. 69\d', vis): return has('cl18')
    if re.search(r'Harbinger</i> 1847, pp?\. 45\d', vis): return has('cl3')
    if 'Smith I' in vis: return has('gsm')
    if '<i>Works</i>, ed. Hinsdale' in vis: return has('gwk')
    if 'Science at Hiram' in vis: return has('ghe', 'gsm')
    return R.doc_order(vis, K)
CONF = {
    'part': '11', 'key': 'w11', 'chapter': 'Chapter 11', 'title': 'Chapter 11 &middot; Science &amp; Reason',
    'page_title': 'Chapter 11 &middot; Science &amp; Reason',
    'out': 'decks/chapter11.html', 'source': 'decks/src/week11/slides.py', 'built_by': 'decks/src/week11map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': dict(R.SHORT, gsm='Smith, <i>Life and Letters</i> I', ghe='Hinsdale, <i>Garfield and Education</i>', gwk='Garfield, <i>Works</i> I', csf='Campbell, &ldquo;Supernatural Facts&rdquo; (1839)', cl3='Campbell to Clarinda, at sea (1847)', cl18='Campbell to Clarinda, London (1847)'), 'doc_doors': [], 'doc_order': doc_order,
}
mapdeck.build(CONF)

# slim the embedded images, as Chapters 9, 10 and 12 do (reuse Chapter 8's slim())
src = open(os.path.join(_H, '..', 'week8map', 'build.py')).read()
i = src.index('def slim('); j = src.index("slim('decks/chapter8.html')")
exec(src[i:j])
slim('decks/chapter11.html')

# The taught Chapter 11 for the public site (Micah, 2026-12-13: "Ok this is how it was taught. Save it as is, push a copy to the live s-c site."):
# the spine only, images slimmed to 960 px; CH11_PUBLIC drops the two images not cleared for publication and credits the Benedict photo. Not committed here.
# Publish with stone-campbell's scripts/strip-deck-notes.mjs decks/chapter11-taught.html site/decks/week-11.html.
os.environ['CH11_PUBLIC'] = '1'
sys.modules.pop('slides', None)
mapdeck.build(dict(CONF, key='w11t', out='decks/chapter11-taught.html', doc_doors=[], drop_side=True))
del os.environ['CH11_PUBLIC']; sys.modules.pop('slides', None)
slim('decks/chapter11-taught.html', max_side=960)

# ---- Micah's research copy (local only; gitignored, never pushed) -------------------------------
# Micah, 2026-12-12: "pull the document into the slideshow material so I can view the quotes in the deck itself";
# "This isn't part of what goes on the live site. It's just for my research and evaluation purposes."
# The Subiaco address is a copyrighted translation, so it is read from his Library copy at build time and
# written only to decks/chapter11-research.html, which .gitignore keeps out of the repository and the site.
BEN = os.path.expanduser('~/Dropbox/3/Library/Ratzinger, Joseph/The Essential Pope Benedict XVI (2008)/ratzinger2008essential.txt')
if os.path.exists(BEN):
    import html as _H, re
    def ben_html():
        L = open(BEN).read().split('\n')
        a = next(i for i, l in enumerate(L) if l.startswith('We are living in a time of great dangers'))
        b = next(i for i, l in enumerate(L) if i > a and l.startswith('will be able to lead all to eternal life'))
        out, para, page = [], [], 325
        def flush():
            if para: out.append('<p>' + _H.escape(' '.join(para)) + '</p>'); para.clear()
        for l in L[a:b + 1]:
            l = l.replace('ﬁ', 'fi').replace('ﬂ', 'fl').strip()
            m = re.match(r'\[\[page (\d+)\]\]$', l)
            if m: page = int(m.group(1)) - 42; para.append('[p. %d]' % page); continue
            if not l or l == str(page) or l.startswith('t h e e s se n t i a l'): continue
            if l.isupper() and len(l) < 60: flush(); out.append('<h3>' + _H.escape(l) + '</h3>'); continue
            para.append(l)
            if len(l) < 70 and l[-1:] in '.?!”:' : flush()
        flush()
        return '\n'.join(out)
    def docs_r(between, clean):
        return [{'key': 'ben', 'title': 'Joseph Ratzinger, &ldquo;Europe&rsquo;s Crisis of Culture&rdquo; (Subiaco, April 1, 2005)',
                 'sub': 'In <i>The Essential Pope Benedict XVI</i> (2008), pp. 325&ndash;336 &middot; Micah&rsquo;s Library copy, machine-read; [p. N] marks the printed page &middot; research copy only, not on the site',
                 'html': clean(ben_html())}] + docs(between, clean)
    def order_r(vis, K):
        return [K.index('ben')] if ('Subiaco' in vis and 'ben' in K) else doc_order(vis, K)
    mapdeck.build(dict(CONF, out='decks/chapter11-research.html', docs=docs_r,
                       short=dict(CONF['short'], ben='Benedict at Subiaco'), doc_order=order_r,
                       page_title='Chapter 11 &middot; research copy'))
    slim('decks/chapter11-research.html')
