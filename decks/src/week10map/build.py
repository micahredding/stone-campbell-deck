# Chapter 10, "A Church Called Liberty" (Raccoon John Smith, Walter Scott and the recovery of assurance, 1804-1828), as a map deck:
# the slides in decks/src/week10/slides.py. Same builder as Chapters 4-9 (decks/src/mapdeck.py).
#   python3 decks/src/week10map/build.py   ->  decks/chapter10.html
# Quotations: python3 decks/src/week10/check_quotes.py
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_H, '..'))
import mapdeck, resources as R

SIDE = [
    # (label, first-slide anchor, last-slide anchor)
    ('A Presbyterian boy', 'Side path &middot; a Presbyterian boy', 'If I am one of the elect'),
    ('How he got the name', 'Side path &middot; how he got the name', 'Side path &middot; how he got the name'),
    ('Three doors', 'Side path &middot; who was waiting, and where', 'Side path &middot; who was waiting, and where'),
    ('Wesley', 'Side path &middot; Wesley', 'Side path &middot; Wesley'),
    ('The trial of experience', 'Side path &middot; the trial of experience', 'Side path &middot; the trial of experience'),
    ('Nancy', 'Side path &middot; Nancy', 'Side path &middot; Nancy'),
    ('Lunenburg', 'Side path &middot; Lunenburg', 'Side path &middot; Lunenburg'),
]
SECTIONS = [
    ('Opening', 'Which image depicts baptism?'),
    ('I. Infant Damnation', 'Infant Damnation</h1>'),
    ('II. The Mourners&rsquo; Bench', 'The Mourners&rsquo; Bench</h1>'),
    ('III. Welcome', 'Welcome</h1>'),
    ('IV. Priesthood', 'Priesthood</h1>'),
    ('V. Choosing the Moment', 'Choosing the Moment</h1>'),
    ('Close', 'Today&rsquo;s idea'),
]
def docs(between, clean): return R.docs(between, clean, [])

mapdeck.build({
    'part': '10', 'key': 'w10', 'chapter': 'Chapter 10', 'title': 'Chapter 10 &middot; A Church Called Liberty',
    'page_title': 'Chapter 10 &middot; A Church Called Liberty',
    'out': 'decks/chapter10.html', 'source': 'decks/src/week10/slides.py', 'built_by': 'decks/src/week10map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': R.SHORT, 'doc_doors': [], 'doc_order': R.doc_order,
})

# slim the embedded images, as Chapter 9 does (reuse Chapter 8's slim())
src = open(os.path.join(_H, '..', 'week8map', 'build.py')).read()
i = src.index('def slim('); j = src.index("slim('decks/chapter8.html')")
exec(src[i:j])
slim('decks/chapter10.html')
