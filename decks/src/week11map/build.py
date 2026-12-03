# Chapter 11, "A Church Called Liberty" (Raccoon John Smith, Walter Scott and the recovery of assurance, 1804-1828), as a map deck:
# the slides in decks/src/week11/slides.py. Same builder as Chapters 4-9 (decks/src/mapdeck.py).
#   python3 decks/src/week11map/build.py   ->  decks/chapter11.html
# Quotations: python3 decks/src/week11/check_quotes.py
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_H, '..'))
import mapdeck, resources as R

SIDE = [
    # (label, first-slide anchor, last-slide anchor)
    ('How he got the name', 'Side path &middot; how he got the name', 'Side path &middot; how he got the name'),
    ('Three doors', 'Side path &middot; who was waiting, and where', 'Side path &middot; who was waiting, and where'),
    ('Wesley', 'Side path &middot; Wesley', 'Side path &middot; Wesley'),
    ('The trial of experience', 'Side path &middot; the trial of experience', 'Side path &middot; the trial of experience'),
    ('Nancy', 'Side path &middot; Nancy', 'Side path &middot; Nancy'),
    ('Lunenburg', 'Side path &middot; Lunenburg', 'Side path &middot; Lunenburg'),
]
SECTIONS = [
    ('Opening', 'Where do we meet'),
    ('The ride home', 'A father rides home'),
    ('The young man who waited', 'Stockton&rsquo;s Valley, Kentucky<br>1804'),
    ('The fire', 'had a sweet voice'),
    ('Not only Smith', 'If I am one of the elect'),
    ('The mourners', 'Willing to come,'),
    ('Smith&rsquo;s turn', 'we are all in the dark'),
    ('Walter Scott', 'Meanwhile, on the Western Reserve'),
    ('The recovery of assurance', 'The recovery<br>of assurance'),
    ('Homecoming', 'Nevertheless I am baptized'),
    ('A current voice', 'Rowan Williams, <i>Being Christian</i>'),
    ('Candor', 'The same immediacy, read two ways'),
    ('His mother', 'wretchedness of hope deferred'),
    ('Close', 'Today&rsquo;s idea'),
]
def docs(between, clean): return R.docs(between, clean, [])

mapdeck.build({
    'part': '11', 'key': 'w11', 'chapter': 'Chapter 11', 'title': 'Chapter 11 &middot; A Church Called Liberty',
    'page_title': 'Chapter 11 &middot; A Church Called Liberty',
    'out': 'decks/chapter11.html', 'source': 'decks/src/week11/slides.py', 'built_by': 'decks/src/week11map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': R.SHORT, 'doc_doors': [], 'doc_order': R.doc_order,
})

# slim the embedded images, as Chapter 9 does (reuse Chapter 8's slim())
src = open(os.path.join(_H, '..', 'week8map', 'build.py')).read()
i = src.index('def slim('); j = src.index("slim('decks/chapter8.html')")
exec(src[i:j])
slim('decks/chapter11.html')
