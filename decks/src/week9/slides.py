# -*- coding: utf-8 -*-
# Chapter 9: The Tale of a Young Universalist (Aylett Raines, Walter Scott and the Campbells, 1828), then N. T. Wright.
# The story as Micah ordered it (2026-11-24; decks/src/week9/RAINES_STORY.md): the geography;
# (the Universalism backstory is hidden, 2026-11-25); Windham and the conversion (how Scott made the Scriptures come alive); the road with Thomas Campbell;
# the trial at Warren and Thomas Campbell's intervention; Alexander Campbell's proposal; then the question,
# what way of reading makes Scripture come alive?, and the turn to Wright.
# Build:  python3 decks/src/week9map/build.py   ->  decks/chapter9.html
# Quotations: every quote slide carries data-chk=<source key>; python3 decks/src/week9/check_quotes.py.
import base64, importlib.util, os, re

_H = os.path.dirname(os.path.abspath(__file__))
def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_H, '..', rel))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
w8 = _load('w8slides', 'week8/slides.py')
w7 = _load('w7slides', 'week7/slides.py')
w3b, w4 = w8.w3b, w8.w4
C, CARD, G, BLACK, Q, N = w4.C, w4.CARD, w4.G, w4.BLACK, w8.Q, w8.N
PATDEFS, CHRISTENDOM_CSS = w8.PATDEFS, w8.CHRISTENDOM_CSS
QK, LIST, DS, K, BIGQ = w8.QK, w8.LIST, w8.DS, w8.K, w8.BIGQ

def img_path(name):
    for d in ('week9/images', 'week8/images'):
        p = os.path.join(_H, '..', d, name)
        if os.path.exists(p): return p
    return None
def b64(name):
    p = img_path(name)
    mime = 'image/png' if name.endswith('.png') else 'image/webp' if name.endswith('.webp') else 'image/jpeg'
    return 'data:%s;base64,%s' % (mime, base64.b64encode(open(p, 'rb').read()).decode())
def have(name): return img_path(name) is not None

def SVG(name, note):
    svg = open(os.path.join(_H, 'images', name)).read()
    return '<section class="slide" style="padding:0;background:#0e0b09">' + svg + '<aside class=notes>%s</aside></section>' % note

def ZOOMMAP(wide, close, note):
    # The wide map first; one click grows the close map out of the dashed box (box from maps/reserve.py).
    import json as _j
    b = _j.load(open(os.path.join(_H, 'images', wide.replace('.svg', '.box.json'))))
    sc = b['w']; ox = b['x'] / (1 - sc) * 100; oy = b['y'] / (1 - b['h']) * 100
    w_ = open(os.path.join(_H, 'images', wide)).read(); c_ = open(os.path.join(_H, 'images', close)).read()
    return ('<section class="slide" style="padding:0;background:#0e0b09">'
            '<style>.zoomin.frag{position:absolute;inset:0;transform-origin:%.3f%% %.3f%%;transform:scale(%.4f);'
            'transition:opacity .5s ease,transform 1.3s cubic-bezier(.4,0,.2,1)}.zoomin.frag.on{transform:none}</style>'
            '<div style="position:absolute;inset:0">%s</div><div class="frag zoomin">%s</div>'
            '<aside class=notes>%s</aside></section>') % (ox, oy, sc, w_, c_, note)

# The public copy (CH9_PUBLIC=1, built for the class site) swaps the two images not cleared for publication (2026-11-29).
PUBLIC = os.environ.get('CH9_PUBLIC') == '1'
WIMG = 'wright-cc-oval-sm.webp' if PUBLIC else 'wright-oval-sm.webp'
WCREDIT = 'Photo: Gareth Saunders, 2007, CC BY-SA 2.0' if PUBLIC else 'Photo: University of Oxford, Faculty of Theology and Religion'
def POSCARD(img, html, note, eyebrow, credit=None):
    # A position card with the speaker's portrait at the left (Micah, 2026-11-29); plain card if the image is missing.
    if not have(img):
        return CARD(html, note, eyebrow)
    return ('<section class="slide breath" style="flex-direction:row;gap:5vw;align-items:center;justify-content:center">'
            '<figure style="margin:0;text-align:center"><img src="%s" alt="" style="height:min(62vh,34vw);width:auto;filter:drop-shadow(0 6px 18px rgba(0,0,0,.7))">%s</figure>'
            '<div style="text-align:left;max-width:56vw"><div class=eyebrow style="text-align:left">%s</div>'
            '<h2 style="max-width:none;text-align:left">%s</h2></div>'
            '<aside class=notes>%s</aside></section>') % (b64(img), ('<figcaption style="font:clamp(10px,1.3vmin,15px) Spectral,Georgia,serif;color:#8a7f6e;margin-top:1vmin">%s</figcaption>' % credit) if credit else '', eyebrow, html, note)

def RINGS(note):
    # Campbell's Friday sermon at Warren as three rings: knowledge, faith, opinion (Micah, 2026-11-29). Labels follow Hayden's summary.
    GOLD, BONE, DIM, INK = '#c9a24a', '#ede4d3', '#8a7f6e', '#0e0b09'
    cx, cy = 800, 470
    def ann(r0, r1):
        return ('M%d,%d a%d,%d 0 1,0 %d,0 a%d,%d 0 1,0 %d,0 Z M%d,%d a%d,%d 0 1,0 %d,0 a%d,%d 0 1,0 %d,0 Z'
                % (cx - r1, cy, r1, r1, 2 * r1, r1, r1, -2 * r1, cx - r0, cy, r0, r0, 2 * r0, r0, r0, -2 * r0))
    def t(x, y, s, size, fill, extra=''):
        return ('<text x="%d" y="%d" font-size="%d" fill="%s" text-anchor="middle" %s>%s</text>' % (x, y, size, fill, extra, s))
    o = ['<svg viewBox="0 0 1600 900" style="width:min(96vw,150vh);height:auto;display:block;margin:0 auto" font-family="IM Fell English, Georgia, serif">']
    o.append('<circle cx="%d" cy="%d" r="142" fill="%s" fill-opacity=".9"/>' % (cx, cy, GOLD))
    o.append(t(cx, cy - 22, 'KNOWLEDGE', 30, INK, 'letter-spacing=".05em"'))
    o.append(t(cx, cy + 22, 'what the apostles', 28, INK, 'font-style="italic"'))
    o.append(t(cx, cy + 54, 'saw and heard', 28, INK, 'font-style="italic"'))
    o.append('<g class=frag><path d="%s" fill="%s" fill-opacity=".42" fill-rule="evenodd" stroke="%s" stroke-width="2"/>' % (ann(142, 285), GOLD, GOLD))
    o.append(t(cx, cy - 232, 'FAITH', 34, BONE, 'letter-spacing=".12em"'))
    o.append(t(cx, cy - 194, 'the facts reported to us, received on testimony', 26, BONE, 'font-style="italic"'))
    o.append(t(cx, cy + 210, 'one faith: here they unite', 30, GOLD, 'font-style="italic" stroke="%s" stroke-width="6" paint-order="stroke"' % INK) + '</g>')
    o.append('<g class=frag><path d="%s" fill="%s" fill-opacity=".16" fill-rule="evenodd" stroke="%s" stroke-width="2" stroke-dasharray="10 8"/>' % (ann(285, 420), DIM, DIM))
    o.append(t(cx, cy - 372, 'OPINION', 34, BONE, 'letter-spacing=".12em"'))
    o.append(t(cx, cy - 334, 'everything else: free, and held privately', 26, BONE, 'font-style="italic"') + '</g>')
    o.append('<g class=frag>')
    for x, name, op, anc, lx in ((cx - 350, 'Aylett Raines', 'a Restorationist', 'end', cx - 440), (cx + 350, 'Thomas Campbell', 'a Calvinist', 'start', cx + 440)):
        o.append('<circle cx="%d" cy="%d" r="16" fill="%s" stroke="%s" stroke-width="3"/>' % (x, cy + 40, BONE, INK))
        o.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="2"/>' % (x, cy + 40, lx + (10 if anc == 'end' else -10), cy + 40, BONE))
        o.append('<text x="%d" y="%d" font-size="44" fill="%s" text-anchor="%s">%s</text>' % (lx, cy + 32, BONE, anc, name))
        o.append('<text x="%d" y="%d" font-size="34" fill="%s" text-anchor="%s" font-style="italic">%s</text>' % (lx, cy + 74, GOLD, anc, op))
    o.append('</g></svg>')
    return ('<section class="slide" style="padding:2vmin 2vmin 4vmin"><div class=eyebrow>One faith, many opinions</div>%s'
            '<div class=cite style="margin-top:1vmin">Campbell&rsquo;s Friday sermon at Warren, as A. S. Hayden summarized it, <i>Early History of the Disciples in the Western Reserve</i> (1875), pp. 164&ndash;165</div>'
            '<aside class=notes>%s</aside></section>') % (''.join(o), note)

def PORTRAIT(img, name, line, note, eyebrow='', h='74vh', frame=True):
    # a portrait at the left, the name and one line at the right
    if not have(img):
        return C(name, note + ' [Portrait to come: %s]' % img, eyebrow)
    e = '<div class=eyebrow style="text-align:left">%s</div>' % eyebrow if eyebrow else ''
    return ('<section class="slide" style="flex-direction:row;gap:5vw;align-items:center;justify-content:center">'
            '<img src="%s" alt="" style="max-height:%s;max-width:38vw;height:auto;%s">'
            '<div style="text-align:left;max-width:44vw">%s<h2 style="max-width:none;text-align:left">%s</h2>'
            '<div class=sub style="text-align:left;margin-top:2vmin">%s</div></div>'
            '<aside class=notes>%s</aside></section>' % (b64(img), h, ('border:1px solid rgba(201,162,74,.55);box-shadow:0 6px 24px rgba(0,0,0,.6);filter:sepia(.2)' if frame else 'filter:drop-shadow(0 6px 18px rgba(0,0,0,.7))'), e, name, line, note))

def WITHBG(slide, img, dim=.28, pos='center'):
    return w8.WITHBG(slide, img, dim, pos) if have(img) and os.path.dirname(img_path(img)).endswith('week8/images') else (
        _withbg9(slide, img, dim, pos) if have(img) else slide)
def _withbg9(slide, img, dim, pos):
    i = slide.index('<section'); j = slide.index('>', i); tag = slide[i:j]
    tag = tag.replace('class="slide', 'class="slide withbg', 1) if 'class="slide' in tag else tag.replace('class=slide', 'class="slide withbg"', 1)
    layer = ('<img class=bgl src="%s" alt="" style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;object-position:%s;filter:sepia(.3) brightness(%s);z-index:0">'
             '<div class=bgl style="position:absolute;inset:0;z-index:0;background:radial-gradient(ellipse at center,rgba(14,11,9,.6) 0%%,rgba(14,11,9,.15) 75%%)"></div>'
             '<style>.withbg>*:not(.bgl):not(aside){position:relative;z-index:1}.withbg{text-shadow:0 2px 14px #000}</style>') % (b64(img), pos, dim)
    return slide[:i] + tag + slide[j:j + 1] + layer + slide[j + 1:]

def TALK(eyebrow, lines, note, size='clamp(30px,5.6vmin,70px)'):
    # a conversation, one line per click: (speaker, words)
    rows = ''.join('<div class="no frag" style="font-size:%s;line-height:1.3"><span style="color:var(--gold);font-style:italic">%s:</span> %s</div>' % (size, s, w) for s, w in lines)
    return ('<section class="slide"><div class=eyebrow>%s</div>'
            '<div class=litany style="text-align:left;gap:2.2vmin;max-width:84vw">%s</div><aside class=notes>%s</aside></section>' % (eyebrow, rows, note))

def SCENE(img, eyebrow, title, cite, note, h='60vh'):
    # a period print, framed, with a title above it
    if not have(img): return C(title, note, eyebrow)
    return ('<section class="slide"><div class=eyebrow>%s</div><h2 style="max-width:none;margin-bottom:2vmin">%s</h2>'
            '<img src="%s" alt="" style="max-height:%s;max-width:86vw;height:auto;border:1px solid rgba(201,162,74,.55);box-shadow:0 6px 24px rgba(0,0,0,.6);filter:sepia(.35) brightness(.92)">'
            '<div class=cite style="margin-top:1.6vmin">%s</div><aside class=notes>%s</aside></section>' % (eyebrow, title, b64(img), h, cite, note))

HAY = 'A. S. Hayden, <i>Early History of the Disciples in the Western Reserve</i> (1875)'
RAINES = 'Aylett Raines, recalling it in 1868 &middot; ' + HAY
RICH = 'Robert Richardson, <i>Memoirs of Alexander Campbell</i>, vol. 2 (1870)'
MH30 = '<i>Millennial Harbinger</i> (1830), &ldquo;Millennium.&mdash;No. II&rdquo;'
AC = 'Alexander Campbell'
NTW = 'N. T. Wright'
BAX = 'William Baxter, <i>Life of Elder Walter Scott</i> (1874)'
W18 = NTW + ', &ldquo;The Meanings of History,&rdquo; <i>Journal of Analytic Theology</i> 6 (2018)'
LAING = NTW + ', &ldquo;How Can the Bible Be Authoritative?&rdquo; (Laing Lecture, 1989), <i>Vox Evangelica</i> 21 (1991)'

IDEAS = [
    ('Read whole,<br>' + G('the Bible came alive.'), 'Scott read whole chapters &ldquo;connectedly&rdquo;; Raines had used a verse as a proof-text and made &ldquo;a chaos&rdquo; of the covenants.'),
    ('Faith rests on testimony.<br>' + G('Opinion is private property.'), '&ldquo;No testimony, no faith.&rdquo; Where Scripture gives no testimony, there is only opinion, and opinion is no test of fellowship.'),
    ('Kindness, not coercion,<br>' + G('changes minds.'), 'Raines: &ldquo;Had they attempted to brow-beat me I might have been ruined forever. But treating me kindly&hellip; redeemed me.&rdquo;'),
    ('Scripture is a story,<br>' + G('and we are in it.'), 'Wright: earlier acts keep the authority of earlier acts; the church improvises the last act, in character.'),
]
def IDEA(k):
    h, n = IDEAS[k - 1]
    return ('<section class="slide idea room"><div class=eyebrow>Idea %d of %d</div><h2 style="max-width:none">%s</h2><aside class=notes>%s</aside></section>' % (k, len(IDEAS), h, n))
def IDEASUM(note):
    return ('<section class="slide room"><div class=eyebrow>Today&rsquo;s ideas</div>'
            '<div class="litany ideasum" style="text-align:left;gap:1vmin;margin-top:2vmin">'
            + ''.join('<div class=no style="font-size:clamp(30px,6vmin,74px)"><span style="color:var(--gold);display:inline-block;width:1.6em">%d.</span>%s</div>' % (n, h.replace('<br>', ' ')) for n, (h, _) in enumerate(IDEAS, 1))
            + '</div><aside class=notes>%s</aside></section>' % note)

# The escalating questions (Micah, 2026-11-26): each card shows the ones before it, dimmed.
QUESTIONS = [
    'How did they unite <span style="color:var(--gold)">around the Bible?</span>',
    'What made Scott&rsquo;s preaching <span style="color:var(--gold)">so compelling?</span>',
    'How could the Campbells <span style="color:var(--gold)">embrace a Universalist?</span>',
    'Why is Wright <span style="color:var(--gold)">popular among us?</span>',
]
def ASK(k, note, eyebrow='The question', upto=None):
    # k = 1..6: questions 1..k-1 small and dim, question k large; k = 0: all of them, even
    rows = []
    for n, q in enumerate(QUESTIONS, 1):
        if (k and n > k) or (upto and n > upto): break
        if k and n < k: st = 'font-size:clamp(20px,3.3vmin,40px);opacity:.42'
        elif k: st = 'font-size:clamp(40px,7.6vmin,96px);margin-top:1.4vmin'
        else: st = 'font-size:clamp(30px,6.2vmin,78px)'
        rows.append('<div class=no style="%s"><span style="color:var(--gold);display:inline-block;width:1.5em">%d.</span>%s</div>' % (st, n, q))
    if k:   # the new question at the vertical centre; the earlier ones stacked above it (Micah, 2026-11-29)
        return ('<section class="slide room" style="justify-content:stretch">'
                '<div style="flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;width:100%%">'
                '<div class=eyebrow>%s</div><div class=litany style="text-align:left;gap:1.2vmin;max-width:90vw;width:max-content">%s</div></div>'
                '<div class=litany style="text-align:left;max-width:90vw;width:max-content;margin:0 auto">%s</div>'
                '<div style="flex:1"></div>'
                '<aside class=notes>%s</aside></section>' % (eyebrow, ''.join(rows[:-1]), rows[-1], note))
    return ('<section class="slide room"><div class=eyebrow>%s</div>'
            '<div class=litany style="text-align:left;gap:1.2vmin;max-width:90vw">%s</div>'
            '<aside class=notes>%s</aside></section>' % (eyebrow, ''.join(rows), note))

