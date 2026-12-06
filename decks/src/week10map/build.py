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
    ('Three doors', 'Side path &middot; three doors', 'Side path &middot; three doors'),
    ('The man who saw the devil', 'Side path &middot; Clear Fork', 'sorrow and disgust'),
    ('The five fingers', 'Side path &middot; the five fingers', 'Side path &middot; the five fingers'),
    ('In baptism&rsquo;s place', 'Side path &middot; in baptism&rsquo;s place', 'the anxious seat does now'),
    ('Sharon', 'Side path &middot; Sharon, Ohio, 1828', 'better men than I am'),
    ('No waiting', 'Side path &middot; no waiting', 'Side path &middot; no waiting'),
    ('Campbell, on assurance', 'Side path &middot; Campbell, on assurance', 'Side path &middot; Campbell, on assurance'),
    ('The tabernacle', 'Side path &middot; the tabernacle', 'Side path &middot; the tabernacle'),
    ('Nancy', 'Side path &middot; Nancy', 'Side path &middot; Nancy'),
    ('Lunenburg', 'Side path &middot; Lunenburg', 'innocent when it is involuntary'),
]
SECTIONS = [
    ('Opening', 'Which image depicts baptism?'),
    ('I. Infant Damnation', 'Our first story'),
    ('II. Waiting', 'Waiting</h1>'),
    ('III. The Mourners&rsquo; Bench', 'The Mourners&rsquo; Bench</h1>'),
    ('IV. The Discovery of Baptism', 'The Discovery of Baptism</h1>'),
    ('V. Liberty', '<h1>Liberty</h1>'),
    ('VI. What It Meant', 'What It Meant</h1>'),
    ('&nbsp;&nbsp;Welcome', 'Welcome</h1>'),
    ('&nbsp;&nbsp;Assurance', 'Assurance</h1>'),
    ('&nbsp;&nbsp;Priesthood', 'Priesthood</h1>'),
    ('Close', 'Today&rsquo;s ideas'),
]
# Chapter 10's own documents: the passages around each quotation, built by decks/src/week10/build_sources.py
import importlib.util as _u
_spec = _u.spec_from_file_location('bs10', os.path.join(_H, '..', 'week10', 'build_sources.py'))
_src = open(os.path.join(_H, '..', 'week10', 'build_sources.py')).read()
GROUPS = eval(_src[_src.index('GROUPS = [') + len('GROUPS = '):_src.index(']\nNAMES')] + ']')
SHORT = dict(R.SHORT, w10wil='Williams, <i>Life of Smith</i>', w10bax='Baxter, <i>Life of Scott</i>', w10hay='Hayden, <i>Western Reserve</i>',
             w10ac='Campbell and Richardson', w10oth='Other witnesses')
def docs(between, clean):
    return [{'key': k, 'title': t, 'sub': sub, 'html': clean(open(os.path.join(_H, '..', 'week10', 'sources', k + '.html')).read())}
            for k, t, sub, _ in GROUPS]

mapdeck.build({
    'part': '10', 'key': 'w10', 'chapter': 'Chapter 10', 'title': 'Chapter 10 &middot; A Church Called Liberty',
    'page_title': 'Chapter 10 &middot; A Church Called Liberty',
    'out': 'decks/chapter10.html', 'source': 'decks/src/week10/slides.py', 'built_by': 'decks/src/week10map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': SHORT, 'doc_doors': [], 'doc_order': R.doc_order,
})

# slim the embedded images, as Chapter 9 does (reuse Chapter 8's slim())
src = open(os.path.join(_H, '..', 'week8map', 'build.py')).read()
i = src.index('def slim('); j = src.index("slim('decks/chapter8.html')")
exec(src[i:j])
slim('decks/chapter10.html')

# The taught Chapter 10 for the public site (Micah, 2026-12-06: "It is as taught. Save it, ship the version without side paths to the live site."):
# the spine only, images slimmed to 960 px; CH10_PUBLIC labels the AI quiz images and drops the Nicaea-icon crop behind the Creed. Not committed here.
# Publish with stone-campbell's scripts/strip-deck-notes.mjs decks/chapter10-taught.html site/decks/week-10.html.
os.environ['CH10_PUBLIC'] = '1'
sys.modules.pop('slides', None)
mapdeck.build({
    'part': '10', 'key': 'w10t', 'chapter': 'Chapter 10', 'title': 'Chapter 10 &middot; A Church Called Liberty',
    'page_title': 'Chapter 10 &middot; A Church Called Liberty',
    'out': 'decks/chapter10-taught.html', 'source': 'decks/src/week10/slides.py', 'built_by': 'decks/src/week10map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': SHORT, 'doc_doors': [], 'doc_order': R.doc_order,
    'drop_side': True,
})
del os.environ['CH10_PUBLIC']; sys.modules.pop('slides', None)
slim('decks/chapter10-taught.html', max_side=960)
