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
    ('Our predecessors saw it', 'This creed system has been the fruitful source', 'This creed system has been the fruitful source'),
    ('The proposition', 'spontaneous generation and progressive development', 'spontaneous generation and progressive development'),
    ('Campbell to Rice', 'the march of mind has been onward and upward', 'the march of mind has been onward and upward'),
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