def PAIR(eyebrow, wq, wcite, wkey, cq, ccite, ckey, note, size='clamp(28px,5.4vmin,66px)'):
    # Wright on the left; one click brings Campbell in on the right. Each quotation carries its own data-chk.
    def col(who, q, cite, key, frag):
        return ('<div class="%s" style="flex:1;text-align:left">'
                '<div class=eyebrow style="text-align:left;margin-bottom:1.2vmin">%s</div>'
                '<p class=bigquote style="font-size:%s;line-height:1.25;max-width:none;text-align:left"><span class=q data-chk="%s">%s</span></p>'
                '<div class=cite style="text-align:left">%s</div></div>') % ('frag' if frag else '', who, size, key, q, cite)
    return ('<section class="slide"><div class=eyebrow>%s</div>'
            '<div style="display:flex;gap:4.5vw;align-items:flex-start;max-width:92vw;margin-top:2vmin">%s%s</div>'
            '<aside class=notes>%s</aside></section>') % (eyebrow, col('Wright', wq, wcite, wkey, False), col('Campbell', cq, ccite, ckey, True), note)

S = []
A = S.append
def HIDE(slide): pass

# ---------- OPENING ----------
A(w3b.S[0])   # the class title

A('<section class="slide"><div class=eyebrow>Quiz</div>'
  '<h2 style="max-width:none;font-size:clamp(40px,7.4vmin,94px)">When someone becomes<br>a Christian, we say they&hellip;</h2>'
  '<div class="litany" style="text-align:left;gap:1.6vmin;margin-top:4vmin;font-size:clamp(34px,6.6vmin,84px)">'
  '<div class=no style="position:relative"><span style="color:var(--gold);display:inline-block;width:1.6em">A.</span>Get saved</div>'
  '<div class=no style="position:relative"><span style="color:var(--gold);display:inline-block;width:1.6em">B.</span>Accept Christ</div>'
  '<div class=no style="position:relative"><span style="color:var(--gold);display:inline-block;width:1.6em">C.</span>Obey the gospel</div>'
  '</div>'
  '<aside class=notes>From <code>quizzes.md</code>. Answer: C (say it; no click). Let the room argue first. &ldquo;Obey the gospel&rdquo; is Walter Scott&rsquo;s language, and Raines&rsquo;s: &ldquo;I can see no way out, with the Word of God in my hand, but through the obedience of faith in baptism.&rdquo; Hold it: which gospel, and how did they hear it? We come back to it at the end.</aside></section>')


# Recap from Chapter 8 (Micah, 2026-11-28): the points of division, the handshake, handshake by handshake, the union spreading
def W8(anchor):
    hits = [x for x in w8.S if anchor in x]
    assert hits, anchor
    return hits[0]
def _fold_last_two(x):
    # Micah, 2026-11-28: the last two clicks only changed the caption. Fold the 1852-57 dots into the 1840-47 click; drop the 1860 caption click.
    import re as _re
    st = [m.start() for m in _re.finditer(r'<g class=["\']?frag', x)]
    assert len(st) == 5, len(st)
    g4 = x[st[3]:st[4]]
    dots = _re.sub(r'<text class=cap[^>]*>.*?</text>', '', g4[g4.index('>') + 1:g4.rindex('</g>')])
    g3 = x[st[2]:st[3]]
    g3 = _re.sub(r'(<text class=cap[^>]*>)1840&ndash;47: Arkansas, Texas, North Carolina, Oregon(</text>)', r'\g<1>1840&ndash;57: Arkansas, Texas, North Carolina, Oregon, California, Kansas\g<2>', g3)
    g3 = g3[:g3.rindex('</g>')] + dots + '</g>'
    end = x.index('</g></svg>', st[4])
    x = x[:st[2]] + g3 + x[end:]
    return x.replace('Five clicks.', 'Three clicks (the later steps folded in for Chapter 9).', 1)
def _full_build(x):
    # Micah, 2026-11-29: the 1850-2000 map loads at its last frame (2000), no clicks.
    import re as _re
    blocks = list(_re.finditer(r'<div class="lit frag"><img[^>]*><div class=capbox><div class=cap>.*?</div><div class=tsub>.*?</div></div></div>', x, _re.S))
    assert len(blocks) >= 2, len(blocks)
    last = blocks[-1].group().replace('<div class="lit frag">', '<div class="lit on">', 1)
    x = x[:blocks[0].start()] + last + x[blocks[-1].end():]
    return x.replace('<aside class=notes>', '<aside class=notes>Chapter 9: shown at full build, the 2000 map, with no clicks. ', 1)
for _a in ('Hill Street, Lexington', 'Points of contention', 'Stained-glass window, Cane Ridge Meeting House', 'Handshake by', 'The union spreading', 'One movement, spreading', 'From 1850 to 2000'):
    A(_fold_last_two(W8(_a)) if _a == 'One movement, spreading' else _full_build(W8(_a)) if _a == 'From 1850 to 2000' else W8(_a))
A(PORTRAIT('cane-ridge-window-lexington-handshake.jpg', 'How did they unite<br>' + G('around the Bible?'),
  'Lexington, New Year&rsquo;s Eve, 1831.<br><span style="font-size:.7em;opacity:.75">The handshake: stained glass, Cane Ridge Meeting House</span>',
  'Recap. Stone&rsquo;s Christians and Campbell&rsquo;s Disciples, disagreeing on nearly everything, united on the Bible, not on their readings of it. Smith: &ldquo;While there is but one faith, there may be ten thousand opinions.&rdquo; Stone took his hand. The answer, next slide. Window: photograph from therestorationmovement.com (Chapter 8 images, SOURCES.md); maker and date unknown.', eyebrow='Recap'))
A(CARD('A young<br>' + G('Universalist.'),
  'This time: a Universalist preacher comes to heckle Walter Scott, and stays. Aylett Raines, the Western Reserve, 1828.', 'Side path &middot; this time'))
A('<section class="slide"><div class=eyebrow>Our Wild Democracy &middot; Chapter 9</div>'
  '<h1>The Tale of a<br>Young Universalist</h1><div class=table-line></div>'
  '<div class=sub>Aylett Raines, Walter Scott and the Campbells &middot; 1828</div>'
  '<aside class=notes>Chapter 9. Last week: Lexington, where they united on the Bible and not on their readings of it. This morning: how did they read it? A story about a man who came to argue and could not.</aside></section>')
HIDE(CARD('Scripture, like the table:<br>' + G('shared by all.'),
  'Last week&rsquo;s last idea. They came to Scripture as to a table: not a set of agreed readings, but a shared inheritance. This morning: what kind of reading made it live?', 'Last week'))

# ---------- I. UNIVERSALISM (hidden: Micah, 2026-11-25, "we don't need the backstory on universalism") ----------
HIDE(C('A movement of its own', 'Before the story, the man&rsquo;s church. In 1828 Universalism was not a stray opinion. It was a denomination: preachers, conventions, papers, a confession of faith, and growing fast on the Western Reserve.', 'Universalism'))
HIDE(LIST('Universalism in America', 'A denomination, not a stray opinion',
  ['<b>1770</b> &nbsp;John Murray lands; Gloucester, Mass., 1779.',
   '<b>1788</b> &nbsp;Elhanan Winchester, <i>Dialogues on the Universal Restoration</i>.',
   '<b>1803</b> &nbsp;The Winchester Profession: a confession of faith.',
   '<b>1805</b> &nbsp;Hosea Ballou, <i>A Treatise on Atonement</i>.',
   '<b>1821</b> &nbsp;The Northern Ohio Universalian Association, Portage County.'],
  'Five clicks. Sources: Richard Eddy, <i>Universalism in America</i> (1884&ndash;86), vol. 1 p. 137 (Murray&rsquo;s first American sermon, Good Luck, N.J., 30 Sept. 1770), vol. 2 pp. 48&ndash;50 (the Profession), p. 393 (Ohio). By 1836, about 317 preachers and 653 societies (Hayward, <i>Religious Creeds and Statistics</i>, 1836, p. 151; approximate). The 1821 association met at Palmyra, Portage County: eleven churches and sixteen societies.',
  size='clamp(30px,5.6vmin,70px)', gap='1.8vmin'))
if have('murray.jpg') and have('ballou.jpg'):
    HIDE('<section class="slide" style="flex-direction:row;gap:4vw;align-items:flex-end;justify-content:center">'
      + ''.join('<div style="text-align:center"><img src="%s" alt="" style="height:62vh;width:auto;border:1px solid rgba(201,162,74,.55);filter:sepia(.25)"><div class=cite style="margin-top:1.5vmin">%s</div></div>' % (b64(f), t)
                for f, t in (('murray.jpg', 'John Murray (1741&ndash;1815)'), ('winchester-portrait.jpg' if have('winchester-portrait.jpg') else 'murray.jpg', 'Elhanan Winchester (1751&ndash;1797)'), ('ballou.jpg', 'Hosea Ballou (1771&ndash;1852)')))
      + '<aside class=notes>Three founders. Murray, the English preacher who landed in New Jersey; Winchester, the Baptist preacher in Philadelphia whose <i>Dialogues</i> made Raines a Restorationist; Ballou, who by 1817 taught no punishment after death at all.</aside></section>')
HIDE(QK('&ldquo;We believe that there is one God, whose nature is Love, revealed in one Lord Jesus Christ, by one Holy Spirit of Grace, <b>who will finally restore the whole family of mankind to holiness and happiness</b>.&rdquo;',
     'The Winchester Profession (1803), Article II &middot; in Eddy, <i>Universalism in America</i>, vol. 2, p. 49', 'Their confession', 'eddy2',
     'Adopted at Winchester, N.H., by the General Association of Universalists of the New England States. Its plan of union, on the next page, has a line Campbell could have written: &ldquo;where the brethren cannot see alike, they may agree to differ&rdquo; (p. 50).'))
HIDE(SCENE('winchester-dialogues-title.jpg', 'The book that converted Raines', 'Winchester&rsquo;s <i>Dialogues</i>', 'Elhanan Winchester, <i>The Universal Restoration, Exhibited in Four Dialogues</i>, 2nd ed. (Philadelphia, 1792)', 'First published in London, 1788. Dialogues between a Minister and a Friend who raises the objections. Raines read it teaching school near Fredonia, Indiana; it &ldquo;completed the work&rdquo; (Hayden p. 151).', h='64vh'))
HIDE(QK('&ldquo;Christ is <b>the great attracting loadstone</b>, that shall finally draw all things to him.&rdquo;',
     'Elhanan Winchester, <i>Dialogues on the Universal Restoration</i> (1831 ed.)', 'The book that converted Raines', 'winc31',
     'The book Raines read in Indiana: it &ldquo;completed the work&rdquo; (Hayden p. 151). Winchester wrote it as dialogues between a Minister and a Friend who objects. His Minister, on his own manner: &ldquo;I have always made it a rule never to press the belief of my sentiments upon my friends&rdquo; (pp. 53&ndash;54). Keep that in mind for Warren.', size='clamp(40px,8.6vmin,110px)', width='26ch'))
HIDE(LIST('Two kinds of Universalist', 'After death, then what?',
  ['<b>Restorationists</b> (Winchester; Raines): real punishment after death, and then all restored.',
   '<b>&ldquo;Ultra&rdquo; Universalists</b> (Ballou, from 1817): no punishment after death. Opponents called it &ldquo;death and glory.&rdquo;'],
  'Two clicks. The quarrel split the movement: in 1831 the Restorationists formed their own Massachusetts association at Mendon (Paul Dean, Adin Ballou and others), resolving that &ldquo;No-Future accountability&rdquo; was &ldquo;subversive of the best interests of society&rdquo; (Eddy II, 331). Raines kept the distinction all his life: &ldquo;I make a distinction between Restorationism and Universalism&rdquo; (Hayden p. 170).',
  size='clamp(32px,6.2vmin,78px)', gap='3.4vmin'))
HIDE(QK('&ldquo;&hellip;your whole number, seven years ago, who believed in the universal love of God, did not exceed twenty; and at this time, on the same ground, <b>your numbers are more than fifteen hundred</b>.&rdquo;',
     'Timothy Bigelow, to the Northern Ohio Universalian Association, 1821 &middot; in Whittemore, <i>Modern History of Universalism</i> (1830), p. 428', 'On the Western Reserve', 'whit',
     'New Englanders carried it west: Bigelow came from Winchester, N.H., in 1814, because his former neighbors wanted &ldquo;a Universalist Minister to break up the ground&rdquo; (Eddy II, 126). At this 1821 meeting the association ordained Ebenezer Williams of Ravenna &ldquo;minister at large.&rdquo; Remember the name. Hayden, of 1828: &ldquo;Restorationists, who were numerous&rdquo; (p. 130).'))

# ---------- II. RAINES, AND WHERE ----------
A(PORTRAIT('raines-1828-reconstruction.png', 'Aylett Raines', 'Born in Virginia, 1797 or 1798. Five years a Universalist preacher.<br><span style="font-size:.6em;opacity:.7">A reconstruction: Raines at about thirty, in 1828</span>',
  'The face is a modern reconstruction of Raines at about thirty, worked from his one known photograph, taken late in life (images/SOURCES.md); not a period likeness, so say so. Restorationist: a Universalist who held there is punishment after death, and then all are restored (Winchester&rsquo;s <i>Dialogues</i>, the book that converted him). Hayden: born near Fredericksburg, Spotsylvania County (p. 150, &ldquo;1797&rdquo;; his gravestone, as reported online, 22 Jan. 1798: to check). Christened at four in the Episcopal church, &ldquo;amidst many tears,&rdquo; tears &ldquo;of fear and apprehension&rdquo; (Hayden&rsquo;s words). Skeptical in his teens, after contradictory preaching and Paine&rsquo;s <i>Age of Reason</i>. Teaching school near Fredonia, Indiana, his employers were Universalists; he lost the arguments, and Winchester &ldquo;completed the work.&rdquo; Died at Eminence, Kentucky, 1881 (to check); fifty years a preacher of the gospel in Ohio and Kentucky.', 'Our man', h='56vh', frame=False))
A(PORTRAIT('aylett-raines-oval.png', 'Aylett Raines', 'The photograph: Raines late in life.<br><span style="font-size:.6em;opacity:.7">Photographer and date unknown; before 1881</span>',
  'Side path off the reconstruction: the one known photograph, an oval portrait captioned &ldquo;Aylett Raines, 1798&ndash;1881,&rdquo; from therestorationmovement.com (images/SOURCES.md). Only 355&times;480 pixels, so it shows small. The reconstruction on the spine was worked back from a face like this one to the man of about thirty who heckled Walter Scott. He preached for fifty years after Warren, in Ohio and Kentucky, and died at Eminence, Kentucky, in 1881.',
  'Side path &middot; the photograph', h='60vh', frame=False))
