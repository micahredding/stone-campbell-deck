# Chapter 9, "The Tale of a Young Universalist" (Aylett Raines, 1828; then N. T. Wright), as a map deck:
# the slides in decks/src/week9/slides.py. Same builder as Chapters 4-8 (decks/src/mapdeck.py).
#   python3 decks/src/week9map/build.py   ->  decks/chapter9.html
# Quotations: python3 decks/src/week9/check_quotes.py
# Maps: python3 decks/src/week9/maps/reserve.py <cache dir>  (writes decks/src/week9/images/map-*.svg)
import os, sys, importlib.util
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_H, '..'))
import mapdeck, resources as R

SIDE = [
    # (label, first-slide anchor, last-slide anchor)
    ('This time', 'Side path &middot; this time', 'Side path &middot; this time'),
    ('The photograph', 'Side path &middot; the photograph', 'Side path &middot; the photograph'),
    ('Lay it aside', 'Side path &middot; lay it aside', 'Side path &middot; lay it aside'),
    ('He tells his own people', 'Side path &middot; he tells his own people', 'Side path &middot; he tells his own people'),
    ('How people responded', 'Side path &middot; how people responded', 'It was easily perceived'),
    ('Elsewhere', 'Side path &middot; elsewhere, a Universalist asks to be immersed', 'Side path &middot; elsewhere, a Universalist asks to be immersed'),
    ('Why the orthodox shunned them', 'Side path &middot; why the orthodox shunned them', 'Side path &middot; why the orthodox shunned them'),
    ('Wright on unity', 'Side path &middot; Wright on unity', 'Wright: not uniformity'),
    ('Campbell on unity', 'Side path &middot; Campbell on unity', 'Three kinds of thing'),
]
SECTIONS = [
    ('Opening', 'When someone becomes'),
    ('A young Universalist', 'The Tale of a<br>Young Universalist'),
    ('Raines and Scott', 'Scottish-born, a schoolmaster in Pittsburgh'),
    ('Thomas Campbell', 'probably no man within the reformation who possessed'),
    ('The trial', 'merely baptized Universalists'),
    ('Alexander&rsquo;s proposal', 'substantially repeated what he had said in his introductory discourse'),
    ('N. T. Wright', 'Two centuries later'),
    ('Wright and Campbell', 'Wright is a historian.'),
    ('The rest of the story', 'forty years on and two years on'),
    ('Close', 'The quiz, again'),
]
def docs(between, clean): return R.docs(between, clean, [])

mapdeck.build({
    'part': '9', 'key': 'w9', 'chapter': 'Chapter 9', 'title': 'Chapter 9 &middot; The Tale of a Young Universalist',
    'page_title': 'Chapter 9 &middot; The Tale of a Young Universalist',
    'out': 'decks/chapter9.html', 'source': 'decks/src/week9/slides.py', 'built_by': 'decks/src/week9map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': R.SHORT, 'doc_doors': [], 'doc_order': R.doc_order,
})

spec = importlib.util.spec_from_file_location('w8build_slim', os.path.join(_H, '..', 'week8map', 'build.py'))
# reuse Chapter 8's slim() without re-running its builds: copy the function source
src = open(os.path.join(_H, '..', 'week8map', 'build.py')).read()
i = src.index('def slim('); j = src.index("slim('decks/chapter8.html')")
exec(src[i:j])
slim('decks/chapter9.html')

# The taught Chapter 9 for the public site (Micah, 2026-11-29: "This is as taught. Prepare for adding to the site."):
# the spine only, images slimmed to 960 px, and the two images not cleared for publication swapped (CH9_PUBLIC). Not committed here.
# Publish with stone-campbell's scripts/strip-deck-notes.mjs decks/chapter9-taught.html site/decks/week-9.html.
os.environ['CH9_PUBLIC'] = '1'
sys.modules.pop('slides', None)   # the shared build does `from slides import S`; reload it with the public images
mapdeck.build({
    'part': '9', 'key': 'w9t', 'chapter': 'Chapter 9', 'title': 'Chapter 9 &middot; The Tale of a Young Universalist',
    'page_title': 'Chapter 9 &middot; The Tale of a Young Universalist',
    'out': 'decks/chapter9-taught.html', 'source': 'decks/src/week9/slides.py', 'built_by': 'decks/src/week9map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': R.SHORT, 'doc_doors': [], 'doc_order': R.doc_order,
    'drop_side': True,
})
del os.environ['CH9_PUBLIC']; sys.modules.pop('slides', None)
slim('decks/chapter9-taught.html', max_side=960)
