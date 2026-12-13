# Chapter 11, "Restoration and Science", as a map deck: the slides in decks/src/week11/slides.py.
# Same builder as Chapters 4-12 (decks/src/mapdeck.py).
#   python3 decks/src/week11map/build.py        ->  decks/chapter11.html
# Edit text in the page: python3 decks/edit.py 11 (decks/EDIT_MODE.md)
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_H, '..'))
import mapdeck, resources as R

SIDE = [
    # (label, first-slide anchor, last-slide anchor)
    # Micah, 2026-12-11: the proposition, the reason-goes-on-without-the-church run, and Campbell to Rice go to side paths
    ('The Iguanodon rebuilt', 'What the Iguanodon looked like', 'Its kind, mounted'),
    ('The Megalosaurus', 'The Megalosaurus jaw, 1824', 'Crystal Palace, 1854'),
    ('Our predecessors saw it', 'This creed system has been the fruitful source', 'The antidote to unbelief'),
    ('Science of Scripture', 'Science of Scripture', 'the historical circumstances of the book'),  # Micah 2026-12-12: "science of the bible goes into side path"
    ('The reign of law', 'the reign of law;', 'the reign of law;'),  # Micah 2026-12-12: "40 on law goes into side path"
    ('The proposition', 'spontaneous generation and progressive development', 'spontaneous generation and progressive development'),
    ('Campbell to Rice', 'the march of mind has been onward and upward', 'the march of mind has been onward and upward'),
    ('More voices', 'The naturall Philosophie of Aristotle', 'the office of a true priest of the sense'),  # Micah 2026-12-12: V is evidence, no extra complexity
    ('The reform continues', 'The reform continues', 'ours to continue in our time'),
    ('The Bible in their hands', 'The Bible in their hands', 'The Bible in their hands'),
]
SECTIONS = [
    # anchors: a data-a marker on the slide, not its words, so editing the words (decks/edit.py) never breaks the build
    ('Opening', 'data-a=title'),
]
def docs(between, clean):
    return []   # the source documents for the document view (z), once the chapter quotes them
CONF = {
    'part': '11', 'key': 'w11', 'chapter': 'Chapter 11', 'title': 'Chapter 11 &middot; Restoration and Science',
    'page_title': 'Chapter 11 &middot; Restoration and Science',
    'out': 'decks/chapter11.html', 'source': 'decks/src/week11/slides.py', 'built_by': 'decks/src/week11map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': dict(R.SHORT), 'doc_doors': [], 'doc_order': R.doc_order,
}
mapdeck.build(CONF)

# slim the embedded images, as Chapters 9, 10 and 12 do (reuse Chapter 8's slim())
src = open(os.path.join(_H, '..', 'week8map', 'build.py')).read()
i = src.index('def slim('); j = src.index("slim('decks/chapter8.html')")
exec(src[i:j])
slim('decks/chapter11.html')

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
                 'html': clean(ben_html())}]
    def order_r(vis, K):
        return [K.index('ben')] if ('Subiaco' in vis and 'ben' in K) else []
    mapdeck.build(dict(CONF, out='decks/chapter11-research.html', docs=docs_r,
                       short=dict(R.SHORT, ben='Benedict at Subiaco'), doc_order=order_r,
                       page_title='Chapter 11 &middot; research copy'))
    slim('decks/chapter11-research.html')