HIDE(SVG('map-road.svg', 'His road: Virginia; at fourteen, Jefferson County, Kentucky; teaching near Fredonia, Indiana, where he became a Universalist; then two years preaching &ldquo;at large,&rdquo; which brought him to the Western Reserve in 1828. Map drawn for the class from U.S. Census boundaries; the Reserve is shaded by today&rsquo;s counties.'))
A(QK('&ldquo;I got religion. <b>The sky appeared to be bluer, the leaves looked greener, and the birds sang more sweetly than ever before.</b>&rdquo;',
     RAINES + ', p. 151', 'Raines, on becoming a Universalist', 'hay',
     'He goes on: &ldquo;I underwent a great moral change. There was much of the love of God in it. Shrouded as I was in error, yet there were apertures through which the love of God passed into my heart, and made me inexpressibly happy.&rdquo; Then: &ldquo;I now commenced the study of the Scriptures in good earnest, and after two years commenced preaching.&rdquo; He preached Restorationism &ldquo;five years.&rdquo; A real conversion, in his own telling, to a faith he would later leave.'))
HIDE(QK('&ldquo;In these, one sectarianism was arrayed against another; and those that came plunging and crashing against mine <b>seemed so very frail, and made so feeble a defense, as rather to confirm me in my errors</b>.&rdquo;',
     RAINES + ', p. 151', 'His debates', 'hay',
     'Five years a Universalist preacher, two of them traveling &ldquo;at large&rdquo;: &ldquo;This, of course, provoked great opposition, and I had a number of debates.&rdquo; Argument only confirmed him. Hold that against what Scott does.'))
A(ZOOMMAP('map-reserve-wide.svg', 'map-reserve.svg', 'One click zooms from the region into the Reserve. Where it is: northeast Ohio, on Lake Erie, next to Pennsylvania; Pittsburgh, where Scott kept school, and Bethany, the Campbells&rsquo; home, both to the south-east. Raines&rsquo;s road here: born in Virginia; at fourteen, Jefferson County, Kentucky; teaching near Fredonia, Indiana, where he became a Universalist; then two years preaching at large, which brought him to the Reserve in 1828. The Western Reserve: Connecticut&rsquo;s strip of northeast Ohio, kept when it ceded its western claims (1786), sold in 1795, surveyed in 1796, and settled by New Englanders, who brought Universalism with them. Everything in this story happens within about thirty miles: Windham, Ravenna, Shalersville, Sandy Lake, Austintown, Warren. New Lisbon, where Walter Scott first preached the &ldquo;ancient gospel&rdquo; (November 1827), lies south of the Reserve; Bethany, the Campbells&rsquo; home, seventy miles south. The Mahoning Baptist Association had made Scott its evangelist in 1827; by August 1828 nearly a thousand had been added to its churches (Richardson II, p. 244).'))
HIDE(QK('&ldquo;Misrepresentations&hellip; <b>were as numerous as blackbirds in August</b>&hellip;&rdquo;',
     RAINES + ', p. 152', 'The Reserve in 1828', 'hay',
     'In full: &ldquo;Hundreds were being baptized. Much interest had been awakened in behalf of the gospel, and bitter was the opposition which had been enlisted against it. Misrepresentations &mdash; not to use a harsher term &mdash; were as numerous as blackbirds in August, and these too, very often by those who professed to be &lsquo;embassadors for Christ&rsquo;&rdquo;. The rumor about Scott&rsquo;s preaching: &ldquo;Just say you believe, and let a preacher dip you&rdquo;.', size='clamp(40px,8.6vmin,110px)', width='26ch'))

# ---------- III. WINDHAM ----------
A(PORTRAIT('walter-scott-oval.png', 'Walter Scott', 'The evangelist of the Mahoning Association, 1827&ndash;30.',
  'Scott (1796&ndash;1861): Scottish-born, a schoolmaster in Pittsburgh, the Association&rsquo;s evangelist from August 1827. His plan of the gospel in &ldquo;six points&rdquo; (later counted on five fingers): faith, repentance, baptism, remission of sins, the gift of the Holy Spirit, eternal life. He was known to call for objections at the end of a sermon.', 'Windham, 1828', frame=False))
A(QK('&ldquo;&hellip;I had been told that he was a very bold man, and at the close of his discourses he challenged objectors to make known their objections. Here, thought I, will be a good opportunity for me! and hence <b>I let a number of my brethren know that I intended to oppose him</b>.&rdquo;',
     RAINES + ', p. 152', 'He came to argue', 'hay',
     'At Samuel Robbins&rsquo;s house, in the town of Windham, at night. Richardson (II, p. 220): Raines &ldquo;did not believe in water baptism, but in the baptism of fire and the Holy Ghost,&rdquo; and &ldquo;expected to have a discussion with him.&rdquo;'))
A(QK('&ldquo;&hellip;when he called for objections I was confounded. <b>I could see the heads of my brethren moving to the right and left, in the crowd, expecting to see me rise to my feet. But they didn&rsquo;t see me rise!</b>&rdquo;',
     RAINES + ', p. 152', 'The first night', 'hay',
     'Scott read 1 Corinthians 1 and &ldquo;preached it through, not forgetting to state and defend what he styled the six points of the gospel. I was greatly surprised.&rdquo; Why he kept his seat: &ldquo;I felt certain that if I opposed Bro. Scott I would expose myself. His discourse appeared to me, at every point, invulnerable.&rdquo; Richardson: he was even asked to close the meeting in prayer, and slipped in his favorite petition, for &ldquo;a Pentecostean season&rdquo; and the baptism &ldquo;with fire&rdquo; (II, p. 220). Scott had not argued with him: he read a chapter and preached it through.'))
HIDE(QK('&ldquo;<b>I felt certain that if I opposed Bro. Scott I would expose myself.</b> His discourse appeared to me, at every point, invulnerable.&rdquo;',
     RAINES + ', pp. 152&ndash;153', 'Why he kept his seat', 'hay',
     'Scott had not argued with him. He read a chapter and preached it through.'))
HIDE(QK('&ldquo;&hellip;when called upon to close the meeting, made an excellent prayer, desiring that all might have a spirit of obedience, etc., but <b>taking care to introduce his favorite petition that they might have a Pentecostean season and be baptized with the Holy Ghost and with fire</b>.&rdquo;',
     RICH + ', p. 220', 'Asked to close in prayer', 'rich2',
     'Richardson&rsquo;s telling, not Raines&rsquo;s own words. The heckler, asked to pray, got his objection in anyway: the Universalists held to the baptism of fire and the Spirit, not of water. Next day he went back, &ldquo;hoping that he would now be more successful in detecting errors&rdquo; (p. 220).'))
ROG = 'W. C. Rogers, <i>Recollections of Men of Faith</i> (1889), pp. 30&ndash;52, from conversations with Raines'
A(TALK('Outside, in the yard', [
    ('His brethren', '&ldquo;Bro. Raines, what do you think of the discourse?&rdquo;')],
  'The question only; the answer is the next slide, the blank sheet in Rogers&rsquo;s telling. Raines&rsquo;s own answer (1868, Hayden p. 153): &ldquo;I can do nothing against the gospel as preached by Bro. Scott; unless I should live to disgrace it; which may our gracious Lord forbid!&rdquo; He adds: &ldquo;Hence I have no sympathy with those who say they can not understand the preachers of the reformation. I understood the first I ever heard a great deal better than I desired.&rdquo; (Say it aloud after the blank sheet: his point is that the reformers were not hard to understand; he understood Scott all too well.)'))
A(QK('&ldquo;I have never in all my life heard just such a speaker, or just such preaching. I am sure the preacher is not inspired, but <b>there is inspiration in what he says</b>&hellip; He interprets the Word of God after a new fashion&hellip; I must think on these things.&rdquo;',
     'Raines to his brethren, holding up a blank sheet: &ldquo;Here are my notes, all of them.&rdquo; &middot; as ' + ROG, 'His notes', 'rog',
     'The same answer to his brethren, in Rogers&rsquo;s later telling: they had sent him to take notes. Rogers puts this after the resurrection sermon (1 Corinthians 15, the second night); Raines&rsquo;s own account has his answer in the yard after the first. In full: &ldquo;I am not now prepared to deny what he says, nor am I ready to accept all. He interprets the Word of God after a new fashion. I tell you the truth. I have so far been unable to detect the slightest flaw in any of his arguments. I must think on these things.&rdquo; Rogers: &ldquo;This was a damper to his dear brethren.&rdquo; Rogers&rsquo;s report of Raines, not Raines&rsquo;s pen; checked against a web transcription of the 1889 book, not yet a page scan.'))
HIDE(QK('&ldquo;I understood the first I ever heard <b>a great deal better than I desired</b>.&rdquo;',
     RAINES + ', p. 153', 'Raines', 'hay', 'The laugh line. Then he went back the next night.', size='clamp(44px,9.6vmin,124px)', width='22ch'))
HIDE(LIST('Four nights', 'He kept coming back',
  ['<b>1 Corinthians 1:</b> the points of the gospel.',
   '<b>1 Corinthians 15:</b> the resurrection.',
   '<b>The two covenants:</b> the old and the new.',
   '<b>Hebrews 11:</b> the story of faith.'],
  'Four clicks. Each is a whole chapter or a whole sweep of Scripture, not a verse. Richardson: Scott &ldquo;was accustomed to take the Scriptures connectedly&rdquo; (II, p. 221).', size='clamp(36px,7vmin,88px)', gap='2.4vmin'))
HIDE(CARD('&ldquo;As in Adam all die, even so in Christ<br>' + G('shall all be made alive.') + '&rdquo;',
  '1 Corinthians 15:22, Raines&rsquo;s own proof-text. Raines: &ldquo;I deemed a passage of cardinal importance, and the whole chapter very good in its place; but as I did not understand it, of course I saw none of its beauties, and was superlatively ignorant of the meaning of the scrap just referred to, which was one of the proof-texts by which I attempted to prove the ultimate holiness and happiness of all men&rdquo; (Hayden p. 153). Richardson: Universalist preachers had little use for the chapter &ldquo;with the exception of a single sentence in it&rdquo; (II, p. 221).', 'His proof-text'))
A(QK('&ldquo;<b>Germs of truth, and beauties and glories sprang from the bosom of that chapter</b> under the handling of Bro Scott, of which before I had scarcely any conception.&rdquo;',
     RAINES + ', p. 153', 'The second night: the resurrection', 'hay',
     'The same chapter he had quoted for years, read whole. Richardson: under Scott, the chapter &ldquo;soon presented itself to Mr. Raines as a thing of life, and made to him a revelation of such lofty trains of thought and unspeakable glories that his heart was touched&rdquo; (II, p. 221). Four nights in all, each a whole chapter or sweep of Scripture, not a verse: 1 Corinthians 1, 1 Corinthians 15, the two covenants, Hebrews 11. Richardson: Scott &ldquo;was accustomed to take the Scriptures connectedly&rdquo; (II, p. 221).'))
HIDE(TALK('The resurrection sermon, as Rogers heard it told', [
    ('Scott', '&ldquo;Brother Rains, is not this so?&rdquo;'),
    ('Raines', '&ldquo;I presume it is so.&rdquo;')],
  'Two clicks. Rogers&rsquo;s telling, from fireside conversations with Raines late in life (<i>Recollections of Men of Faith</i>, 1889): a great meeting, 1 Corinthians 15 all day, Raines sent by his brethren to take notes and seated right before the speaker. An hour in, Scott drove home a passage against Restorationism, then pointed at him. Raines was &ldquo;afraid to say yes, lest Scott might reply, Then why not come over on our side? He was afraid to say no, lest he might be challenged for a discussion.&rdquo; Rogers&rsquo;s scene is bigger than Raines&rsquo;s own (a night meeting at Robbins&rsquo;s house, Hayden p. 152); it may be a later day of the same weeks, or memory folding them together. Say so.'))
A(QK('&ldquo;&hellip;although I had been a preacher five years, I certainly did not know the difference between the old covenant and the new. I obtained from them a sort of hotch-potch; or rather <b>I made of them a chaos, and preached the darkness that was on the face of the deep!</b>&rdquo;',
     RAINES + ', p. 153', 'The third night: the two covenants', 'hay',
     'Genesis 1:2, turned on himself. The fourth night, Hebrews 11, the story of faith: &ldquo;Here I virtually surrendered&mdash;not that I was convinced that all men would not be finally saved&rdquo; (Hayden, p. 154). The old covenant and the new as two acts of one story, told in order. Keep this line: it comes back with Wright.'))
HIDE(QK('&ldquo;<b>Here I virtually surrendered</b> &mdash; not that I was convinced that all men would not be finally saved.&rdquo;',
     RAINES + ', p. 154', 'The fourth night: Hebrews 11', 'hay',
     'Scott &ldquo;still bore himself aloft in all the grandeur of the gospel, and in the captivating intelligence of the truth as it is in Jesus.&rdquo; Note what did not happen: Scott did not argue him out of his Universalism. Next slide.'))
A(LIST('Two ways of reading', 'Raines, before and after',
  ['<b>Before:</b> a verse as proof-text. &ldquo;The scrap.&rdquo; The covenants a &ldquo;hotch-potch,&rdquo; &ldquo;a chaos.&rdquo;',
   '<b>Scott:</b> the whole chapter. The covenants in order. The story of faith.'],
  'Two clicks. Same Bible, same man. What changed was the unit of reading: not the verse, the story.', size='clamp(36px,7vmin,88px)', gap='3.4vmin'))
A(CARD('What did Walter Scott think<br>' + G('about Universalism?'), 'Let the class guess. Raines had come to argue it; Scott never took it up. Answer, next slide.', ''))
A(QK('&ldquo;Bro. Scott said nothing on this subject, only that <b>it was a philosophy, as was Calvinism, Arminianism, etc., and no part of [the gospel message]</b>.&rdquo;',
     RAINES + ', p. 154', 'What Scott said about his Universalism', 'hay',
     'Raines goes on: &ldquo;He convinced me that I ought to lay my philosophy aside, and preach the gospel as the apostles preached&hellip; This was, so far, a capital conquest, for it terminated in due time in the conviction, in my mind, that Restorationism itself&hellip; is founded in error.&rdquo; Scott set the opinion to one side and preached the story. Baxter&rsquo;s paraphrase of Scott (not Scott&rsquo;s own words): Universalism was &ldquo;a gospel to get people out of hell,&rdquo; and his own was &ldquo;designed to prevent them from going there&rdquo; (<i>Life of Elder Walter Scott</i>, 1874, p. 179). (Raines wrote &ldquo;no part of Christianity&rdquo;; bracketed on the slide.)'))
A(QK('&ldquo;<b>He convinced me that I ought to lay my philosophy aside, and preach the gospel as the apostles preached</b>, making their discourses a model to be accurately copied by me in all my ministrations.&rdquo;',
     RAINES + ', p. 154', 'Side path &middot; lay it aside', 'hay',
     'Then: &ldquo;This was, so far, a capital conquest, for it terminated in due time in the conviction, in my mind, that Restorationism itself, as much as I had formerly idolized it, is founded in error.&rdquo; Not argued out of the opinion: asked to set it aside, and the opinion faded on its own.'))
A(QK('&ldquo;<b>Come, Brother Rains, and preach with me the everlasting gospel</b> to the inhabitants of earth[!]&rdquo;',
     'Walter Scott, that evening, coming up from the water in his wet clothes &middot; as ' + ROG, 'The embrace', 'rog',
     'Rogers sets this on the evening of the 1 Corinthians 15 day; it is shown here, after the nights and Scott&rsquo;s word on his Universalism, since his telling and Raines&rsquo;s own do not line up exactly. That evening some were baptized in a stream between high banks. Raines stood alone on the path and lingered, &ldquo;as if spell-bound.&rdquo; Scott came up the path in his wet clothes, straight toward him; Raines stepped aside and turned his back, &ldquo;when Elder Scott rushed upon him, exclaiming, as he embraced him&hellip;&rdquo; Then: &ldquo;An electric shock could not have thrilled him more. He made no reply.&rdquo; Scott went to a nearby house and changed. If the meetings were Windham in February 1828, compare Robbins&rsquo;s diary for February 27: &ldquo;Ice a foot thick&hellip; the first immersion in Windham&rdquo; (Hayden p. 144). The embrace does what Scott&rsquo;s preaching did: no argument, an invitation. (The bracketed [!] is ours: the transcription ends with a period.)'))
