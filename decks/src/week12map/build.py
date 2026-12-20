# Chapter 12, "All Those in Every Place" (singing as the lead-in; priesthood -> unity; the thesis; we sing), as a map deck: the slides in decks/src/week12/slides.py.
# Same builder as Chapters 4-10 (decks/src/mapdeck.py).
#   python3 decks/src/week12/build_sources.py   (the document view's passages; run after slide edits)
#   python3 decks/src/week12map/build.py        ->  decks/chapter12.html
# Quotations: python3 decks/src/week12/check_quotes.py
import os, sys
_H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(_H, '..'))
import mapdeck, resources as R

SIDE = [   # (label, first-slide anchor, last-slide anchor)
    ('We kept it', '<!--spK-a-->', '<!--spK-b-->'),   # Micah, 2026-12-20: "make 63-66 into a side path" (first off 'Who wrote this?')
    # Micah, 2026-12-18: "I don't think we'll do the lead-in. It might become a side path." (hangs off the title)
    # 'Who may have the Word?' dropped (Micah, 2026-12-20: "drop the side path off of 5")
    # Micah, 2026-12-18: "Put all the side paths up, as side paths. I'll look over them and see." Copied from earlier chapters
    # in decks/src/week12/slides.py (SIDEPATHS, same order); anchors are invisible comments on the first and last slide.
    # Chapter 12's own (Micah, 2026-12-20: "Consolidate everything around that I think. Or a side path off of that.")
    ('Burlington, 1819', '<!--spB-a-->', '<!--spB-b-->'),
    ('Lipscomb answers', '<!--spL-a-->', '<!--spL-b-->'),
    ('Toward each other again', '<!--spT-a-->', '<!--spT-b-->'),
    ('What I admire', '<!--spA-a-->', '<!--spA-b-->'),
    ('Openness', '<!--spO-a-->', '<!--spO-b-->'),
    ('To close', '<!--spC-a-->', '<!--spC-b-->'),
    ('Two ways not to become a sect', '<!--sp1-a-->', '<!--sp1-b-->'),
    ('Creeds as tests', '<!--sp2-a-->', '<!--sp2-b-->'),
    ('Who may ordain?', '<!--sp3-a-->', '<!--sp3-b-->'),
    ('Who may serve?', '<!--sp4-a-->', '<!--sp4-b-->'),
    ('The church as a microcosm', '<!--sp5-a-->', '<!--sp5-b-->'),
    ('Practicing the future today', '<!--sp6-a-->', '<!--sp6-b-->'),
    ('Kings and priests, 1830', '<!--sp7-a-->', '<!--sp7-b-->'),
    ('Your questions', '<!--sp8-a-->', '<!--sp8-b-->'),
    ('Wright on unity', '<!--sp9-a-->', '<!--sp9-b-->'),
    ('Campbell on unity', '<!--sp10-a-->', '<!--sp10-b-->'),
    ('Lunenburg', '<!--sp11-a-->', '<!--sp11-b-->'),
    ('The whole history of division', '<!--sp12-a-->', '<!--sp12-b-->'),
    # Garrison, 1891 and The reform continues are folded into What went wrong? (2026-12-20)
    ('Deism, Atheism, Skepticism', '<!--sp15-a-->', '<!--sp15-b-->'),
]
SECTIONS = [   # Micah, 2026-12-20: women and divorce first, then the stories and the Church of Christ, ending on what to carry forward
    ('Opening', 'data-a=sec-open'),
    ('Women', 'data-a=sec-women'),
    ('Divorce', 'data-a=sec-divorce'),
    ('Societies', 'data-a=sec-soc'),
    ('Instrument', 'data-a=sec-instr'),
    ('Singing', 'data-a=sec-singing'),
    ('All the stories', 'data-a=sec-shape2'),
    ('Carry forward', 'data-a=sec-carry'),
    ('Church of Christ', 'data-a=sec-thesis'),   # moved to the end (2026-12-20)
    ('Close', 'data-a=sec-close'),
]
_src = open(os.path.join(_H, '..', 'week12', 'build_sources.py')).read()
GROUPS = eval(_src[_src.index('GROUPS = [') + len('GROUPS = '):_src.index(']\nNAMES')] + ']')
SHORT = dict(R.SHORT, w12reform='The people&rsquo;s voice', w12ours='Our people', w12church='Beyond our walls')
def docs(between, clean):
    return [{'key': k, 'title': t, 'sub': sub, 'html': clean(open(os.path.join(_H, '..', 'week12', 'sources', k + '.html')).read())}
            for k, t, sub, _ in GROUPS]
CONF = {
    'part': '12', 'key': 'w12', 'chapter': 'Chapter 12', 'title': 'Chapter 12 &middot; All Those in Every Place',
    'page_title': 'Chapter 12 &middot; All Those in Every Place',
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
# As taught, 2026-12-20 (Micah: "I was only able to cover through the 'divorce' section and missionary societies and instrumental music and then
# I had to jump forward to What is the Church of Christ? So prepare a version of the slide deck as taught, and put it on the live site"):
# the spine from the opening through the instrument section, then from "What is the Church of Christ?" to the end.
def _taught_cut(S):
    i0 = next(i for i, x in enumerate(S) if 'data-a=sec-singing' in x)
    i1 = next(i for i, x in enumerate(S) if 'data-a=sec-thesis' in x) - 1
    return i0, i1
TAUGHT_SECTIONS = [x for x in SECTIONS if x[0] not in ('Singing', 'All the stories', 'Carry forward')]
if '--taught' in sys.argv:
    os.environ['CH12_PUBLIC'] = '1'; sys.modules.pop('slides', None)
    mapdeck.build(dict(CONF, key='w12t', out='decks/chapter12-taught.html', drop_side=True, cut=_taught_cut, sections=TAUGHT_SECTIONS))
    del os.environ['CH12_PUBLIC']; sys.modules.pop('slides', None)
    slim('decks/chapter12-taught.html', max_side=960)
