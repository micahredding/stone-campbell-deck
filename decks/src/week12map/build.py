# Chapter 12, "The Story of Congregational Singing" (Christians have always fought about singing; Austintown, 1828;
# Isaac Errett and the people who stopped singing; we sing), as a map deck: the slides in decks/src/week12/slides.py.
# Same builder as Chapters 4-10 (decks/src/mapdeck.py).
#   python3 decks/src/week12/build_sources.py   (the document view's passages; run after slide edits)
#   python3 decks/src/week12map/build.py        ->  decks/chapter12.html
# Quotations: python3 decks/src/week12/check_quotes.py
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_H, '..'))
import mapdeck, resources as R

SIDE = [
    # (label, first-slide anchor, last-slide anchor)
    ('How Watts started', 'Side path &middot; how he started', 'Side path &middot; how he started'),
    ('The singer', 'Side path &middot; the singer', 'Side path &middot; why Scott chose him'),
    ('Pendleton', 'Side path &middot; Pendleton', 'Side path &middot; Pendleton'),
]
SECTIONS = [
    ('Opening', 'What are these?'),
    ('I. Who May Sing?', 'Who May Sing?</h1>'),
    ('II. What, and How?', 'What, and How?</h1>'),
    ('III. Whether to Sing at All', 'Whether to Sing at All</h1>'),
    ('IV. Our People Sang', 'Our People Sang</h1>'),
    ('V. The People Who Stopped Singing', 'The People Who Stopped Singing</h1>'),
    ('VI. What It Meant', 'What It Meant</h1>'),
    ('&nbsp;&nbsp;Whose Voice', 'Whose Voice</h1>'),
    ('&nbsp;&nbsp;Priesthood', 'Priesthood</h1>'),
    ('&nbsp;&nbsp;Taught to Sing', 'Taught to Sing</h1>'),
    ('Close', 'Today&rsquo;s ideas'),
    ('We sing', 'Let us sing'),
]
_src = open(os.path.join(_H, '..', 'week12', 'build_sources.py')).read()
GROUPS = eval(_src[_src.index('GROUPS = [') + len('GROUPS = '):_src.index(']\nNAMES')] + ']')
SHORT = dict(R.SHORT, w12errett='Lamar, <i>Memoirs of Errett</i>', w12ours='Hayden, Campbell, Stone', w12baptists='Keach and Marlow',
             w12psalm='Westminster, Watts, Rankin', w12church='The wider church')
def docs(between, clean):
    return [{'key': k, 'title': t, 'sub': sub, 'html': clean(open(os.path.join(_H, '..', 'week12', 'sources', k + '.html')).read())}
            for k, t, sub, _ in GROUPS]
CONF = {
    'part': '12', 'key': 'w12', 'chapter': 'Chapter 12', 'title': 'Chapter 12 &middot; The Story of Congregational Singing',
    'page_title': 'Chapter 12 &middot; The Story of Congregational Singing',
    'out': 'decks/chapter12.html', 'source': 'decks/src/week12/slides.py', 'built_by': 'decks/src/week12map/build.py',
    'side': SIDE, 'sections': SECTIONS, 'docs': docs, 'short': SHORT, 'doc_doors': [], 'doc_order': R.doc_order,
}
mapdeck.build(CONF)

# slim the embedded images, as Chapters 9 and 10 do (reuse Chapter 8's slim())
src = open(os.path.join(_H, '..', 'week8map', 'build.py')).read()
i = src.index('def slim('); j = src.index("slim('decks/chapter8.html')")
exec(src[i:j])
slim('decks/chapter12.html')

# The taught copy for the class site, when Micah says so: CH12_PUBLIC=1 python3 decks/src/week12map/build.py --taught
# (spine only, images at 960 px; not committed here). Publish with stone-campbell's scripts/strip-deck-notes.mjs.
if '--taught' in sys.argv:
    os.environ['CH12_PUBLIC'] = '1'; sys.modules.pop('slides', None)
    mapdeck.build(dict(CONF, key='w12t', out='decks/chapter12-taught.html', drop_side=True))
    del os.environ['CH12_PUBLIC']; sys.modules.pop('slides', None)
    slim('decks/chapter12-taught.html', max_side=960)