A(QK('&ldquo;<b>I resolved that I would preach as Bro. Scott had done</b>, and as I believed the apostles did, and that <b>at the close of each discourse I would call for objections</b>.&rdquo;',
     RAINES + ', p. 154', 'The heckler invites hecklers', 'hay',
     'He had his own preaching tour to finish. &ldquo;And I told my old brethren that I threw myself on their mercy; in other words, that if they believed me to be going astray, in mercy to set me right. This attempt was often made within this tour, but it only served to convince me more satisfactorily that I was right.&rdquo; Richardson: their arguments &ldquo;were so feeble that he became only the more convinced&rdquo; (II, p. 221).'))
A(QK('&ldquo;My friends, I find myself in a strait; I am shut up in a dilemma; and <b>I can see no way out, with the Word of God in my hand, but through the obedience of faith in baptism.</b> If any of you can see any other, I implore you in the name of my Master to show it to me.&rdquo;',
     'Raines at Austintown, April (1828) &middot; as Hayden reports it, p. 131', 'Side path &middot; he tells his own people', 'hay',
     'He kept his old appointments, and told them so: &ldquo;I threw myself on their mercy; in other words, that if they believed me to be going astray, in mercy to set me right&rdquo; (p. 154). At Austintown, word had gone round that he would preach his renunciation of Universalism; the house was full. Hayden: the Universalists &ldquo;jerked up their chairs, started over the benches, and hurried to their homes.&rdquo; (Hayden gives &ldquo;April,&rdquo; no year; 1828 by the order of events.)'))
A(SCENE('bg-ravenna-1846.jpg', 'Ebenezer Williams&rsquo;s town', 'Ravenna', 'View in Ravenna &middot; Henry Howe, <i>Historical Collections of Ohio</i> (1847)', 'Howe&rsquo;s view of Ravenna in the 1840s; by the image researcher&rsquo;s reading of Howe&rsquo;s text, the church shown is the Universalist church (to confirm). Williams: born at Warwick, Mass., 1793; settled in Ravenna in 1815; ordained &ldquo;minister at large&rdquo; by the Universalian Association in 1821; preaching at Shalersville a quarter of his time &ldquo;at one hundred dollars.&rdquo; In May 1828 he preached there against baptism, from Acts 2, and rode home unhappy: &ldquo;My text&hellip; were constantly occupying my mind&rdquo; (Hayden pp. 155&ndash;156). Then Raines appeared at his door.'))
A(WITHBG(QK('&ldquo;&hellip;<b>taking hold of each other&rsquo;s hands, we walked into the water. I baptized him; he in turn baptized me.</b> I think they were all Universalists who witnessed the scene. Some cried, some scolded.&rdquo;',
     'Ebenezer Williams, Universalist preacher of Ravenna &middot; in Hayden, p. 157', 'Sandy Lake, May 1828', 'hay',
     'Williams, the minister ordained by the Universalian Association in 1821, had just preached against baptism at Shalersville and could not sleep. Then: &ldquo;a child came and informed me that Bro. Raines was at the house&hellip; Bro. Raines said he had been hearing Walter Scott; that he had got into trouble, and wanted me to help him out&rdquo; (p. 156). Sandy Lake: &ldquo;a beautiful pond in the corners of Brimfield and Rootstown.&rdquo; It cost Williams his salary: &ldquo;Thus I turned my back on the four hundred a year.&rdquo; Raines: &ldquo;within five weeks I immersed fifty persons, three of them, counting Bro. Williams, talented [Universalist] preachers&rdquo; (p. 154).'), 'bg-baptism.jpg', .26))

A(ASK(2, 'The end of the Windham story. Hold the question: question 1 was last week&rsquo;s, still open.'))
A(CARD('How people<br>' + G('responded'), 'Asked now, answered by their own words: farmers, diarists, lay preachers. What were all these people doing with the Bible?', 'Side path &middot; how people responded'))
A(QK('&ldquo;His main object was to convince the people <b>that God meant what he said</b> in his Word, which caused great excitement&hellip; <b>many sitting up all night reading the Scriptures to see if they meant what they said</b>&hellip;&rdquo;',
     'Samuel Robbins&rsquo;s diary, Braceville Ridge, February 23, 1828 &middot; ' + HAY + ', p. 143', 'Up all night', 'hay',
     'Scott preaching, the winter before Warren; the excitement ran through &ldquo;Braceville and Windham.&rdquo; Robbins goes on: Scott held up his left hand and counted the five items on his fingers, &ldquo;then contrast it with the five points of Calvinism; and thus he made the Scripture order of the gospel so plain, that little boys could carry it home.&rdquo;'))

# ---------- VII. THE HINGE ----------
A(QK('&ldquo;They got their Bibles, and went to reading and searching for the truth. <b>No word fell on the floor, or hit the wall&mdash;all was eagerly caught and tried by the book.</b>&rdquo;',
     'J. G. Mitchell, on Scott at Warren, 1828 &middot; ' + HAY + ', p. 97', 'Tried by the book', 'hay',
     'The hearers checked the preacher against their own Bibles. Mitchell goes on: &ldquo;They could do nothing against it; it was the simple gospel of Christ in its facts, and commands, and promises.&rdquo; Elsewhere on the Reserve: &ldquo;The Bibles were looked up, the dust brushed off, and the people began to read&rdquo; (Hayden, p. 121).'))
A(QK('&ldquo;I also discovered that I had never read the Scriptures, to form sentiments for myself. <b>My religion consisted in opinions, rather than faith.</b> I had been acting upon the credit system, and I was determined to abandon it at once.&rdquo;',
     'Jonas Hartzel, a farmer of Deerfield, in his own account &middot; ' + HAY + ', p. 315', 'Opinions, rather than faith', 'hay',
     'Not a hearer of a preacher but a reader: Hartzel, a Presbyterian farmer at Deerfield, could not answer his wife&rsquo;s question (&ldquo;What evidence is there for infant baptism?&rdquo;) from the Bible, and the words here follow. Early in 1827, before Scott&rsquo;s revival reached Deerfield, a dispute in the family over Campbell&rsquo;s <i>Christian Baptist</i> had set them reading (Hayden, pp. 313&ndash;317). Next: &ldquo;We now began to read the Bible as we had never read it before.&rdquo; Their study group of every sect: &ldquo;No doctrinal standard was appealed to. All human authorities were ignored. The Bible was our book; Jesus Christ and his apostles were our umpire&rdquo; (pp. 318&ndash;319).'))
A(QK('&ldquo;It was easily perceived <b>the book was to be read like other books</b>&hellip; From that time the Bible was studied as a new book, and oh, what a change it made! It is better remembered and felt than told.&rdquo;',
     'William Hayden, in his own words &middot; ' + BAX + ', pp. 198&ndash;199', 'A new book', 'bax',
     'At a preachers&rsquo; meeting in New Lisbon, on &ldquo;the true principles of interpretation&rdquo;: &ldquo;first, find who speaks, who it is spoken to, what is the subject, what is the object, and what is the context.&rdquo; Then: &ldquo;every diligent student of it could be a self-taught disciple.&rdquo; Campbell&rsquo;s method, in a lay preacher&rsquo;s mouth.'))
# ---------- IV. THOMAS CAMPBELL ----------
A(PORTRAIT('tcampbell-oval.png', 'Thomas Campbell', 'Sixty-five, a Calvinist all his life.',
  'The author of the <i>Declaration and Address</i> (1809), now on the Western Reserve helping the work. Hayden: &ldquo;probably no man within the reformation who possessed such authority of personal influence; of noble mien and manly form; grave and serene of countenance&rdquo; (p. 149).', 'On the road, summer 1828', frame=False))
A(QK('&ldquo;He interested himself in my favor, and had me travel and preach with him several months&hellip; <b>By day and by night, publicly and from house to house, he was my teacher.</b>&rdquo;',
     RAINES + ', pp. 149&ndash;150', 'Raines, on Thomas Campbell', 'hay',
     'Before: &ldquo;Not long after this period I made the acquaintance of Bro. Thomas Campbell.&rdquo; &ldquo;This I view as a merciful interposition of my Heavenly Father.&rdquo;'))
A(QK('&ldquo;Often have I seen him, when he had no reason to believe that any eye saw him&hellip; <b>prostrate on his face, pouring out his soul in prayer to God</b>.&rdquo;',
     RAINES + ', p. 150', 'What Raines saw', 'hay',
     '&ldquo;Not only by word, but by example, he deeply impressed my warm and susceptible heart. He was, emphatically, a godly man.&rdquo;'))
A(CARD('A Calvinist and a Universalist,<br>' + G('on the road together.'),
  'An old Calvinist and a young Universalist, travelling and preaching for months. They disagreed about the end of all things, and Thomas never set out to argue him out of it. Thomas, in Raines&rsquo;s memory: &ldquo;we have mutually unbosomed ourselves to each other.&rdquo;'))
HIDE(ASK(3, 'Farmers, diarists, lay preachers. What were they doing? Hold it: the Association is about to meet.'))
A(CARD('The worry<br>' + G('rises.'), 'News of Raines&rsquo;s baptism, and of fifty more, spread through the Reserve. Joy, and a fear.', ''))

# ---------- V. WARREN ----------
A(QK('&ldquo;It was feared that they were, after all, <b>merely baptized Universalists</b>.&rdquo;',
     HAY + ', p. 158', 'The worry', 'hay',
     'He goes on: &ldquo;If this was all, it was nothing.&rdquo; Then: &ldquo;Baptized Universalism is Universalism still; not the gospel.&rdquo; There were &ldquo;out-of-door discussions touching the prudence of such a loose proceeding&rdquo; (p. 163). Richardson: some &ldquo;doubted whether under such circumstances Mr. Raines could be received&rdquo; (II, p. 244).'))
A(QK('&ldquo;He had, therefore, offered to receive it by the hands of both Baptist and Methodist, but <b>neither would baptize him unless he would renounce his faith in Universal Salvation.</b>&rdquo;',
     'Nathaniel Stacy, on Cornelius G. Person, New York, 1817 &middot; in Eddy, <i>Universalism in America</i>, vol. 2, p. 7', 'Side path &middot; elsewhere, a Universalist asks to be immersed', 'eddy2',
     'Person, a Universalist preacher in Greenfield, N.Y., came to believe he should be immersed; he &ldquo;considered all who named the name of Christ as Christians.&rdquo; Refused by both, he asked Stacy, a fellow Universalist, who came the next February: &ldquo;we had a hole cut in the ice, and I baptized him&rdquo; (Eddy II, 8). The contrast with Warren: the Baptists and Methodists asked him to give up the opinion first; the Mahoning Association, itself still a Baptist association in 1828, received Raines with his opinion kept as private property.'))
A(QK('&ldquo;One grand objection that is very generally made against the doctrine of the Restoration, is, that <b>it tends to licentiousness</b>.&rdquo;',
     'The objector in Winchester&rsquo;s <i>Dialogues</i> (1831 ed.), p. 147', 'Side path &middot; why the orthodox shunned them', 'winc31',
     'The charge everyone knew: no hell, no restraint, no social order (<i>Encyclopedia</i>, &ldquo;Universalism&rdquo;). For a Baptist association to receive a Universalist preacher was unheard of.'))
A(TALK('In the street at Warren', [
    ('Dr. Wright', '&ldquo;I understand that you sometimes tell people that you still believe that all men will finally become holy and happy.&rdquo;'),
    ('Raines', '&ldquo;I do, sir.&rdquo;'),
    ('Dr. Wright', '&ldquo;What then will you do with this passage: <i>These shall go away into everlasting punishment</i>&hellip;?&rdquo;'),
    ('Raines', '&ldquo;I will not do any thing with it. If I argue with you in defense of my opinions I shall make myself a factionist&hellip; and if you get up an argument with me, be careful, you will make yourself a factionist.&rdquo;')],
  'Saturday morning of the Association, after Campbell&rsquo;s Friday sermon (shown here before it, in the run-through order). Four clicks. Raines, 1868, Hayden pp. 167&ndash;168. Matthew 25:46. Raines will not trade proof-texts: to press an opinion is to make a faction. The doctor&rsquo;s name was Wright. Remember it.', size='clamp(26px,4.8vmin,60px)'))
A(TALK('In the street at Warren', [
    ('Dr. Wright', '&ldquo;Well, sir, I&rsquo;ll see whether this association will fellowship men of your views.&rdquo;'),
    ('Raines', '&ldquo;I will show you that I will have Thomas Campbell, A. Campbell, Walter Scott, Bentley, and a number of others on my side.&rdquo;'),
    ('Dr. Wright', '&ldquo;It is impossible.&rdquo;'),
    ('Raines', '&ldquo;Well, try it.&rdquo;')],
  'Four clicks. Hayden p. 168. Raines (paraphrasing the first line): &ldquo;the Doctor, seeing that I was not in his trap, became excited.&rdquo;'))
A(C('The Trial', 'Warren, August 1828: the Mahoning Association&rsquo;s annual meeting. Not a trial in form; a case brought before the whole assembly.', 'Warren, August 1828'))
A(SCENE('bg-warren-1846.jpg', 'The Mahoning Association', 'Warren, August 1828', 'Public Square, Warren &middot; Henry Howe, <i>Historical Collections of Ohio</i> (1847)', 'The Mahoning Association met at Warren, the seat of Trumbull County, in the last week of August 1828 (exact days to check). Hayden was there &ldquo;from first to last&rdquo; (p. 161). A triumphant meeting: Methodists, Baptists, Universalists, now one body: &ldquo;a grand demonstration of the possibility of the union of Christians on original Bible ground&rdquo; (p. 162). And a worry. Engraving from Howe&rsquo;s drawings of the 1840s, the nearest view we have to the town of 1828.'))
A(QK('&ldquo;I went to that association expecting trouble&hellip; <b>But I resolved to breast the storm.</b>&rdquo;',
     RAINES + ', p. 167', 'Raines', 'hay',
     'In full: &ldquo;for, although I did not preach my [Universalist] opinions, yet I sometimes told such persons as approached me becomingly, that it was still my opinion that all men would, ultimately, in some distant period of eternity, be saved. Out of this the trouble was to grow.&rdquo;', size='clamp(40px,8.6vmin,110px)', width='26ch'))
HIDE(CARD('Saturday afternoon:<br>' + G('the case is called.'),
  'Not Dr. Wright but Jacob Osborne, &ldquo;very lugubriously&rdquo; (Raines), brought it before the Association. Hayden calls him &ldquo;the careful and judicious Osborne,&rdquo; pressed by others to have the matter settled. Some were for rejecting Raines, many in doubt, &ldquo;the greater number&rdquo; for him (p. 166).'))
A(WITHBG(QK('&ldquo;<b>The devil has brought this question into this association</b> to sow discord among brethren.&rdquo;',
     'Thomas Campbell, as Raines remembered it &middot; Hayden, p. 168', 'Thomas Campbell rises first', 'hay',
     'Raines (1868): &ldquo;Bro. Thomas Campbell first responded, as nearly as I can recollect, in words following.&rdquo; Richardson, more decorously: &ldquo;such a question was only calculated to create discord among the brethren&rdquo; (II, p. 245). Alexander Campbell&rsquo;s own account (1830) does not give the speech.', size='clamp(40px,8.6vmin,110px)', width='26ch'), 'tcampbell-oval.jpg', .22, 'center 30%'))
A(WITHBG(QK('&ldquo;Bro. Raines and I have been much together for the last several months, and we have mutually unbosomed ourselves to each other. I am a Calvinist, and he a [Universalist]; and, although I am a Calvinist, <b>I would put my right arm into the fire and have it burnt off before I would raise my hand against him.</b>&rdquo;',
     'Thomas Campbell, as Raines remembered it &middot; Hayden, p. 168', 'Thomas Campbell', 'none',
     'Checked by eye: the scan splits &ldquo;Calvin ist&rdquo; across a line. Richardson&rsquo;s version: &ldquo;He is philosophically a [Universalist] and I am a Calvinist, but notwithstanding this difference of opinion between us, I would put my right hand into the fire and have it burnt off before I would hold up my hands against him&rdquo; (II, p. 245). &ldquo;Raise my hand&rdquo;: they voted by show of hands.'), 'tcampbell-oval.jpg', .22, 'center 30%'))
A(WITHBG(QK('&ldquo;And if I were Paul, <b>I would have Bro. Raines&hellip; to be my Timothy</b>.&rdquo;',
     'Thomas Campbell, as Raines remembered it &middot; Hayden, p. 168', 'Thomas Campbell', 'hay',
     'Raines answered him two years later, in a letter (coming up): &ldquo;if I were Timothy, father Campbell should&hellip; be my Paul.&rdquo;', size='clamp(38px,8vmin,104px)', width='28ch'), 'tcampbell-oval.jpg', .22, 'center 30%'))
HIDE(QK('&ldquo;I think&hellip; that Bro. Raines has been very badly treated, and <b>I fear that when he speaks he will speak with too much severity</b>.&rdquo;',
     'Walter Scott, as Raines remembered it &middot; Hayden, p. 168', 'Walter Scott', 'hay',
     'Scott: he &ldquo;concurred with the preceding speakers, and would not have said any thing on the occasion but to give me time for reflection.&rdquo; Scott buying him a minute to cool down.'))

# ---------- VI. ALEXANDER'S PROPOSAL (his reasoning moved to the close, 2026-11-28) ----------
A(PORTRAIT('ac-middle-oval-sm.webp' if PUBLIC else 'ac-illustration-oval.png', 'Alexander Campbell', 'Forty years old. His proposal.' + ('' if PUBLIC else '<br><span style="font-size:.6em;opacity:.7">A modern illustration</span>'),
  'The picture is a modern illustration, not a period likeness: say so. Source: the uncredited header image of &ldquo;A Study of Alexander Campbell Part 1,&rdquo; <i>Christian Standard</i> online (Nov. 12, 2020); artist unknown, background marks removed and toned here. The real middle-aged engraving is in images/ac-middle-engraving.jpg. Then Alexander rose, and &ldquo;substantially repeated what he had said in his introductory discourse, on the difference between faith and opinion&rdquo; (Raines, Hayden p. 168). What was that discourse?', 'Saturday afternoon', frame=False))
A(QK('&ldquo;Him that is weak in the faith receive ye, <b>but without regard to differences of opinion</b>.&rdquo;',
     'Romans 14:1, in Campbell&rsquo;s translation &middot; Alexander Campbell&rsquo;s text at Warren, Friday', 'The day before: his opening sermon', 'hay',
     'Raines heard Alexander Campbell that day for the first time. &ldquo;Bro. Campbell dilated lucidly, showing the difference between faith and opinion&hellip; I felt very much strengthened and comforted, knowing, if my case came up in the association, I would have at least Bro. Campbell on my side&rdquo; (Hayden p. 167). Richardson: &ldquo;As Mr. Campbell was aware of this state of feeling, he took as the subject of his introductory discourse the fourteenth chapter of Romans&rdquo; (II, p. 244). The sermon&rsquo;s substance comes back in a moment.', size='clamp(40px,8.6vmin,110px)', width='26ch'))
A(QK('&ldquo;<b>The faith is public property: opinions are&hellip; private property.</b>&rdquo;',
     AC + ', ' + MH30 + ', p. 145', 'Campbell: public and private', 'mh1830',
     'Written in 1830, in the essay that tells Raines&rsquo;s story. In full: &ldquo;But men cannot give up their opinions, and, therefore, they never can unite, says one. We do not ask them to give up their opinions&mdash;We ask them only not to impose them upon others. Let them hold their opinions; but let them hold them as private property. The faith is public property: opinions are, and always have been, private property.&rdquo; Just before: &ldquo;By abandoning opinions, and founding all associations upon the belief of gospel facts&hellip; Their various interpretations, additions, subtractions, and new modifications of opinions concerning these facts&hellip; create all the confusion, build the whole Babel.&rdquo;', size='clamp(48px,10vmin,128px)', width='20ch'))
HIDE(QK('&ldquo;<b>But God&rsquo;s own Book of books is a book of facts, and not at all a book of theories.</b>&rdquo;',
     AC + ', &ldquo;Address on Education,&rdquo; Cincinnati, 1856 &middot; <i>Popular Lectures and Addresses</i> (1863), p. 243', 'Campbell: facts, not theories', 'pl',
     'Said in 1856, at sixty-eight, to an audience on education; the same principle as the Friday sermon at Warren, twenty-eight years earlier: faith rests on facts, received on testimony; opinions are theories. Just before, a jab at Robert Owen, his 1829 debate opponent, who had held that man is the creature of circumstances and has since turned to spirit-rapping. He goes on: &ldquo;Facts are for children and the great masses of humanity; philosophies, speculations and doctrines, abstruse and metaphysical, are for philosophers and dogmatists, and not for the great masses of humanity. Moses begins with facts and palpable documents, and ends with them&hellip; They give us every thing in the concrete and nothing in the abstract&hellip; God is revealed to man by what he has done and what he has said.&rdquo; Farmers sitting up all night with their Bibles: this is why they could.', size='clamp(44px,9vmin,116px)', width='22ch'))
HIDE(RINGS('Three clicks: faith, opinion, then the two men. Hayden&rsquo;s summary of the Friday sermon on Romans 14:1 (pp. 164&ndash;165): &ldquo;1st. Matters of knowledge &mdash; personal knowledge; 2d. The things of faith, the facts reported to us, which we accept on testimony; 3d. Matters of opinion.&rdquo; &ldquo;The apostles knew the gospel to be true, and none but they stood on this high ground of knowledge.&rdquo; &ldquo;As the facts of the gospel are always one and invariable&hellip; the faith of all persons is a unit.&rdquo; Opinion &ldquo;was the fruitful source of all the schism.&rdquo; Then the two men: Thomas Campbell at the trial, &ldquo;I am a Calvinist, and he a Restorationist,&rdquo; both inside the one faith. The labels in the rings are Hayden&rsquo;s terms, paraphrased.'))
A(QK('&ldquo;&hellip;Bro. Campbell requested me <b>to stand upon a bench</b>, and proclaim to the large concourse present, my own views of my obligations as a Christian and as a preacher of the gospel.&rdquo;',
     RAINES + ', p. 168', 'On the bench', 'hay',
     'Hayden&rsquo;s footnote: &ldquo;The better to be heard, the house being very full.&rdquo; What Raines said: &ldquo;That my Restorationism was a philosophy. That I would neither preach it nor contend for it, but would preach the whole gospel, and teach the whole truth of Christianity according to my best ability.&rdquo;'))
A(TALK('The question', [
    ('Alexander Campbell', '&ldquo;Whether there was any law of Christ by which I could be condemned?&rdquo;'),
    ('The Association', '&ldquo;The vote was in the negative, and in my favor <b>by an overwhelming majority</b>.&rdquo;')],
  'Two clicks. Raines, Hayden p. 169. Richardson: &ldquo;Whether there was any law of Christ by which a brother could be condemned who deported himself as Mr. Raines proposed to do?&rdquo; decided &ldquo;by a very large majority&rdquo; (II, p. 246). Raines: &ldquo;This I took to be quite a triumph; but the end was not yet.&rdquo;', size='clamp(34px,6.4vmin,80px)'))
HIDE(TALK('Sunday, the sunrise prayer meeting', [
    ('An old brother', '&ldquo;Brethren, I understand there are certain persons in the fellowship of this association who deny that sinners are saved by grace&hellip; I move that such persons be disfellowshiped.&rdquo;'),
    ('Raines', '&ldquo;I second that motion; for <i>by grace are ye saved through faith</i>&hellip; Now, if any member of this association holds any doctrine contradictory to the teaching of this passage, I move that he be immediately disfellowshiped.&rdquo;'),
    ('Raines', '&ldquo;The old Brother who had put the motion, <b>struck a direct line for the door</b>, and the congregation followed him; and there my association troubles ended.&rdquo;')],
  'Three clicks. Hayden p. 169. &ldquo;In a twinkling I was on my feet.&rdquo; Ephesians 2:8&ndash;9. Raines: &ldquo;Affairs, however, would probably have taken a very different turn, had somebody else than myself seconded the old man&rsquo;s motion.&rdquo;', size='clamp(25px,4.5vmin,56px)'))
A(QK('&ldquo;&hellip;so much dissatisfied were some who had come to the meeting with a view of uniting with the reformers <b>that they declined doing so</b>.&rdquo;',
     RICH + ', p. 246', 'Some walked away', 'rich2',
     'Richardson, on the same page: some of Campbell&rsquo;s own associates &ldquo;thought he had in some measure compromised the principle of the Reformation itself.&rdquo; And the minority stayed so disturbed that &ldquo;nothing but his prudence and careful avoidance of any effort to teach his speculative opinions prevented a schism.&rdquo;'))
A(QK('&ldquo;It gave an example, however, of <b>a freedom of thought of which the religious community had never dreamed</b>&hellip;&rdquo;',
     RICH + ', p. 247', 'Richardson&rsquo;s verdict', 'rich2',
     'The sentence goes on: &ldquo;and presented in a very striking light the liberality of the basis of Christian union advocated by Mr. Campbell.&rdquo; His reasoning just before: Raines believed God &ldquo;would reward the righteous and punish the wicked according to their works&rdquo;; that was the substance of the revelation, and anything beyond it &ldquo;mere opinions or speculations.&rdquo;'))
A(ASK(3, 'Our questions so far. Hold this one: Campbell&rsquo;s own reasons come at the end. To answer them, a detour, through a Wright.'))
A(CARD('The Bible read as Story,<br>' + G('and the Story does the work.'),
  'The thesis, before the comparison. Said aloud: Alexander Campbell was doing N. T. Wright two hundred years early. The next section lays the two side by side, five positions each; the answer comes back at the end (&ldquo;Both point us to the power of the story&rdquo;).', 'The claim'))
HIDE(ASK(0, 'Our questions so far. To answer them, a detour, through a Wright.', 'Our questions', upto=4))
HIDE(CARD('The accuser at Warren was a<br>' + G('Dr. Wright.'),
  'A small joke on the way. Two centuries later, another Wright is read all over the Churches of Christ, and here, and he reads the Bible the way Scott read it to Raines: as a story, in acts.', 'Another Wright'))

# ---------- VIII. N. T. WRIGHT, AND CAMPBELL (paired slides, Micah, 2026-11-27) ----------
A(C('N. T. Wright &amp; Alexander Campbell', 'Bishop of Durham (2003&ndash;2010); New Testament scholar at St Andrews and Oxford. Read across the Churches of Christ, and here at Otter Creek. Held over from Chapter 7: how Wright reads Scripture.', 'Two centuries later'))
A(CARD('Why is Wright<br>' + G('popular among us?'), 'Asked now; it comes back as question 4 after Wright and Campbell have both been laid out. How many know Wright? How many would say they have been shaped by him? [Micah: Otter Creek examples.]', 'The question'))

# Wright's six positions (Micah, 2026-11-28; the fifth, story authority, and the sixth, unity, added the same day), then Campbell's in the same structure
A(POSCARD(WIMG, 'Wright is a historian.<br>' + G('He reads the Bible as a story.'), 'The first of Wright&rsquo;s five. Then Campbell, in the same five. (A sixth, unity, is a side path for each.)', 'Wright &middot; 1 of 5', WCREDIT))
A(QK('&ldquo;Belief in divine sovereignty does not tell me&hellip; what it is that has happened in the real world over which I believe God is sovereign. As soon as someone says &lsquo;because God is sovereign, because Jesus is Lord, such-and-such must have happened&rsquo;&mdash;or alternatively &lsquo;cannot have happened&rsquo;&mdash;<b>I know I am listening to nonsense</b>.&rdquo;',
     W18 + ', p. 21', 'Wright: history, not deduction', 'w18',
     'Wright in his own voice: you do not reason your way from doctrine to what God has done; you go and look. Just before this: the Christian historian &ldquo;is not called upon to abandon belief in divine sovereignty or providence.&rdquo; (Inner quotation marks set as single here; double in the journal.)'))
A(QK('&ldquo;The historian has to plunge into the real world&hellip; in order to find out <b>what it is in fact that God has sovereignly done</b>&hellip;&rdquo;',
     W18 + ', p. 22', 'Wright, the historian', 'w18',
     'From &ldquo;The Meanings of History&rdquo; (2018). Then: &ldquo;We do not know this in advance. The first disciples didn&rsquo;t know it in advance.&rdquo;'))
A(QK('&ldquo;And that is why we need <b>narrative, not timeless truth</b>. I&rsquo;m not a timeless person; I&rsquo;ve got a story. The world&rsquo;s not a timeless world; it&rsquo;s got a story.&rdquo;',
     LAING + ', p. 27', 'Wright: narrative, not timeless truth', 'hcba',
     'Near the end of the Laing Lecture. He goes on: &ldquo;And I&rsquo;ve got a responsibility, armed with scripture, to tell the world God&rsquo;s story, through song and in speech, in drama and in art.&rdquo; Earlier (p. 11): &ldquo;a very long tradition of Christians who have tried to make the Bible into a set of abstract truths and rules.&rdquo;', size='clamp(40px,8.4vmin,108px)', width='24ch'))
A(POSCARD(WIMG, 'Wright pushes back on the creeds:<br>' + G('they divorce us from the text.'), 'Not that they are false. They are incomplete as narrative.', 'Wright &middot; 2 of 5', WCREDIT))
A(QK('&ldquo;<b>The great creeds, when they refer to Jesus, pass directly from his virgin birth to his suffering and death.</b> The four gospels don&rsquo;t.&rdquo;',
     NTW + ', <i>How God Became King</i> (2012), ch. 1, &ldquo;The Missing Middle&rdquo;' + ', p. 11', 'Wright: the missing middle', 'hgbk',
     'Checked by Micah against a scan of the book. On the next page: &ldquo;The one thing the creeds do not do&hellip; is to mention anything that Jesus did or said between his birth and his death&rdquo; (p. 12).'))
A('<section class="slide"><div class=eyebrow>The creed, and the gap</div>'
  '<div class=litany style="text-align:center;gap:2vmin;align-items:center">'
  '<div class=no style="font-size:clamp(36px,7vmin,88px)">&hellip;born of the Virgin Mary,</div>'
  '<div class="no frag" style="font-size:clamp(40px,8.4vmin,108px);color:var(--gold);font-style:italic;padding:2vmin 0">[ the whole of the Gospels ]</div>'
  '<div class=no style="font-size:clamp(36px,7vmin,88px)">suffered under Pontius Pilate&hellip;</div>'
  '</div><aside class=notes>One click. The Apostles&rsquo; Creed, in the words Campbell printed (<i>Millennial Harbinger</i> 1832, p. 602). Wright, later in the same book: &ldquo;The virgin birth and the crucifixion, with nothing but a comma in between&rdquo; (p. 261). The Gospels spend nearly all their pages on what lies between: Jesus announcing and enacting God&rsquo;s kingdom. Campbell signed this creed because it is &ldquo;a brief narrative of facts&rdquo;; Wright wants the narrative filled back in.</aside></section>')
A(QK('&ldquo;There is, in short, <b>an enormous gap</b>. At precisely the point where Matthew, Mark, Luke, and John think something very important needs to be said, <b>the creeds say nothing at all</b>.&rdquo;',
     NTW + ', <i>How God Became King</i> (2012), ch. 1, &ldquo;The Missing Middle&rdquo;' + ', p. 15', 'Wright: an enormous gap', 'hgbk',
     'Checked by Micah against the scan. Scott, a century and a half earlier, called a gospel of only &ldquo;the death, burial and resurrection of Christ&rdquo; &ldquo;a very cramped and limited view of the facts,&rdquo; and listed instead the Incarnation, Inauguration, Transfiguration, Crucifixion, Resurrection, Ascension and Glorification (<i>The Messiahship</i>, 1859, pp. 252&ndash;253).'))
HIDE(QK('&ldquo;This problem can be summarized quite easily: <b>we have all forgotten what the four gospels are about</b>.&rdquo;',
     NTW + ', <i>How God Became King</i> (2012), Preface' + ', p. ix', 'Wright: the forgotten Gospels', 'hgbk',
     'The opening of <i>How God Became King</i>. His argument there: the creeds, the way we use them, have trained us to read the Gospels for Jesus&rsquo;s birth and death and to skip what comes between.'))
A(QK('&ldquo;&hellip;some of Christianity&rsquo;s Great Traditions have <b>slipped their moorings and floated off into the blue sky of speculation</b>&hellip;&rdquo;',
     W18 + ', p. 20', 'Wright, on the creeds', 'w18',
     'His example is Chalcedon, through Henry Chadwick: &ldquo;Abstract terms do not do justice to the vivid figure of the four Gospels.&rdquo; And: the Bible is not &ldquo;creeds&mdash;lists of things to be believed&rdquo; (Laing Lecture, p. 9).'))
A(QK('&ldquo;&hellip;though we have indeed allowed them to lull us into a frame of mind in which it&rsquo;s all too easy to <b>screen out the central message of the gospels</b>, it is just as possible, once we realize that mistake, to say or sing them as rich affirmations of that full message.&rdquo;',
     NTW + ', <i>How God Became King</i> (2012), Preface' + ', p. xii, on the great creeds', 'Wright: keep the creeds, fill them in', 'hgbk',
     'Not against the creeds: against reading them as the whole story. Campbell is close: he could sign the Apostles&rsquo; Creed because it narrates facts, and objected when creeds became tests.'))
A(POSCARD(WIMG, 'Wright pushes back on atonement theories<br>' + G('that leave the story behind.'), 'The story first; the theories grow out of it.', 'Wright &middot; 3 of 5', WCREDIT))
A(QK('&ldquo;<b>Theories of atonement do not need to be superimposed on an abstract narrative about Jesus</b>, as has so often been attempted. They grow out of the real-life Jesus stories we already have.&rdquo;',
     NTW + ', <i>The Day the Revolution Began</i> (2016), p. 193', 'Wright, on the atonement', 'none',
     'Checked in Micah&rsquo;s ebook (2026-11-04), not yet against a text in the database: recheck before class. Also p. 223: the meaning of Jesus&rsquo;s death &ldquo;is not a theological theme to be abstracted from this narrative or superimposed upon it.&rdquo;'))
A(QK('&ldquo;&hellip;when the New Testament tells us the meaning of the cross, it gives us <b>not a system, but a story</b>; not a theory, but a meal and an act of humble service&hellip;&rdquo;',
     NTW + ', <i>The Day the Revolution Began</i> (2016), p. 415', 'Wright: not a system, but a story', 'none',
     'Checked in Micah&rsquo;s ebook (2026-11-10; Wright quote bank nw-2-30), not against a text in the database. The sentence goes on: &ldquo;not a celestial mechanism for punishing sin and taking people to heaven, but an earthly story of a human Messiah who embodies and incarnates Israel&rsquo;s God and who unveils his glory in bringing his kingdom to earth as in heaven.&rdquo; Also <i>God&rsquo;s Homecoming</i>, p. 243: Jesus &ldquo;didn&rsquo;t give them a theory; he gave them a meal.&rdquo;', size='clamp(40px,8.2vmin,104px)', width='26ch'))
A(POSCARD(WIMG, 'Wright points us to<br>' + G('the renewal of all things.'), 'God&rsquo;s future for this world.', 'Wright &middot; 4 of 5', WCREDIT))
A(QK('&ldquo;<b>The point about new creation is that it is the renewal of this world</b>, not the substitution of another one.&rdquo;',
     W18 + ', p. 19', 'Wright, on new creation', 'w18',
     'Chapter 7&rsquo;s theme: God&rsquo;s future, lived now.'))
A(POSCARD(WIMG, 'Wright finds the Bible&rsquo;s authority in its story,<br>' + G('and invites us to live in it.'), 'The fifth: story authority.', 'Wright &middot; 5 of 5', WCREDIT))
A(QK('&ldquo;Suppose there exists a Shakespeare play <b>whose fifth act had been lost</b>.&rdquo;',
     LAING + ', p. 18', 'Wright&rsquo;s parable', 'hcba',
     'He goes on: the first four acts are so rich that the play ought to be staged; rather than write a fifth act once for all, give the parts to experienced actors &ldquo;who would immerse themselves in the first four acts, and in the language and culture of Shakespeare and his time, and who would then be told to work out a fifth act for themselves.&rdquo; &ldquo;The first four acts, existing as they did, would be the undoubted &lsquo;authority&rsquo; for the task in hand.&rdquo;', size='clamp(44px,9.6vmin,124px)', width='22ch'))
A(LIST('The five acts', 'Wright&rsquo;s play',
  ['<b>1.</b> Creation', '<b>2.</b> Fall', '<b>3.</b> Israel', '<b>4.</b> Jesus',
   '<b>5.</b> The church: the New Testament its first scene, and we are on stage.'],
  'Five clicks. Laing Lecture, p. 19: &ldquo;the possibility of seeing the five acts as follows: (1) Creation; (2) Fall; (3) Israel; (4) Jesus. The New Testament would then form the first scene in the fifth act, giving hints as well (Rom 8; 1 Cor 15; parts of the Apocalypse) of how the play is supposed to end.&rdquo; Note 1 Corinthians 15: Raines&rsquo;s chapter. Campbell&rsquo;s acts: the Patriarchal, the Jewish, the Christian ages (<i>Sermon on the Law</i>, 1816; &ldquo;the star-light&hellip; the moonlight&hellip; the sun-light of the moral world,&rdquo; <i>Christian Baptist</i>, 1828).',
  size='clamp(36px,7vmin,88px)', gap='1.6vmin'))
A(QK('&ldquo;The church would then live under the &lsquo;authority&rsquo; of the extant story, being required to offer <b>something between an improvisation and an actual performance of the final act</b>.&rdquo;',
     LAING + ', p. 19', 'Wright: our part', 'hcba',
     'Wright goes on: &ldquo;And that is the task of the whole church. Need I say, not merely of the professional caste within it&rdquo; (p. 27).'))
A(QK('&ldquo;<b>The Old Testament has the authority that an earlier act of the play would have, no more, no less.</b>&rdquo;',
     LAING + ', p. 19', 'Wright: earlier acts', 'hcba',
     'Earlier acts are not to be &ldquo;picked up and hurled forward&rdquo; into the last act. Hold this for Raines&rsquo;s &ldquo;chaos&rdquo; of the covenants.'))
A(BIGQ(w7.NEXT_WEEK[1].replace('&ldquo;Story authority, as Jesus knew only too well, is the authority that really works.', '&ldquo;<b>Story authority, as Jesus knew only too well, is the authority that really works.</b>', 1), 'clamp(34px,6.5vmin,84px)', '36ch'))   # "Story authority", larger (Micah, 2026-11-28)
A(CARD('Wright calls the church to visible unity:<br>' + G('one family, in all its colors.'), 'Side path off story authority: unity. Ephesians, the church as the small working model of new creation.', 'Side path &middot; Wright on unity'))
A(QK('&ldquo;The whole picture comes together to insist that <b>it makes no sense to think or act in terms of factions or divisions. We belong to one another</b>&hellip; we must constantly be looking for ways to make our God-given unity a reality in visible practice and mutual love.&rdquo;',
     NTW + ', <i>The Vision of Ephesians</i> (2025), on Ephesians 4' + ', &sect;6 (Eph. 4:4&ndash;6)', 'Wright: we belong to one another', 'none',
     'Checked in Micah&rsquo;s ebook, not yet against a text in the database: recheck before class. He concedes a fallback in the next sentences: &ldquo;it&rsquo;s better to have at least a unity of fellowship, prayer and mutual support, even if we can&rsquo;t yet get to the visible unity for which Paul would undoubtedly have longed.&rdquo;'))
A(QK('&ldquo;Here&rsquo;s the trick: <b>unity doesn&rsquo;t mean uniformity</b>, but pluriformity doesn&rsquo;t mean chaos.&rdquo;',
     NTW + ', <i>The Vision of Ephesians</i> (2025), on Ephesians 4' + ', &sect;6 (Eph. 4:11&ndash;13)', 'Wright: not uniformity', 'none',
     'Checked in Micah&rsquo;s ebook: recheck before class. Here he is speaking of the variety of ministries in one body. Elsewhere: the church is &ldquo;precisely polychrome,&rdquo; and the powers &ldquo;always tend toward a monochrome, drab uniformity&rdquo; (<i>God&rsquo;s Homecoming</i>, p. 276).', size='clamp(44px,9vmin,116px)', width='22ch'))
A(CARD('Now Campbell,<br>' + G('in the same five.'), 'Two centuries earlier, the same structure. Read each card as an echo of Wright&rsquo;s.', 'And Campbell?'))
A(POSCARD('ac-middle-oval-sm.webp', 'Campbell reads the Bible<br>' + G('as history.'), 'Not a historian by trade, as Wright is: he reads the Bible as history, a book of facts, of what God has done. Wright does it with a modern historian&rsquo;s method; Campbell with Baconian facts and testimony.', 'Campbell &middot; 1 of 5'))
A(QK('&ldquo;The words and sentences of the Bible are to be translated, interpreted, and understood according to <b>the same code of laws and principles of interpretation by which other ancient writings are translated and understood</b>&hellip;&rdquo;',
     AC + ', <i>The Christian System</i> (1839), &ldquo;Rules of Interpretation,&rdquo; p. 16', 'Like any other book', 'cs',
     'He goes on: &ldquo;for when God spoke to man in his own language, he spoke as one person converses with another.&rdquo; Rule 1: &ldquo;consider first the historical circumstances of the book&rdquo;: the order, title, author, date, place and occasion. Rule 2: &ldquo;observe who it is that speaks, and under what dispensation he officiates.&rdquo;'))
HIDE(QK('&ldquo;In reading the historical and epistolary parts of the sacred writings, begin at the beginning and <b>follow the writer in the train of his own thoughts</b> and reasonings to the end of the subject on which he writes, <b>irrespective of chapters and verses</b>.&rdquo;',
     AC + ', <i>Millennial Harbinger</i> (1846), &ldquo;Tracts for the People,&rdquo; No. III, p. 22', 'Campbell&rsquo;s rule', 'mh1846',
     'On the same page: dividing the Bible into chapters and verses has given it &ldquo;the appearance of a book of proverbs.&rdquo; Rule 2 of his rules of interpretation: &ldquo;observe who it is that speaks, and under what dispensation he officiates. Is he a Patriarch, a Jew, or a Christian?&rdquo; (<i>Christian System</i>, p. 16).'))
# copies (Micah, 2026-11-28): also shown again under For facts
A(QK('&ldquo;The Bible is a book of facts, not of opinions, theories, abstract generalities, nor of verbal definitions&hellip; <b>History is therefore the plan pursued in both Testaments</b>&hellip;&rdquo;',
     AC + ', <i>The Christian System</i> (1839), p. 19', 'Campbell: a book of facts', 'cs',
     'In full: &ldquo;It is a book of awful facts, grand and sublime beyond description. These facts reveal God and man&hellip; The meaning of the Bible facts is the true biblical doctrine. History is therefore the plan pursued in both Testaments; for testimony has primarily to do with faith, and reasoning with the understanding.&rdquo; History and prophecy &ldquo;make up exactly four-fifths of all the volumes of inspiration.&rdquo; And: &ldquo;Fact means something done&rdquo; (p. 115). A book of deeds, a story; and its facts are received on testimony. That is the Warren sermon.'))
A(QK('&ldquo;<b>Fact means something done.</b>&hellip; That God exists, is a truth, but not a fact; <b>that he created the heavens and the earth, is a fact and a truth</b>.&rdquo;',
     AC + ', <i>The Christian System</i> (1839), p. 115', 'Campbell: a fact', 'cs',
     'Wright&rsquo;s history and Campbell&rsquo;s fact are the same thing: what God did. Campbell goes on: &ldquo;The work of redemption is a system of works, or deeds, on the part of Heaven&hellip; the most splendid series of moral facts which man or angel ever saw&rdquo; (p. 116). Raines: Scott preached Hebrews 11, faith as a story of deeds, and &ldquo;here I virtually surrendered.&rdquo;'))
A(POSCARD('ac-middle-oval-sm.webp', 'Campbell pushes back on the creeds:<br>' + G('they divorce us from the text.'), 'Not that they are false: &ldquo;may be metaphysically true.&rdquo;', 'Campbell &middot; 2 of 5'))
A(QK('&ldquo;Some of those dogmas <b>may be metaphysically true, but they are distilled truths.</b> They have come from the Calvinistic or Arminian distillery.&rdquo;',
     AC + ', <i>Christian Baptist</i> 2 (March 7, 1825), p. 151', 'Campbell, on the creeds', 'cb2',
     'Neither says the creeds are false: Campbell, &ldquo;may be metaphysically true&rdquo;; Wright&rsquo;s example is Chalcedon, whose abstract terms &ldquo;do not do justice to the vivid figure of the four Gospels&rdquo; (Chadwick, quoted p. 20). Wright also: the Bible is not &ldquo;creeds&mdash;lists of things to be believed&rdquo; (Laing Lecture, p. 9). Raines: Scott said his Universalism &ldquo;was a philosophy, as was Calvinism, Arminianism, etc., and no part of Christianity.&rdquo;'))
A(QK('&ldquo;I can say&hellip; that I believe every word of [the Apostles&rsquo; Creed]. Because <b>it is not, like all modern creeds, a synopsis of opinions, but a brief narrative of facts</b>, and of all the great gospel facts.&rdquo;',
     AC + ', on the Apostles&rsquo; Creed &middot; ' + '<i>Millennial Harbinger</i> (1832), &ldquo;Reply to Barnabas,&rdquo; pp. 602&ndash;603', 'Campbell: the creed he could sign', 'mh1832',
     'He prints the Apostles&rsquo; Creed in full first (from the Hartford prayer book of 1826). The creed he could sign is the one that tells the story. His objection to the others: not that they are false, but that they are opinions in the place of the narrative. Wright: the creeds read rightly are &ldquo;portable stories.&rdquo;'))
A(POSCARD('ac-middle-oval-sm.webp', 'Campbell pushes back on atonement theories<br>' + G('that leave the story behind.'), 'The history first; then what the cross is not: a payment.', 'Campbell &middot; 3 of 5'))
A(QK('&ldquo;<b>The belief of the gospel is the belief of joyful facts</b>;&mdash;the death of Christ for our sins,&mdash;his resurrection for our justification,&mdash;his conquest of Satan for our eternal liberation from his malice and power.&rdquo;',
     AC + ', letter from Bethany College, April 5, 1849, <i>Millennial Harbinger</i> 1849, p. 230', 'Campbell: the cross as a fact', 'mh1849',
     'Answering a reader who asked the difference between a fact and a truth: &ldquo;Fact, is something done&hellip; fact, is an event.&rdquo; The death of Christ goes among the things done, not among the doctrines. And on the theories, 1834, answering a reader&rsquo;s query (unsigned, the editor): &ldquo;While many excellent christians may not understand all that is written on the person and glory of Jesus Christ&mdash;of the relations of Father, Son, and Holy Spirit&mdash;of the sacrifice of Christ, and his sufferings for us&mdash;and of the resurrection of the dead&mdash;it would be exceedingly improper and unbecoming for them to speculate and theorize on these subjects&rdquo; (<i>Millennial Harbinger</i> 1834, p. 547). Wright: theories of atonement &ldquo;grow out of the real-life Jesus stories we already have.&rdquo;'))
HIDE(QK('&ldquo;<b>The history of sacrifice is the history of atonement</b>, reconciliation, redemption, and remission of sins.&rdquo;',
     AC + ', <i>The Christian System</i> (1839), &ldquo;Sacrifice for Sin,&rdquo; p. 37', 'Campbell: the atonement as a history', 'cs',
     'The opening sentence of his chapter on the atonement: he starts not with a theory but with a history, the sacrifices from Abel to the cross. Wright: theories of atonement &ldquo;grow out of the real-life Jesus stories we already have.&rdquo;'))
A(QK('&ldquo;&lsquo;The redemption, then, which is in Christ Jesus,&rsquo; is <b>a moral, and not a commercial consideration</b>.&rdquo;',
     AC + ', <i>The Christian System</i> (1839), p. 40', 'Campbell: not a transaction', 'cs',
     'He goes on: &ldquo;If sin were only a debt, and not a crime, it might be forgiven without atonement. Nay, if sin were a debt, and sacrifice a payment of that debt, then could there be no forgiveness at all with God!&rdquo; And on the controversies over the &ldquo;extent&rdquo; of the atonement: confusing its aspects &ldquo;has, in our opinion, been the fruitful source of interminable controversies&rdquo; (p. 41). What he means by commercial: sin as a debt and the cross as its payment. If a third person pays a debt, the creditor must release the debtor as a matter of justice, and nothing is left to forgive. Campbell: sin is a crime against God&rsquo;s moral government, not a debt; Christ&rsquo;s sacrifice is an expiation that makes it just for God to forgive, and pardon stays grace: &ldquo;There is room, then, for both justice and mercy&rdquo; (p. 41).'))
HIDE(QK('&ldquo;It was rather a youthful performance&hellip; <b>Its views of the atonement are rather commercial than evangelical.</b>&rdquo;',
     AC + ', <i>Millennial Harbinger</i> (1846), on his <i>Sermon on the Law</i> (1816), p. 493', 'Campbell, on his own sermon', 'mh1846',
     'Wright&rsquo;s line: checked in Micah&rsquo;s ebook (2026-11-04), not yet against a text in the database; recheck before class. Campbell reprinted the 1816 sermon thirty years on, unchanged, and flagged its atonement as a transaction (commercial) rather than the gospel (evangelical). That sermon got him tried for heresy by the Redstone Baptists: the young Campbell had his own Warren.'))
A(POSCARD('ac-middle-oval-sm.webp', 'Campbell points us to<br>' + G('the renewal of all things.'), 'The <i>Millennial Harbinger</i>, and facts that change us.', 'Campbell &middot; 4 of 5'))
A(QK('&ldquo;The Bible begins with the generations of the heavens and the earth; but the christian revelation ends with <b>the regenerations</b>&hellip; <b>of the heavens and the earth</b>&hellip; and, therefore, <b>the present earth is not to be annihilated</b>.&rdquo;',
     AC + ', <i>The Christian System</i> (1839), p. 311', 'Campbell: the new creation', 'cs',
     'In full: &ldquo;&hellip;the regenerations, or new creation of the heavens and the earth&hellip; God recreates, regenerates, but annihilates nothing; and, therefore, the present earth is not to be annihilated.&rdquo; Set it beside Wright: &ldquo;The point about new creation is that it is the renewal of this world, not the substitution of another one.&rdquo; Campbell, two centuries earlier, nearly word for word. The same passage appears in the <i>Millennial Harbinger</i> (1833). The story ends where it began, with this earth, made new.', size='clamp(34px,6.6vmin,84px)', width='34ch'))
HIDE(QK('&ldquo;It shall have for its object the developement, and introduction of that political and religious order of society called <b>THE MILLENNIUM</b>&hellip;&rdquo;',
     AC + ', <i>Millennial Harbinger</i> 1 (1830), prospectus', 'Campbell, on the millennium', 'mh1830',
     'The Harbinger began in January 1830, the year of Raines&rsquo;s letter. The prospectus goes on: &ldquo;which will be the consummation of that ultimate amelioration of society proposed in the Christian Scriptures.&rdquo; Chapter 7&rsquo;s theme: God&rsquo;s future, lived now.'))
A(POSCARD('ac-middle-oval-sm.webp', 'Campbell finds the Bible&rsquo;s authority in its story,<br>' + G('and invites us to live in it.'), 'The fifth: each act has its own authority, and the facts themselves change us.', 'Campbell &middot; 5 of 5'))
A(QK('&ldquo;On such a stage, covered with so many actors, one might expect a splendid drama. And such indeed is <b>the momentous drama of human life</b>.&rdquo;',
     AC + ', &ldquo;To the Graduates of Bethany College,&rdquo; July 4, 1846, <i>Popular Lectures and Addresses</i>, pp. 503&ndash;504', 'Campbell: the drama', 'pl',
     'He goes on: &ldquo;Its acts are numerous and eventful. Its scenes are infinitely diversified and interesting&hellip; Its master-spirits are a fallen seraph and a risen Lord.&rdquo; Campbell&rsquo;s play, a century and a half before Wright&rsquo;s.'))
A(LIST('Campbell&rsquo;s acts', 'Campbell&rsquo;s drama',
  ['<b>1.</b> Creation to the Deluge', '<b>2.</b> The Deluge to Babel', '<b>3.</b> The patriarchs',
   '<b>4.</b> Moses to the Messiah', '<b>5.</b> Christ made Lord: the Christian age, and we play our parts.'],
  'Five clicks, set beside Wright&rsquo;s five. Campbell&rsquo;s own words, from his serial on the ages in the <i>Christian Baptist</i> 6 (1828), running the very months of the Raines story: &ldquo;The first act of the great drama closes with the Deluge&rdquo;; &ldquo;The second grand act&hellip; closes with the confusion of language and the dispersion&rdquo; (pp. 118&ndash;119); after Babel the call of Abraham &ldquo;begins a new chapter.&rdquo; The three ages: &ldquo;The Patriarchal continued from Adam to Moses; the Jewish, from Moses to the Messias; and the Christian, from the Messias till now&rdquo;; &ldquo;the patriarchal age was the star-light of the moral world; the Jewish age was the moonlight; the ministry of the harbinger the twilight; and the Christian age the sun-light&rdquo; (p. 96). The climax: &ldquo;To make Christ Lord for us, as well as of us, was the last act of the sublime drama&rdquo; (<i>Christian System</i>, p. 54). The numbering 3&ndash;5 is ours: Campbell names two acts, three ages and a last act.',
  size='clamp(36px,7vmin,88px)', gap='1.6vmin'))
HIDE(QK('&ldquo;<b>The first act of the great drama closes with the Deluge.</b>&hellip; <b>The second grand act</b> of the great drama of human existence closes with the confusion of language and the dispersion of the founders of all the Asiatic, African, and European nations.&rdquo;',
     'Alexander Campbell&rsquo;s <i>Christian Baptist</i> 6 (Dec. 1, 1828), &ldquo;The Patriarchal Age.&mdash;No. V,&rdquo; pp. 118&ndash;119 (unsigned)', 'Campbell: the first acts', 'cb6',
     'From his sixteen-part serial on the ages (1828&ndash;30), running in his paper the very months of the Raines story. Between the two: &ldquo;So begins the second act of the great drama of human existence.&rdquo; After Babel, the call of Abraham &ldquo;begins a new chapter.&rdquo;'))
HIDE(QK('&ldquo;&hellip;they are scripturally distinguished into three&hellip; <b>The Patriarchal continued from Adam to Moses; the Jewish, from Moses to the Messias; and the Christian, from the Messias till now</b>&hellip;&rdquo;',
     AC + ', <i>Christian Baptist</i> 6 (Nov. 3, 1828), p. 96', 'Campbell: three ages', 'cb6',
     'The three &ldquo;ages&rdquo; or &ldquo;economies&rdquo;: the family&rsquo;s, the nation&rsquo;s, the church&rsquo;s. &ldquo;Religion is one and the same thing in all ages of the world&hellip; But the developement of the divine character, and of all our relations to God and each other, has been progressive, and not consummated at once&rdquo; (same page).'))
HIDE(QK('&ldquo;Thus <b>the patriarchal age was the star-light</b> of the moral world; <b>the Jewish age was the moonlight</b>; the ministry of the harbinger <b>the twilight</b>; and <b>the Christian age the sun-light</b> of the moral world.&rdquo;',
     AC + ', <i>Christian Baptist</i> 6 (Nov. 3, 1828), p. 96', 'Campbell: growing light', 'cb6',
     'John the Baptist (&ldquo;the harbinger&rdquo;) is the twilight between the acts. Earlier light is real light, but not the full day: Wright&rsquo;s &ldquo;no more, no less.&rdquo; Raines on the third night had made &ldquo;a chaos&rdquo; of the two covenants.'))
HIDE(QK('&ldquo;To make Christ Lord for us, as well as of us, was <b>the last act of the sublime drama</b> of man&rsquo;s redemption from sin.&rdquo;',
     AC + ', <i>The Christian System</i> (1839), &ldquo;The Lordship of the Messiah,&rdquo; p. 54', 'Campbell: the last act', 'cs',
     'For Campbell the climax of the drama is the ascension: Christ made Lord. The church lives after it, in the Christian age.'))
HIDE(QK('&ldquo;In examining the contents of any book, as respects precepts, promises, exhortations, &amp;c, <b>observe who it is that speaks, and under what dispensation he officiates. Is he a Patriarch, a Jew, or a Christian?</b>&rdquo;',
     AC + ', <i>The Christian System</i> (1839), &ldquo;Rules of Interpretation,&rdquo; Rule 2, p. 16', 'Campbell: whose act?', 'cs',
     'Wright: the Old Testament has &ldquo;the authority that an earlier act of the play would have, no more, no less.&rdquo; Campbell&rsquo;s Rule 2 asks the same question of every command: in which act was it given, and to whom? Rule 2 goes on: &ldquo;Consider also the persons addressed.&rdquo; Raines had made &ldquo;a chaos&rdquo; of the two covenants; Scott put the acts in order.'))
A(QK('&ldquo;<b>On the proper performance of our respective parts eternal issues hang.</b>&rdquo;',
     AC + ', &ldquo;To the Graduates of Bethany College,&rdquo; July 4, 1846, <i>Popular Lectures and Addresses</i>, pp. 503&ndash;504', 'Campbell: our parts', 'pl',
     'Wright: the church offers &ldquo;something between an improvisation and an actual performance of the final act.&rdquo; Campbell, 1846, to the graduates: &ldquo;Not empires nor worlds only, but the universe itself, is the prize for which we play.&rdquo; The players are &ldquo;grouped in generations, making their respective debuts and exits.&rdquo;', size='clamp(44px,9vmin,116px)', width='22ch'))
A(QK('&ldquo;<b>God&rsquo;s own Book of books is a book of facts, and not at all a book of theories.</b>&rdquo;',
     AC + ', &ldquo;Address on Education,&rdquo; Cincinnati, 1856 &middot; <i>Popular Lectures and Addresses</i> (1863), p. 243', 'Campbell: facts, not theories', 'pl',
     'Campbell&rsquo;s case for story. Said in 1856, at sixty-eight, to an audience on education; the same principle as the Friday sermon at Warren, twenty-eight years earlier: faith rests on facts, received on testimony; opinions are theories. Just before, a jab at Robert Owen, his 1829 debate opponent, who had held that man is the creature of circumstances and has since turned to spirit-rapping. He goes on: &ldquo;Facts are for children and the great masses of humanity; philosophies, speculations and doctrines, abstruse and metaphysical, are for philosophers and dogmatists, and not for the great masses of humanity. Moses begins with facts and palpable documents, and ends with them&hellip; They give us every thing in the concrete and nothing in the abstract&hellip; God is revealed to man by what he has done and what he has said.&rdquo; Farmers sitting up all night with their Bibles: this is why they could.', size='clamp(44px,9vmin,116px)', width='22ch'))
A(QK('&ldquo;<b>The fact, or the thing said to be done, produces the change</b> in the frame of mind.&rdquo;',
     AC + ', <i>The Christian System</i> (1839), p. 122', 'Campbell: the story does the work', 'cs',
     'Wright goes on: &ldquo;And that is the task of the whole church. Need I say, not merely of the professional caste within it&rdquo; (p. 27). Campbell&rsquo;s chain: &ldquo;fact, testimony, faith, and feeling&rdquo; (p. 122), then action; the facts are &ldquo;a moral seal or archetype&rdquo; that draws God&rsquo;s image on the soul (p. 116). Raines, 1830: &ldquo;The facts of the New Testament will conquer the world. They have conquered me.&rdquo;'))
A(CARD('Campbell calls Christians to unite:<br>' + G('on the facts, not on opinions.'), 'Side path off the story does the work: unity, on the facts, not on opinions. The question this chapter opened with.', 'Side path &middot; Campbell on unity'))
A(QK('&ldquo;So long as union of opinion was regarded as a proper basis of religious union, so long have mankind been distracted by the multiplicity and variety of opinions&hellip; for <b>a love regulated by similarity of opinion, is only a love to one&rsquo;s own opinion</b>.&rdquo;',
     AC + ', <i>The Christian System</i> (1839), &ldquo;Foundation of Christian Union,&rdquo; p. 127', 'Campbell: a love of one&rsquo;s own opinion', 'cs',
     'And on p. 133: the aim is &ldquo;to learn to love one another as much when we differ in opinion as when we agree.&rdquo; Wright: &ldquo;unity doesn&rsquo;t mean uniformity.&rdquo;'))
A(QK('&ldquo;Such is the measure of light and liberty which I now enjoy under Jesus Christ, that <b>I could unite in all christian communion and co-operation with all the baptized believers in all the sects in America</b>, so far as their opinions are considered&hellip;&rdquo;',
     AC + ', <i>Millennial Harbinger</i> 3 (1832), opening address', 'Campbell: union with all', 'mh1832',
     'The sentence goes on: &ldquo;provided only, that they hold the head, Jesus; believing all the facts attested concerning him, and are obedient to his commands.&rdquo; The same month as Lexington: the Stone-Campbell union, January 1832. Wright: &ldquo;We belong to one another.&rdquo;'))
A(QK('&ldquo;Reason and experience unite their testimony in assuring us that, <b>in the same proportion as individuals labor to be of one opinion, they disagree</b>.&rdquo;',
     AC + ', ' + MH30 + ', p. 149', 'Campbell&rsquo;s lesson', 'mh1830',
     'He goes on: &ldquo;The greater the emphasis laid upon opinions, the more rapidly they generate. The nearest approaches to a unity of opinion which I have ever witnessed, have appeared in those societies in which no effort was made to be of one opinion; in which they allowed the greatest liberty of opinion, and in which they talked more and boasted more of the glory and majesty of the great facts, the wonderful works of God&rsquo;s loving kindness.&rdquo; Honest notes: the terms were that Raines not teach his opinion; a minority nearly split the Association, and some would-be members walked away (Richardson II, p. 246).'))
HIDE(QK('&ldquo;&hellip;<b>It could never be considered a matter of belief, since there was no testimony to render it such.</b>&rdquo;',
     RICH + ', p. 245 (summarizing Campbell at Warren)', 'Applied to Raines', 'rich2',
     'Richardson: Raines&rsquo; view &ldquo;could be regarded as nothing but an opinion, since there was not a passage anywhere in the writings of prophets or apostles affirming it.&rdquo; Campbell then proposed that Raines &ldquo;should express his willingness to preach the gospel as the apostles preached it, and to retain his opinions as private property in harmony with the principles of the Reformation.&rdquo;'))
A(QK('&ldquo;If a person say such is his private opinion, let him have it as his private opinion; but lay no stress upon it; and <b>if it be a wrong private opinion, it will die a natural death much sooner than if you attempt to kill it</b>.&rdquo;',
     AC + ', ' + MH30 + ', p. 147', 'Alexander Campbell, in his own words', 'mh1830',
     'Written in 1830, telling this very story. Before it: &ldquo;And will you receive a Universalist too? No; not as a Universalist. If a man, professing Universalist opinions, should apply for admission, we will receive him, if he will consent to use and apply all the Bible phrases in their plain reference to the future state of men and angels.&rdquo; And of the essay&rsquo;s whole argument: &ldquo;We do not ask them to give up their opinions&mdash;we ask them only not to impose them upon others&rdquo; (p. 145).'))
HIDE(QK('&ldquo;Faith stands on testimony. <b>No testimony, no faith.</b>&rdquo;',
     'Campbell&rsquo;s Friday sermon, in Hayden&rsquo;s summary, p. 164', 'The rule', 'hay',
     'Hayden goes on: &ldquo;Testimony is delivered by witnesses. Christ&rsquo;s apostles are his witnesses&hellip; Our faith in Christ is founded on the testimony of his witnesses&hellip; &lsquo;Faith comes by hearing, and hearing by the word of God&rsquo;; Rom. x: 17.&rdquo; Hayden&rsquo;s words, summarizing; not Campbell verbatim.', size='clamp(50px,11vmin,140px)', width='18ch'))
A(LIST('The Friday sermon, as Hayden heard it', 'Three kinds of thing',
  ['<b>Knowledge:</b> what one has seen and heard for oneself. The apostles knew Jesus.',
   '<b>Faith:</b> the facts reported to us, received on their testimony.',
   '<b>Opinion:</b> everything else. &ldquo;The fruitful source of all the schism.&rdquo;'],
  'Three clicks. Hayden&rsquo;s summary of Campbell&rsquo;s sermon on Romans 14:1, pp. 164&ndash;165: &ldquo;1st. Matters of knowledge &mdash; personal knowledge; 2d. The things of faith, the facts reported to us, which we accept on testimony; 3d. Matters of opinion.&rdquo; &ldquo;The apostles knew the gospel to be true, and none but they stood on this high ground of knowledge.&rdquo; &ldquo;As the facts of the gospel are always one and invariable&hellip; the faith of all persons is a unit. The important conclusion was thus reached, that Christians are not divided on the faith.&rdquo; Opinion &ldquo;was the fruitful source of all the schism which checkers, disgraces, and weakens the Christian profession.&rdquo;',
  size='clamp(32px,6.2vmin,78px)', gap='3vmin'))

A(ASK(4, 'The sub-question, asked after the pairs, and the storytelling trick: answer this one, and it frames the answer to the others. Answer, next slide.'))
A(PAIR('Both point us to the story',
  '&ldquo;<b>Story authority, as Jesus knew only too well, is the authority that really works.</b>&hellip; Tell them a story&hellip; and you invite them to come into a different world&hellip;&rdquo;',
  LAING + ', p. 22', 'hcba',
  '&ldquo;<b>The fact, or the thing said to be done, produces the change</b> in the frame of mind.&rdquo;',
  AC + ', <i>The Christian System</i> (1839), p. 122', 'cs',
  'One click brings Campbell in. Wright&rsquo;s middle sentence: &ldquo;Throw a rule book at people&rsquo;s head, or offer them a list of doctrines, and they can duck or avoid it, or simply disagree and go away.&rdquo; Campbell&rsquo;s chain: &ldquo;fact, testimony, faith, and feeling&rdquo; (p. 122). Raines, the heckler who could not answer a story read whole, is the proof. The answer to the question, next.',
  size='clamp(30px,5.6vmin,70px)'))
A(CARD('Both point us to<br>' + G('the power of the story.'),
  'The answer to question 4. Both point us away from opinions, theories, abstractions; back to the story itself; and to the power of the story to change us. Next: what Wright gives back.', 'Why Wright is popular among us'))
A(CARD('N. T. Wright gives us back<br>' + G('something that was our tradition all along.'),
  'Campbell&rsquo;s heirs kept his rules and lost his story; Wright gives it back.', ''))

# Folded into Campbell's sixth position (2026-11-28): section cards and duplicates, kept for reference
HIDE(CARD('Against<br>' + G('opinions.'), 'First, what Campbell would not do: whatever the testimony does not reach is opinion, and opinion is no test of fellowship. This is how Raines was received.', 'Campbell'))
HIDE(CARD('For<br>' + G('facts.'), 'Then the other half, Campbell&rsquo;s positive case: the Bible is a book of facts, and faith rests on testimony to them. This is what he preached at Warren on the Friday.', 'Campbell'))
HIDE(QK('&ldquo;The Bible is a book of facts, not of opinions, theories, abstract generalities, nor of verbal definitions&hellip; <b>History is therefore the plan pursued in both Testaments</b>&hellip;&rdquo;',
     AC + ', <i>The Christian System</i> (1839), p. 19', 'Campbell: a book of facts', 'cs',
     'In full: &ldquo;It is a book of awful facts, grand and sublime beyond description. These facts reveal God and man&hellip; The meaning of the Bible facts is the true biblical doctrine. History is therefore the plan pursued in both Testaments; for testimony has primarily to do with faith, and reasoning with the understanding.&rdquo; History and prophecy &ldquo;make up exactly four-fifths of all the volumes of inspiration.&rdquo; And: &ldquo;Fact means something done&rdquo; (p. 115). A book of deeds, a story; and its facts are received on testimony. That is the Warren sermon.'))
HIDE(QK('&ldquo;<b>Fact means something done.</b>&hellip; That God exists, is a truth, but not a fact; <b>that he created the heavens and the earth, is a fact and a truth</b>.&rdquo;',
     AC + ', <i>The Christian System</i> (1839), p. 115', 'Campbell: a fact', 'cs',
     'Wright&rsquo;s history and Campbell&rsquo;s fact are the same thing: what God did. Campbell goes on: &ldquo;The work of redemption is a system of works, or deeds, on the part of Heaven&hellip; the most splendid series of moral facts which man or angel ever saw&rdquo; (p. 116). Raines: Scott preached Hebrews 11, faith as a story of deeds, and &ldquo;here I virtually surrendered.&rdquo;'))
# ---------- BACK TO WARREN (moved here 2026-11-28) ----------
HIDE(CARD('Back to Warren:<br>' + G('what Campbell said.'), 'With Wright&rsquo;s frame in hand: the Friday sermon, and the rule behind the vote.', 'Back to Warren'))
# ---------- FOR FACTS; AGAINST OPINIONS (Micah, 2026-11-28) ----------
A('<section class="slide breath sect" style="flex-direction:row;gap:5vw;align-items:center;justify-content:center">'
  '<img src="' + b64('raines-1828-reconstruction.png') + '" alt="" style="height:min(64vh,36vw);width:auto;filter:drop-shadow(0 6px 18px rgba(0,0,0,.7))">'
  '<div style="text-align:left"><div class=eyebrow style="text-align:left">Raines</div><h2 style="text-align:left;max-width:none">The rest<br>of the story</h2>'
  '<div class=table-line style="margin-left:0"></div></div>'
  '<aside class=notes>In Raines&rsquo;s own words, forty years on and two years on. The same reconstruction as at the start (a modern image, not a period likeness).</aside></section>')

A(QK('&ldquo;<b>The facts of the New Testament will conquer the world. They have conquered me</b>, and are now conquering thousands of others.&rdquo;',
     'Aylett Raines, letter to Campbell, Cincinnati, April 13, 1830 &middot; ' + MH30 + ', p. 149', 'Two years later', 'none',
     'Checked by eye in the scan (&ldquo;con quered&rdquo; split across a line). The letter: &ldquo;I wish to inform you that my &lsquo;Restorationist&rsquo; sentiments have been slowly and imperceptibly erased from my mind, by the ministry of Paul and Peter&hellip; After my immersion, I brought my mind, as much as I possibly could, like a blank surface, to the ministry of the New Institution&rdquo; (pp. 148&ndash;149). And: &ldquo;My former associates persecute me, I would say, most cruelly.&rdquo;', size='clamp(38px,8vmin,104px)', width='28ch'))
A(QK('&ldquo;<b>Had they attempted to brow-beat me I might have been ruined forever.</b> But treating me kindly, at the same time that they convinced me that my opinion, whether true or false, dwindled into nothingness in comparison with the faith of the gospel, <b>redeemed me</b>.&rdquo;',
     RAINES + ', p. 169', 'Forty years later', 'hay',
     'Before it: &ldquo;I was dealt with, and my case managed, by Bro. Campbell and all the chief brethren in very great kindness and wisdom.&rdquo; After: &ldquo;I became a day and night preacher of the gospel, and my mind becoming absorbed in this vast work, the opinion faded, and in ten months was numbered with all my former errors&rdquo; (pp. 169&ndash;170; a page break falls in that sentence).', size='clamp(34px,6vmin,78px)', width='34ch'))
A(QK('&ldquo;&hellip;<b>if I were Timothy, father Campbell should&hellip; be my Paul</b>.&rdquo;',
     'Aylett Raines, letter, 1830 &middot; ' + MH30 + ', p. 149', 'To Thomas Campbell', 'mh1830',
     'In full: &ldquo;I am strongly disposed to reciprocate the kindness of that beloved brother, by declaring, that, if I were Timothy, father Campbell should, in preference to any man, be my Paul.&rdquo; Thomas Campbell at the trial: &ldquo;if I were Paul, I would have Bro. Raines&hellip; to be my Timothy.&rdquo; &ldquo;You will not call this flattery. It is a warm sentimental effusion of my heart.&rdquo; Campbell printed the letter as proof of &ldquo;the wisdom of the course pursued.&rdquo; His own comment on his reasoning at Warren: &ldquo;I urged this course from the conviction that, if these opinions were not agitated nor discussed, the ancient gospel would cause them to wither away. This was my philosophy then&rdquo; (p. 148).', size='clamp(48px,10vmin,128px)', width='20ch'))

# Hidden in the reshape (2026-11-26), kept for reference
HIDE(QK('&ldquo;<b>The Old Testament has the authority that an earlier act of the play would have, no more, no less.</b>&rdquo;',
     LAING + ', p. 19', 'The two covenants', 'hcba',
     'Raines&rsquo;s third night: he &ldquo;did not know the difference between the old covenant and the new&rdquo; and &ldquo;made of them a chaos.&rdquo; Wright: earlier acts are &ldquo;not at all appropriate to be picked up and hurled forward into Act 5 without more ado.&rdquo; Campbell, Rule 2: &ldquo;observe who it is that speaks, and under what dispensation.&rdquo;', size='clamp(40px,8.6vmin,110px)', width='26ch'))
HIDE(LIST('Campbell and Wright', 'Where they meet, where they part',
  ['<b>Both:</b> the Bible is mostly story, God&rsquo;s deeds; doctrine follows the facts.',
   '<b>Both:</b> read in acts; earlier acts are not today&rsquo;s script.',
   '<b>Campbell:</b> facts are plain; the same rules give the same conclusions.',
   '<b>Wright:</b> facts come inside a story; we improvise the last act.'],
  'Four clicks. Campbell hoped &ldquo;all who work by the same rules, come to the same conclusions&rdquo; (MH 1846, p. 13). Lexington, February 1832, proved otherwise: pledged to &ldquo;the New Testament alone,&rdquo; they split within a week over who may serve the loaf. Wright: &ldquo;the more that you insist that you are based on the Bible, the more fissiparous you become&rdquo; (Laing, p. 13). Our summary: Wright is a restorationist with a better epistemology; Campbell was a narrative theologian with a Baconian one. And Raines: what changed him was not a rule but a story read whole, and two old men who treated him kindly.',
  size='clamp(30px,5.8vmin,72px)', gap='2.4vmin'))
HIDE(CARD('How Wright-pilled<br>' + G('are we?'),
  'Held over from Chapter 7. Otter Creek reads Wright: Josh Graves, the sermons, the classes, the books on the shelf. Why are we drawn to him? Maybe because he gives back the half of Campbell his heirs dropped: the story. [Micah: examples from Otter Creek.]', 'An observation'))
# Displaced by the paired slides (2026-11-27)
HIDE(w7.NEXT_WEEK[1])   # "Story authority"
HIDE(w7.NEXT_WEEK[0])   # "Most of the Bible does not consist of rules... Nor does it consist of creeds"
HIDE(w7.NEXT_WEEK[3])   # "not merely of the professional caste"
HIDE(QK('&ldquo;The church would then live under the &lsquo;authority&rsquo; of the extant story, being required to offer <b>something between an improvisation and an actual performance of the final act</b>.&rdquo;',
     LAING + ', p. 19', 'Our part', 'hcba',
     '&ldquo;Appeal could always be made to the inconsistency of what was being offered with a major theme or characterization in the earlier material.&rdquo; Faithful improvisation: not repeating earlier scenes, not making up a new play.'))
HIDE(QK('&ldquo;&hellip;some of Christianity&rsquo;s Great Traditions have <b>slipped their moorings and floated off into the blue sky of speculation</b>&hellip;&rdquo;',
     W18 + ', p. 20', 'Wright, on the creeds', 'w18',
     'His example is Chalcedon, through Henry Chadwick: &ldquo;Abstract terms do not do justice to the vivid figure of the four Gospels.&rdquo; And: &ldquo;the ways we have perceived and re-expressed it have indeed introduced mistakes, precisely by not attending to the historical setting and meaning&rdquo; (p. 19). Dogma, tradition and piety &ldquo;all need to submit&hellip; to the original meaning of scripture itself.&rdquo;'))
HIDE(QK('&ldquo;<b>The historian has to plunge into the real world</b>, to follow the Jesus of Philippians 2 into the messy and risky sphere of history itself&hellip; in order to find out what it is in fact that God has sovereignly done&hellip;&rdquo;',
     W18 + ', p. 22', 'Wright, the historian', 'w18',
     'Then: &ldquo;We do not know this in advance. The first disciples didn&rsquo;t know it in advance.&rdquo; Campbell&rsquo;s word for what God has done is a fact: &ldquo;Fact means something done.&rdquo;'))

# ---------- CLOSE ----------
A('<section class="slide"><div class=eyebrow>The quiz, again</div>'
  '<h2 style="max-width:none;font-size:clamp(40px,8vmin,104px)">&ldquo;Obey the gospel&rdquo;</h2>'
  '<div class="sub frag" style="font-size:clamp(26px,5vmin,62px);color:var(--gold)">Which gospel? The story, read whole.</div>'
  '<aside class=notes>One click. Scott&rsquo;s gospel was a story with points you could count on five fingers, preached a whole chapter at a time; Raines obeyed it before he had given up his opinion. The gospel to obey is the story, not a system about it.</aside></section>')
A(ASK(0, 'All four, together. One answer serves them.', 'Our questions'))
# One idea, three ramifications (Micah, 2026-11-26). The four earlier ideas (IDEAS, above) are no longer shown.
A('<section class="slide idea room"><div class=eyebrow>Today&rsquo;s idea</div>'
  '<h2 style="max-width:none">The Bible read as Story,<br>' + G('and the Story does the work.') + '</h2>'
  '<div class=litany style="text-align:left;gap:2.6vmin;max-width:90vw;margin-top:6vmin">'
  + ''.join('<div class="no frag" style="font-size:clamp(30px,5.6vmin,70px)">%s</div>' % t for t in (
    'This is how <b>Stone-Campbell</b> can unite on the Bible.',
    'This is how <b>Walter Scott</b> can be so compelling.',
    'This is how <b>Alexander Campbell</b> can embrace a Universalist.'))
  + '</div><aside class=notes>One idea, three clicks for its ramifications. '
  '<b>Stone-Campbell:</b> Lexington, 1832, united on the story itself and left the readings free. Wright: the story is still going, and the whole church is in it. '
  '<b>Scott:</b> four nights of whole chapters (1 Cor 1, 1 Cor 15, the two covenants, Hebrews 11); the story converted a man no argument could. Robbins: he convinced them &ldquo;that God meant what he said.&rdquo; '
  '<b>Campbell:</b> faith rests on the testimony of the story, &ldquo;No testimony, no faith&rdquo;; Raines&rsquo;s Universalism was an opinion about what the story had not told, so it could be held &ldquo;as private property.&rdquo; And it was held kindly: Raines, &ldquo;Had they attempted to brow-beat me I might have been ruined forever. But treating me kindly&hellip; redeemed me.&rdquo; '
  '</aside></section>')
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>Backup prompts (off the slide): Where do we still read the Bible as a book of proverbs, a verse at a time? What opinions do we hold as tests of fellowship? Who has been our Thomas Campbell, kind while we were wrong?</aside>',
         w3b.pick('&#9670; for discussion', 0), flags=re.S).replace('&#9670; for discussion', '&#9670; for discussion &middot; Chapter 9', 1))
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>The site: stone-campbell.micahredding.com. Today&rsquo;s sources: Hayden, <i>Early History of the Disciples in the Western Reserve</i> (1875), with Raines&rsquo;s own recollections; Richardson&rsquo;s <i>Memoirs</i>; Campbell, &ldquo;Millennium.&mdash;No. II&rdquo; (1830); Eddy, <i>Universalism in America</i>; Wright&rsquo;s Laing Lecture.</aside>',
          w3b.pick('stone-campbell.micahredding.com'), flags=re.S).replace('<h2 class=url>stone-campbell.micahredding.com</h2>',
          '<h2 class=url style="letter-spacing:.02em"><span style="color:var(--gold)">stone-campbell</span><span style="color:#ede4d3;opacity:.75">.micahredding.com</span></h2>', 1))
A(BLACK)
