# -*- coding: utf-8 -*-
# Chapter 11: Restoration and Science (Sunday, December 13, 2026).
# Draft 1 (2026-12-10), built from outline revision 3: research database,
# 10 Research Projects/Restoration and Science/ (note 38).
# Build:  python3 decks/src/week11map/build.py   ->  decks/chapter11.html
# Edit in the page:  python3 decks/edit.py 11   (Esc toggles edit mode; see decks/EDIT_MODE.md)
import importlib.util, os, re

_H = os.path.dirname(os.path.abspath(__file__))
def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_H, '..', rel))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
w10 = _load('w10slides', 'week10/slides.py')
w9, w8, w4, w3b = w10.w9, w10.w8, w10.w4, w10.w3b
C, CARD, G, BLACK, Q, N = w4.C, w4.CARD, w4.G, w4.BLACK, w8.Q, w8.N
PATDEFS, CHRISTENDOM_CSS = w8.PATDEFS, w8.CHRISTENDOM_CSS
QK, LIST, K = w8.QK, w8.LIST, w8.K
SIDEBG, SECT = w10.SIDEBG, w10.SECT

# The public copy (CH11_PUBLIC=1, built for the class site; Micah, 2026-12-13: "this is how it was taught... push a copy to the live s-c site"):
# leaves out the two images not cleared for publication (the Dicus portrait; Christianity Today's reactor image, replaced by its citation)
# and shows the CC BY-SA credit on the Benedict photo (images/SOURCES.md).
PUBLIC = os.environ.get('CH11_PUBLIC') == '1'
S = []
A = S.append
def HIDE(slide): pass

# ---------- OPENING ----------
A(w3b.S[0])   # the class title (Chapter 3b's slide, borrowed: edit mode will not change it here)

A('<section class="slide" data-a=title><div class=eyebrow>Our Wild Democracy &middot; Chapter 11</div>'
  '<h1>Science &amp; Reason</h1><div class=table-line></div>'
  '<div class=sub>and religious reformation</div>'
  '<aside class=notes>Title and subtitle: Micah, 2026-12-12 (was &ldquo;Science &amp; Restoration&rdquo;).</aside></section>')

# ---------- DRAFT 1 (2026-12-10), built from outline revision 3 (research vault, note 38) ----------
# Quotes come from notes where they were already checked (quote bank = note 19; notes 26, 32, 34-38).
# Lines marked [ai] in the notes are draft wording for Micah to replace or keep.
import base64
def _b64(rel):
    return 'data:image/%s;base64,' % ('png' if rel.endswith('.png') else 'jpeg') + base64.b64encode(open(os.path.join(_H, 'images', rel), 'rb').read()).decode()
def LINES(*ls): return '<br>'.join(ls)

def FULLBG(slide, img, dim=.38):
    # a landscape photograph across the whole slide, darkened, the words over it (Micah, 2026-12-11: Freed-Hardeman)
    i = slide.index('<section'); j = slide.index('>', i)
    tag = slide[i:j]
    tag = tag.replace('class="slide', 'class="slide withbg', 1) if 'class="slide' in tag else tag.replace('class=slide', 'class="slide withbg"', 1)
    layer = ('<img class=bgl src="%s" alt="" style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;'
             'filter:sepia(.35) brightness(%s);z-index:0">'
             '<style>.withbg>*:not(.bgl):not(aside){position:relative;z-index:1}.withbg{text-shadow:0 2px 14px #000}</style>') % (_b64(img), dim)
    return slide[:i] + tag + slide[j:j + 1] + layer + slide[j + 1:]


def SIDE(slide, img, **kw):
    if PUBLIC and img == DICUS: return slide   # not cleared for publication: the slide without the portrait
    if PUBLIC and img == BENEDICT:   # CC BY-SA 3.0: the credit on the slide itself
        slide = slide.replace('<aside class=notes>', '<div class=cite style="position:absolute;right:2.2vmin;bottom:5.4vmin;font-size:clamp(10px,1.5vmin,16px);opacity:.8">Photo: WDKrause, Wikimedia Commons, CC BY-SA 3.0</div><aside class=notes>', 1)
    # Chapter 10's portrait at the left, fading into the dark, with the text moved right (Micah, 2026-12-11: Benedict "as we did with the last deck")
    # Micah, 2026-12-11: "brighten all the person photos that underlay text"; Benedict and Garfield "move to the right, fade in a little bit more"; "brighten Garrison"
    kw.setdefault('dim', LOOK.get(img, {}).get('dim', .62))
    if 'left' in LOOK.get(img, {}): kw.setdefault('left', LOOK[img]['left'])
    old = w10.w9.b64; w10.w9.b64 = _b64
    try: return w10.SIDEBG(slide, img, **kw)
    finally: w10.w9.b64 = old
DICUS = 'dicus-portrait-micah.jpg'   # photo Micah supplied in chat, 2026-12-11; see SOURCES.md
GARFIELD_YOUNG = 'garfield-brady-1860s.jpg'   # Brady-Handy, 1855-65 (LOC), nearer his age at the 1858 debate
GLOVER_OFFICIAL = 'glover-official-2020.jpg'   # NASA official portrait, 2020 (see SOURCES.md)
CAMPBELL = 'ac-middle-engraving.jpg'   # steel engraving supplied by Micah (Chapter 9, week9/images/SOURCES.md)
GARFIELD = 'garfield-brady-1870s.jpg'   # Brady-Handy collection, Library of Congress, public domain (see SOURCES.md)
BENEDICT = 'benedict-berlin-2011.jpg'
# portraits behind every quoted person (Micah, 2026-12-11: "pictures for all the characters invoked"; sources in images/SOURCES.md)
LUTHER = 'luther-cranach-1526.jpg'; KEPLER = 'kepler-von-aachen-1612.jpg'; BACON = 'bacon-van-somer-1617.jpg'; BOYLE = 'boyle-kerseboom-1689.jpg'
SPRAT = 'sprat-dahl-1683.jpg'; WSCOTT = 'walter-scott.jpg'; ERRETT = 'errett-portrait.jpg'; TCAMPBELL = 'tcampbell.jpg'
ROBINSON = 'robinson-weir-1857.jpg'   # conjectural (no portrait from life exists); Weir, Brooklyn Museum version
JTJOHNSON = 'jt-johnson-1861.jpg'; GARRISON = 'jh-garrison-at-72.jpg'; GLOVER = 'glover-iss-2021.jpg'
LOOK = {   # brightness (Chapter 10 used .42) and, for two, the image moved right (Chapter 10 used left -9vw)
    ROBINSON: {'dim': .74, 'left': '4vw'},   # face into view (2026-12-13)
    BENEDICT: {'dim': .74, 'left': '-1vw'}, GARFIELD: {'dim': .74, 'left': '-1vw'}, GARFIELD_YOUNG: {'dim': .74, 'left': '-1vw'},
    GARRISON: {'dim': 1.0}, GLOVER_OFFICIAL: {'dim': .85},
    WSCOTT: {'left': '-1vw'}, BACON: {'left': '-1vw'}, SPRAT: {'left': '-1vw'}, TCAMPBELL: {'left': '-1vw'},
}   # WDKrause, Wikimedia Commons, CC BY-SA 3.0 (see SOURCES.md)

# ---------- 1. THE ANTHEM ----------
A(CARD('What is the Anthem<br>' + G('of the Church of Christ?'),
  'The opening quiz. Let them answer. Answer: 728b (note 34 &sect;0).', 'Quiz', ';font-size:10vmin;line-height:1.15'))
A(CARD('<span style="color:var(--gold);font-size:2.6em;line-height:1">728b</span><br><span style="font-size:.7em">&ldquo;Our God, He Is Alive&rdquo;</span>',
  'Title line only on screen unless Micah adds lyric lines himself (his fair-use call; the AI does not copy lyrics). '
  'A. W. Dicus, &copy; 1966; <i>Songs of the Church</i> (1977), no. 728b.', ''))
A('<section class="slide breath"><div class=eyebrow>The lyrics</div><h2 style="max-width:none">There is, beyond the azure blue,<br>A God, concealed from human sight<br>He tinted skies with heav&rsquo;nly hue<br>And framed the worlds with His great might.</h2>'
  '<aside class=notes>728b, first lines, as Micah supplied them (2026-12-11).</aside></section>')
A('<section class="slide breath"><div class=eyebrow>The lyrics</div><h2 style="max-width:none"><span style="color:var(--gold)">There is a God, He is alive,<br>In Him we live and we survive;<br>From dust our God created man,<br>He is our God, the great I Am.</span></h2>'
  '<aside class=notes>Blank for Micah to write into (added 2026-12-11).</aside></section>')
A('<section class="slide breath"><div class=eyebrow>The lyrics</div><h2 style="max-width:none">There was a long, long time ago,<br>A God whose voice the prophets heard.<br>He is the God that we should know,<br>Who speaks from His inspired word.</h2>'
  '<aside class=notes>Blank for Micah to write into (added 2026-12-11).</aside></section>')
A('<section class="slide breath"><div class=eyebrow>The lyrics</div><h2 style="max-width:none">Secure, is life from mortal mind,<br>God holds the germ within His hand,<br>Though men may search, they cannot find,<br>for God alone does understand.</h2>'
  '<aside class=notes>Blank for Micah to write into (added 2026-12-11).</aside></section>')
A('<section class="slide breath"><div class=eyebrow>The lyrics</div><h2 style="max-width:none">Our God, whose Son upon a tree,<br>A life was willing there to give,<br>That He from sin might set man free,<br>And evermore with Him could live.</h2>'
  '<aside class=notes>Blank for Micah to write into (added 2026-12-11).</aside></section>')
A(SIDE(LIST('1888&ndash;1978', 'Aaron Wesley Dicus', [
    'Gospel preacher in Indiana',
    'Inventor: the &ldquo;Signal&rdquo; turn indicator, U.S. Patent 1,359,341 (1920)',
    'Ph.D. in physics, Indiana University',
    'Head of physics at Tennessee Polytechnic',
  ], 'Facts verified in the research README, &ldquo;Dicus and 728b&rdquo; (notes 19, 27). '
     'Not verified, so do not say them as fact: the 1922 patent story; that he was going blind when he wrote it; that the song answered the &ldquo;Is God Dead?&rdquo; cover (say &ldquo;the same year&rdquo;; the claim first appears 2023&ndash;24). '
     'Aside: 1966 is also the year the genetic code was completed. [ai] A meeting handbill on the same page (from an Abilene Christian University blog, undated) bills &ldquo;A. W. Dicus Ph. D.&rdquo;, head of physics at Tennessee Polytechnic, in a lecture series at an Indianapolis church of Christ whose first night was &ldquo;Paganism and Christianity.&rdquo; Seen 2026-12-11 at therestorationmovement.com, <i>_states/florida/dicus.html</i>.'), DICUS))
A(SIDE(CARD('&ldquo;He was a man with high moral principles. He joined the Churches of Christ because it&hellip; appealed to ' + G('his analytical, scientific mind.') + '&rdquo;'
  '<div style="font-size:.42em;color:var(--bone-dim);margin-top:1.2em">Hymnary.org, &ldquo;A. W. Dicus&rdquo;</div>',
  ('&bull; Verbatim from Hymnary.org&rsquo;s biography, https://hymnary.org/person/Dicus_AW (read 2026-12-11; Micah identified the source). The ellipsis (Micah&rsquo;s cut) drops &ldquo;subscribed to the Bible alone, which.&rdquo; Its credit line: &ldquo;by permission of Phyllis Dicus, from <i>Songs and Hymns by A. W. Dicus: a scientist with a song</i> (Rossville, Ga.: The Dicus Family, 1973)&rdquo; and G. C. Finley, <i>Our Garden of Song</i> (1980). Same page: he vowed that if he got an education he would spend his life serving the Lord.<br>&bull; The family biography (aaronwesleydicus.wordpress.com) has a longer form: &ldquo;Being a man of extremely high moral principles, he was delighted to find a religious body that subscribed to the Bible and the Bible alone. This was particularly appealing to his analytical, scientific mind.&rdquo;<br>&bull; Same page: &ldquo;This humble Christian, with a great scientific mind, saw no contradiction between the Bible and Science.&rdquo;<br>&bull; Also: &ldquo;baptized into Christ in the summer of 1908,&rdquo; converted from &ldquo;a denominational faith with which he had become quite dissatisfied.&rdquo; Born May 30, 1888, Festus, Missouri (therestorationmovement.com Dicus page).'),
  'Hymnary.org', ';font-size:7.2vmin;line-height:1.2'), DICUS))  # Micah 2026-12-13: 'enlarge text on 11' (was 5.4vmin)
A(SIDE(CARD('The song is ' + G('natural theology.'),
  'Micah&rsquo;s point: the heavens declare. Then let the room look up (the next slides have no commentary).', 'Dicus'), DICUS))

# ---------- THE HEAVENS: Roman Space Telescope first images (released Dec. 7, 2026) ----------
ROMAN = 'NASA, STScI, Caltech/IPAC &middot; Nancy Grace Roman Space Telescope, Dec. 2026'
def SKY(img, title, note, fit='cover', credit=ROMAN):
    # an image-only, full-bleed slide; portrait images are shown whole on black (fit='contain')
    return ('<section class="slide" style="padding:0;background:#000">'
            '<img src="%s" alt="%s" style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:%s">'
            '<div style="position:absolute;left:3vw;bottom:3vh;font-family:\'IM Fell English SC\',Georgia,serif;color:var(--bone);'
            'font-size:clamp(18px,3vmin,38px);text-shadow:0 2px 12px #000">%s</div>'
            '<div style="position:absolute;right:3vw;bottom:3.4vh;font-family:Spectral,Georgia,serif;color:var(--bone-dim);'
            'font-size:clamp(10px,1.4vmin,16px);text-shadow:0 1px 8px #000">%s</div>'
            '<aside class=notes>%s</aside></section>' % (_b64(img), title, fit, title, credit, note))
A(SKY('roman-carina.jpg', 'Carina Nebula',
      'Roman&rsquo;s first images, released Dec. 7, 2026. A billion-pixel mosaic, about 2.5 million stars. Let them look.'))
A(SKY('roman-orion-zoom.jpg', 'Orion Nebula', 'An eight-field mosaic: stars and planets forming. (Cropped to the core.)'))
A(SKY('roman-milkyway-core-zoom.jpg', 'The heart of the Milky Way', 'Twenty-eight fields, about 300 million stars. (Cropped to the center and its dust lanes.)'))
A(SKY('roman-fornax-a-zoom.jpg', 'Fornax A and NGC 1317', 'A galaxy pair; the shells around Fornax A record past mergers.'))
A(SKY('roman-abell3128-zoom.jpg', 'Galaxy cluster Abell 3128',
      'About 800 million light-years away, with hundreds of thousands of galaxies behind it.',
      credit='NASA, Caltech/IPAC, STScI &middot; Nancy Grace Roman Space Telescope, Dec. 2026'))
HIDE(SKY('roman-lmc.jpg', 'Large Magellanic Cloud', 'Optional: the crowded bar of the LMC. Unhide by changing HIDE to A.'))

# ---------- 2. CAMPBELL AND THE FOSSILS ----------
A(SIDE(LIST('Maysville, Kentucky &middot; March 25, 1839', 'Campbell addresses the Maysville Lyceum', [
    'A lyceum: the town&rsquo;s lecture and self-improvement society',
    'He spoke the day his six-month preaching tour ended',
    'His skeptics are in books, not in the room: Laplace and Hume. Nature&rsquo;s laws never change, so no miracle can be believed',
    'His answer: geology. The rocks show creation came in stages',
    'In hand: a piece of fossil sea-shells he had just picked up in Mason County',
  ], 'Source: &ldquo;An Address to the Maysville Lyceum, 1839,&rdquo; reprinted as &ldquo;Supernatural Facts,&rdquo; <i>Popular Lectures and Addresses</i> (1863), pp. 142&ndash;62. &ldquo;Fatigued as I am with the labors of a six months&rsquo; tour, only closed this forenoon in this city.&rdquo; The lyceum had &ldquo;unanimously elect[ed]&rdquo; him &ldquo;an honorary member of your institution,&rdquo; whose object was &ldquo;Mental and Moral Improvement&rdquo;; such lyceums give &ldquo;at least half the advantages of a collegiate course&rdquo; (p. 142). No skeptic debated him that night: &ldquo;we shall contend with none but these two great masters of the hosts of skepticism,&rdquo; Laplace and David Hume (p. 144). Laplace, as Campbell quotes him: &ldquo;the probability of the continuance of the laws of nature is superior to every other evidence.&rdquo; He tells the audience they &ldquo;live and move and have your being on an immense bed of sea-shells deposited ages since by the movements of a shoreless ocean.&rdquo; Date: Richardson, <i>Memoirs</i> II (address &ldquo;on March 25th, to the Maysville Lyceum&rdquo;). Campbell was 50. Twenty years before Darwin (<i>On the Origin of Species</i>, published Nov. 24, 1859).'), CAMPBELL))
A(SIDE(Q('&ldquo;' + 'There is no bribing of these fossil witnesses.' + '&rdquo;',
    'Alexander Campbell, Maysville, Ky., 1839 &middot; &ldquo;Supernatural Facts,&rdquo; <i>Popular Lectures</i>, p. 149', 'Campbell and the fossils')
  + N('In the British Museum he passes the idols to look at the Iguanodon and the mastodon (next slides).',
      'The quotation marks just before this line in the source belong to 2 Peter 3; this sentence is Campbell&rsquo;s.'), CAMPBELL))
A(SIDE(Q('&ldquo;' + 'While, then, the last days of the creation-week may have been no more than twenty-four hours, the first two or three may have been ' + G('twenty-four thousand years,') + ' for any thing which science or the Bible avers on the subject.' + '&rdquo;',
    'Alexander Campbell, Maysville, Ky., 1839 &middot; &ldquo;Supernatural Facts,&rdquo; <i>Popular Lectures</i> (1861), p. 153', 'How long were the days?')
  + N('Same address as the fossil witnesses. His argument: a spinning mass of vapor would not turn as fast on its first rotation as it does now, so nothing requires the first days to be 24 hours.',
      'The number is 24,000, not 2,400. The 1839 printing (<i>Millennial Harbinger</i> 1839, p. 251) has a blotted comma that the OCR reads as &ldquo;2400&rdquo;; the 1861 reprint spells it out. Both page images checked 2026-12-11.',
      'He then calls it &ldquo;a free-will offering, uncalled for by the oracles of faith or of reason,&rdquo; and still defends creation &ldquo;in six common days&rdquo; against the skeptic. He is opening room, not settling the question.'), CAMPBELL))
A(SIDE(LIST('Eight years later, 1847', 'Letters home to his daughter', [
    'Campbell sails back to Britain, where he had studied at Glasgow as a young man',
    'He writes to his daughter Clarinda; the letters run in the <i>Harbinger</i> as &ldquo;Letters from Europe&rdquo;',
    'At sea: what geology shows about the age of the earth',
    'In London: the British Museum&rsquo;s fossil room',
  ], 'Twelve years before <i>On the Origin of Species</i> (published Nov. 24, 1859). Letters at <i>MH</i> 1847, p. 456 (at sea) and pp. 692&ndash;94 (London, &ldquo;Letters from Europe&mdash;No. XVIII&rdquo;).'), CAMPBELL))
A(SIDE(Q('&ldquo;' + 'In this, too, because of its relation to the science of geology, I took ' + G('more interest than in any of the treasures') + ' of the rooms already noted.' + '&rdquo;',
    'Alexander Campbell to his daughter Clarinda, London, 1847 &middot; &ldquo;Letters from Europe,&rdquo; <i>Millennial Harbinger</i> 1847, p. 693', 'A letter to his daughter')
  + N('The British Museum, 1847, after the Egyptian rooms (the idols, the mummies). &ldquo;This&rdquo; is the room of fossils, &ldquo;the remains of worlds passed away.&rdquo;',
      'London, just after his imprisonment in Glasgow; eight years after Maysville, twelve before Darwin (<i>On the Origin of Species</i>, published Nov. 24, 1859). Page images checked 2026-12-11 (archive.org millennialharbinger1847, leaves 707&ndash;708).'), CAMPBELL))

A(SKY('dinkel-maidstone-iguanodon.jpg', 'The Iguanodon',
      'Campbell lists it first (&ldquo;Iquanodon&rdquo;). This is the &ldquo;Mantell-piece&rdquo;: Iguanodon bones in a block of stone quarried at Maidstone, Kent, drawn by Mantell&rsquo;s artist Joseph Dinkel. [ai] Background, not checked here: the British Museum bought Mantell&rsquo;s collection, this slab included, in 1838, so it was probably in the room Campbell saw. It is in the Natural History Museum today. Now classed as <i>Mantellisaurus</i> or <i>Mantellodon</i>.',
      fit='contain', credit='Joseph Dinkel, lithograph, 1840s &middot; Wikimedia Commons, public domain'))
A(SKY('nhm-maidstone-iguanodon.jpg', 'The Iguanodon slab today',
      'The same Maidstone slab (NHMUK 3741), photographed at the Natural History Museum, London, June 4, 2017. Dinkel drew it turned on its side. '
      'Wikipedia&rsquo;s <i>Mantellisaurus</i> article captions this photo as the Maidstone specimen; the Commons page itself says only &ldquo;Mantellisaurus bones NHM&rdquo;; the match to Dinkel&rsquo;s lithograph checked by eye 2026-12-12 [ai]. '
      'The Museum bought Mantell&rsquo;s collection in 1838 (more came in 1853), so this is very probably what Campbell saw in 1847 (NHM, &ldquo;Dinosaur collection&rdquo;; not confirmed from a primary source).',
      fit='contain', credit='Natural History Museum, London &middot; photo the paleobear, Flickr, via Wikimedia Commons, CC BY 2.0'))
# Side path (Micah, 2026-12-12): the Iguanodon rebuilt
A(SKY('mantellisaurus-restoration.jpg', 'What the Iguanodon looked like',
      '[ai] The Maidstone animal is now classed as <i>Mantellisaurus</i>: McDonald (2012) &ldquo;cf. <i>Mantellisaurus</i>&rdquo;; Paul (2012) made it <i>Mantellodon carpenteri</i>; Norman (2013) put it back in <i>Mantellisaurus atherfieldensis</i> (Wikipedia, &ldquo;Mantellisaurus,&rdquo; accessed 2026-12-12). '
      'Size: about 7 m (23 ft) long (Dinosaur Isle / dinowight.org.uk, tertiary); about 750 kg (1,650 lb) (Paul 2008, as cited in Wikipedia). '
      'Then: Mantell in 1825, scaling up from the teeth, guessed it &ldquo;might have been up to 18 metres (59 feet) long&rdquo; (Wikipedia, &ldquo;Iguanodon,&rdquo; citing Mantell 1825). The giants of 1847 were bigger in the mind than in life. '
      'Restoration: TotalDino, 2025, CC BY 4.0 (Wikimedia Commons, File:Mantellisaurus_TD.png).',
      fit='contain', credit='Restoration by TotalDino, 2025 &middot; Wikimedia Commons, CC BY 4.0'))
A(SKY('mantellisaurus-nhm-mount.jpg', 'Its kind, mounted',
      '[ai] A near-complete skeleton of the same species, <i>Mantellisaurus atherfieldensis</i> (the holotype, NHMUK PV R5764), in the Dinosaur Gallery of the Natural History Museum, London. Not the Maidstone animal: this one was found later. About 7 m long. '
      'Photo: bryansjs (Flickr), Feb. 20, 2018, CC BY-SA 2.0 (Wikimedia Commons, File:Mantellisaurus_left_side.jpeg).',
      fit='contain', credit='Natural History Museum, London &middot; photo bryansjs, Flickr, via Wikimedia Commons, CC BY-SA 2.0'))
A(SKY('nhm-anning-plesiosaur.jpg', 'A plesiosaur like those he saw',
      'Campbell: &ldquo;the plesiosaurs and ichthyosaurs.&rdquo; This one, found by Mary Anning at Lyme Regis, is in the marine reptile gallery of the Natural History Museum, London. [ai] Not the one he saw: this 1823 skeleton belonged to the Duke of Buckingham and reached the British Museum only in 1848, a year after his visit (Geological Society, &ldquo;Plesiosaurus dolichodeirus, found 1823,&rdquo; accessed 2026-12-12). What he saw were Thomas Hawkins&rsquo;s plesiosaurs and ichthyosaurs, bought by the Museum in 1834 and 1840 (Geological Society, &ldquo;Thomas Hawkins,&rdquo; accessed 2026-12-12).',
      credit='Natural History Museum, London &middot; photo Matt Brown, Wikimedia Commons, CC BY 2.0'))
A(SKY('thalassiodracon-nhm.jpg', 'A plesiosaur he probably saw',
      '[ai] <i>Thalassiodracon hawkinsii</i>, from Street, Somerset: Thomas Hawkins acquired it before 1834 (Wikipedia, &ldquo;Thalassiodracon,&rdquo; accessed 2026-12-12), and Hawkins sold his collection to the British Museum &ldquo;in two parts&hellip; in 1834 and 1840&rdquo; (Geological Society, &ldquo;Sea Dragons, 1832&ndash;1834&rdquo;). So it was very probably in the room in 1847. Not confirmed: the Museum&rsquo;s accession record. '
      'The photo is matched to the lectotype (NHMUK PV OR 2018) only by Wikipedia&rsquo;s caption; Wikipedia also gives OR 2020 once. Photo: the paleobear (Flickr), June 4, 2017, CC BY 2.0.',
      fit='contain', credit='Natural History Museum, London &middot; photo the paleobear, Flickr, via Wikimedia Commons, CC BY 2.0'))
A(SKY('nhm-ichthyosaurus.jpg', 'An ichthyosaur',
      'An <i>Ichthyosaurus</i> in the Natural History Museum, London: the &ldquo;fish-lizard&rdquo; of the Jurassic seas.',
      fit='contain', credit='Natural History Museum, London &middot; photo Gary Todd, Wikimedia Commons, CC0'))
HIDE(SKY('deinotherium-eppelsheim.jpg', 'The Deinotherium',
      'Optional (unhide by changing HIDE to A). Campbell names the Deinotherium. This is a cast of the famous skull found at Eppelsheim, Germany, in 1835, the find that made the animal known; it is at the Dinotherium Museum in Eppelsheim, not London.',
      fit='contain', credit='Eppelsheim Dinotherium Museum &middot; photo Rudolf H. Boettcher, Wikimedia Commons, CC BY-SA 4.0'))
A(SKY('nhm-megatherium.jpg', 'The Megatherium',
      'The giant ground sloth Campbell names. A <i>Megatherium americanum</i> skeleton at the Natural History Museum, London. Mantell&rsquo;s 1851 handbook puts the Mastodon &ldquo;beyond the Megatherium&rdquo; in the same gallery (see the next slide&rsquo;s note).',
      fit='contain', credit='Natural History Museum, London &middot; photo APK, Wikimedia Commons, CC BY 4.0'))
A(SKY('nhm-american-mastodon.jpg', '&ldquo;The skeleton of the American Mastodon&rdquo;',
      'The skeleton Campbell names in the letter is still standing. It is Albert Koch&rsquo;s &ldquo;Missourium,&rdquo; dug up in Missouri; the British Museum bought it in 1844 and Richard Owen had it taken apart and rebuilt as a proper mastodon (NHM, &ldquo;The making of an American mastodon&rdquo;). It now stands in Hintze Hall, Natural History Museum, London, almost exactly as Owen made it.'
      ' Mantell&rsquo;s 1851 handbook to the same gallery puts it in Room VI, beyond the Megatherium: &ldquo;9 feet 7 inches high, and 20 feet long&rdquo; (<i>Petrifactions and their Teachings</i>, p. 465). [ai]',
      credit='Natural History Museum, London &middot; photo Ricardalovesmonuments, Wikimedia Commons, CC BY-SA 4.0'))
# Micah, 2026-12-13: "move 23 after the dinosaur pictures, before his next quote"
A(SIDE(Q('&ldquo;' + 'In contemplating these huge lizards, inhabitants of climes that have been, but are not&hellip; we cannot but ' + G('assent to the revelations of geology,') + ' and admit those deductions which assert ' + G('the long series of ages') + '&hellip;' + '&rdquo;',
    'Campbell to Clarinda, 1847 &middot; <i>Millennial Harbinger</i> 1847, pp. 693&ndash;94', 'A letter to his daughter')
  + N('He has just listed the Iguanodon (printed &ldquo;Iquanodon&rdquo;), the plesiosaurs and ichthyosaurs, the Deinotherium, the Megatherium, and &ldquo;the skeleton of the American Mastodon.&rdquo;',
      'The full sentence ends: the long series of ages &ldquo;that passed away during the preparation of the materials of our terraqueous domicil, which were at the commencement of the present epoch, in a single week, new-modified, developed, and replenished for the comfortable residence of man.&rdquo; Be candid: deep time, but a literal week for the present creation.'), CAMPBELL))
A(SIDE(Q('&ldquo;' + 'Though some may be startled at the annunciation, it is nevertheless ' + G('demonstrable from the revelations of geology,') + ' from the silent developments of rocks and mountains and from the depths of the seas, that before the Lord created, replenished, and adorned the present earth, he had ' + G('for untold ages') + ' been preparing a comfortable habitation for man.' + '&rdquo;',
    'Alexander Campbell to his daughter Clarinda, at sea, 1847 &middot; &ldquo;Letters from Europe,&rdquo; <i>Millennial Harbinger</i> 1847, p. 456', 'A letter to his daughter')
  + N('Micah, 2026-12-12: placed after the fossil pictures as their summation, though written at sea, before London. Next page: fossils from microscopic shells &ldquo;up to the crocodile <i>Megalosaurus</i> seventy feet long&rdquo; (p. 457).',
      'Page image checked 2026-12-11 (archive.org millennialharbinger1847, leaf 470).'), CAMPBELL))

# Side path (Micah, 2026-12-12): the Megalosaurus he names at sea
A(SKY('megalosaurus-buckland-1824.jpg', 'The Megalosaurus jaw, 1824',
      'Campbell at sea, 1847: the fossils run from microscopic shells &ldquo;up to the crocodile Megalosaurus seventy feet long, and to that ancient monster of the main called the Dinotherium gigantium, the largest yet discovered&rdquo; (<i>MH</i> 1847, p. 457; checked against the archive.org text 2026-12-12). He knew it from reading: the bones are at Oxford, not in his British Museum list. '
      'The plate: William Buckland, &ldquo;Notice on the Megalosaurus or great Fossil Lizard of Stonesfield,&rdquo; <i>Transactions of the Geological Society of London</i>, 2nd ser., vol. 1 (1824), pl. 40, drawn by Mary Morland (later Mary Buckland). The paper that named the first dinosaur. Public domain.',
      fit='contain', credit='Mary Morland, in Buckland, <i>Trans. Geol. Soc.</i> 1824 &middot; Wikimedia Commons, public domain'))
A(SKY('megalosaurus-oumnh-display.jpg', 'The Megalosaurus bones at Oxford',
      '[ai] Oxford University Museum of Natural History: Buckland&rsquo;s bones, with the jaw (OUMNH J13505) among them per Wikipedia&rsquo;s caption. '
      'How long? Buckland repeated Cuvier&rsquo;s 40 feet, then in print &ldquo;60 to 70 feet&rdquo;; Owen (1841&ndash;42) cut it to 30 feet; today about 6 m (20 ft) and 700 kg (Wikipedia, &ldquo;Megalosaurus,&rdquo; accessed 2026-12-12). Campbell&rsquo;s &ldquo;seventy feet&rdquo; is Buckland&rsquo;s top figure. '
      'Photo: Ballista (English Wikipedia), 2006, CC BY-SA 3.0.',
      fit='contain', credit='Oxford University Museum of Natural History &middot; photo Ballista, Wikimedia Commons, CC BY-SA 3.0'))
A(SKY('crystal-palace-megalosaurus.jpg', 'Crystal Palace, 1854',
      '[ai] Benjamin Waterhouse Hawkins&rsquo;s life-size concrete Megalosaurus, commissioned in 1852 for the Crystal Palace grounds (Wikipedia, &ldquo;Megalosaurus&rdquo;), still in Crystal Palace Park, London. Seven years after Campbell&rsquo;s letter: how his generation pictured it, a giant four-legged lizard. '
      'Photo: Chris Sampson (Flickr), May 22, 2011, CC BY 2.0.',
      credit='Crystal Palace Park, London &middot; photo Chris Sampson, Flickr, via Wikimedia Commons, CC BY 2.0'))
# Micah, 2026-12-12: "Move the no creed section right after Garfield"
A(SECT('Why we could be open to science', 'Science and Creeds', '', 'Micah (2026-12-12).'))
HIDE(SIDE(Q('Were all students of the Bible taught to apply the same rules of interpretation to its pages, there would be ' + G('a greater uniformity in opinion and sentiment than ever resulted from the simple adoption of any written creed.'),
    'Campbell, &ldquo;Tracts for the People No. III,&rdquo; <i>Millennial Harbinger</i> 1846, p. 13', 'Rules, not creeds')
  + N('The tract reprints his 1835 treatise on interpretation from <i>Christianity Restored</i>. A shared method unites better than a shared conclusion.'), CAMPBELL))
A(Q('&ldquo;' + '[The Westminster Confession] if rigidly enforced, would excommunicate a large proportion of the United Presbyterian church herself, for some do not believe what is taught in the Westminster Confession, ' + G('in the chapter on creation, in its geological bearings.') + '&rdquo;',
    'W. C. McCune, a United Presbyterian pastor, quoted by C. L. Loos, &ldquo;Christian Union,&rdquo; <i>Millennial Harbinger</i> 1866, p. 172', 'A Presbyterian admits it')
  + N('Our editors printed this as proof of their plea: &ldquo;human creeds are the true causes of divisions&rdquo; (Loos, same page). A Presbyterian had a creation chapter to defend against geology; we had none. Checked against the page image.',
      'Also: Campbell, MH 1855, p. 68: &ldquo;No man ever had a mathematical creed, nor an astronomical, geological, or speculative creed.&rdquo; (He means creeds are for facts of the gospel, not systems.)'))
A(CARD('No creed,<br>' + G('so no &ldquo;six days&rdquo; clause to defend.'),
  'Westminster IV.1 binds &ldquo;in the space of six days&rdquo;; we bound no inference (note 37 B). Binding an inference is heresy (1832).', ''))
HIDE(CARD('We bound ourselves to Christ and to the facts.<br>' + G('Science can cost us an opinion.<br>It cannot cost us the faith.'),
  '[ai] draft wording for Micah (outline step 11).', ''))
# Micah, 2026-12-13: "Copy the AC slide on a side path about Deism, Atheism, Skepticism, after 34" (the same quotation is also in 'Our predecessors saw it', after Benedict)
A(SIDE(Q('This creed system has been the fruitful source of all the corruptions in morals, as well as the parent of all the religious discords now in Christendom. ' + G('But for it Deism, Atheism, and Scepticism would have found no resting place amongst us.'),
    'Alexander Campbell, debating Robert Owen, 1829 &middot; <i>Debate on the Evidences of Christianity</i>, vol. II, p. 108', 'Alexander Campbell')
  + N('Same page: &ldquo;Many of the sceptics, and even Mr. Owen himself, have been attacking anti-christ and thought they were opposing Christ.&rdquo;',
      'Also vol. I, p. 13: the sectarian spirit and absurd tenets &ldquo;afford more relevant reasons for the prevalence of scepticism than most of our professors are able to offer for their faith.&rdquo; Stone and Thomas Campbell say the same (note 11).'), CAMPBELL).replace('<section class="slide', '<section data-a=deism class="slide', 1))
# Micah, 2026-12-13: "put Science and Creeds section after AC and before Garfield section"

# ---------- 3. GARFIELD ----------
A(SIDE(LIST('1831&ndash;1881', 'James A. Garfield', [
    'Lawyer', 'Mathematician', 'Christian college president', 'Civil War general',
    'Restoration Movement preacher', 'US House of Representatives', 'President of the United States',
  ], 'Micah&rsquo;s list (2026-12-11). Background: preached with &ldquo;no other ordination than the approval&rdquo; of the churches (Hinsdale); headed the Eclectic Institute at Hiram, a Disciples school; his 1876 proof of the Pythagorean theorem. Earlier [ai] wording replaced. Sources: research vault note 03, &ldquo;Garfield and Denton, 1858&rdquo; (Hinsdale 1882 for the ordination line; Smith, <i>Life and Letters</i> I, p. 126 for &ldquo;millions of years&rdquo;). Dates: Jorgenson (born Nov. 19, 1831; shot July 2, 1881, died Sept. 19). '
     'The Denton story: eleven months before Darwin&rsquo;s <i>Origin</i> (published Nov. 24, 1859); both sides claimed the win; he then started a geology class at Hiram. '
     'Photo: Brady-Handy studio, 1870s (Library of Congress).'), GARFIELD))
A(SIDE(LIST('Chagrin Falls, Ohio &middot; December 27&ndash;31, 1858', 'The debate', [
    'William Denton: English-born geologist, freethinker and Spiritualist lecturer, challenging &ldquo;all comers&rdquo;',
    'Garfield, 27, principal at Hiram, took him up',
    'Five days, twenty half-hour speeches each',
    'Eleven months before Darwin&rsquo;s <i>Origin of Species</i>',
  ], 'Darwin&rsquo;s <i>On the Origin of Species</i> was published Nov. 24, 1859, eleven months after the debate. [ai] wording. Sources: research vault note 03 (&ldquo;Garfield and Denton, 1858&rdquo;). Hinsdale, <i>President Garfield and Education</i> (1882): Denton&rsquo;s challenge &ldquo;to all comers&rdquo;; his &ldquo;favorite weapon was the discoveries of science, especially geology.&rdquo; Garfield to Rhodes, Jan. 8, 1859 (Smith I, p. 124): two sessions a day, twenty speeches each, Monday to Friday; it was Denton&rsquo;s fortieth debate on the subject. '
     'Photo: Brady-Handy studio, 1870s (LOC); Micah chose it for all the Garfield slides. No portrait of Denton found.'), GARFIELD))
A(SIDE(Q('&ldquo;' + 'Man, animals and vegetables came into existence by the operation of the laws of spontaneous generation and progressive development, and there is ' + G('no evidence that there was ever any exertion of direct creative power') + ' on this planet.' + '&rdquo;',
    'The proposition: Denton affirmed, Garfield denied &middot; Smith, <i>Life and Letters of James Abram Garfield</i> I (1925), p. 123', 'The proposition')
  + N('Pre-Darwinian evolution: the &ldquo;development theory&rdquo; of Lamarck and <i>Vestiges of Creation</i> (Hinsdale). Denton&rsquo;s own 1880 wording differs slightly (<i>Is Darwin Right?</i>, p. 4). Checked against the Smith text 2026-12-11.'), GARFIELD))
A(SIDE(Q('&ldquo;' + 'that debate will be ' + G('the greatest occasion of my life thus far') + ' and I must give myself all the book advantages I can.' + '&rdquo;',
    'Garfield to J. H. Rhodes, Dec. 4, 1858 &middot; Smith I, p. 123', 'Getting ready')
  + N('Same letter: for ten days he had read every evening till midnight. His colleague Almeda Booth read &ldquo;eight or ten volumes&rdquo; and made notes for him (note 03).'), GARFIELD))
A(SIDE(Q('&ldquo;' + 'The whole subject of ' + G('Fossil Geology, Zoology &amp; Botany,') + ' Diversity of Language &amp; Unity of the Human Race&mdash;all come in as parts and links in the Discussion.' + '&rdquo;',
    'Garfield to Rhodes, Dec. 4, 1858 &middot; Smith I, p. 123', 'Getting ready')
  + N('A preacher preparing by reading science. Checked against the Smith text 2026-12-11.'), GARFIELD))
A(SIDE(Q('&ldquo;' + 'I refused to be swerved and continued my examination of ' + G('the Development theory') + ' till he was forced into the line of battle again.' + '&rdquo;',
    'Garfield to Rhodes, Jan. 8, 1859 &middot; Smith I, p. 124', 'The debate')
  + N('Denton opened with the nebular hypothesis, then for two days attacked the Bible&rsquo;s creation account; Garfield kept him on the science. &ldquo;The large hall was densely packed below and above and each session averaged from 700 to 1000 people&rdquo; (same letter).'), GARFIELD))
A(SIDE(Q('&ldquo;' + 'Bro Collins says that a few Christians are quite unsettled because Denton said &amp; ' + G('I admitted that the world had existed millions of years.') + ' I am astonished at the ignorance of the masses on these subjects.' + '&rdquo;',
    'Garfield, letter, early Jan. 1859 &middot; Smith I, p. 126', 'Millions of years')
  + N('He did not defend a young earth: Campbell&rsquo;s fossil witnesses, one generation on.',
      'Who won? Both sides claimed it. Garfield: Denton called him &ldquo;the strongest opponent he had ever met&rdquo;; Denton in 1880 called the campaign biographers&rsquo; story &ldquo;utterly false.&rdquo; No transcript survives (note 03).'), GARFIELD))
# Micah, 2026-12-12: "add a slide before 38 with this part of the quote"
A(SIDE(Q('&ldquo;' + 'I am bound to ' + G('carry the war into Carthage') + ' and pursue that miserable atheism to its hole.' + '&rdquo;',
    'Garfield, letter, early Jan. 1859 &middot; Smith I, p. 126', 'After the debate')
  + N('The letter&rsquo;s first sentence as Smith quotes it; &ldquo;Bro Collins says&hellip;&rdquo; (millions of years) and &ldquo;the battle of the evidences&rdquo; follow in the same letter. Carthage: Cato&rsquo;s &ldquo;Carthage must be destroyed&rdquo;; carry the war to the enemy&rsquo;s home ground. Checked against the vault text of Smith, 2026-12-12.'), GARFIELD))
A(SIDE(Q('&ldquo;' + 'the battle of the evidences must now be fought on ' + G('the field of the natural sciences') + '&rdquo;',
    'Garfield, same letter, after Hugh Miller &middot; Smith I, p. 126', 'After the debate')
  + N('Garfield&rsquo;s words, introduced &ldquo;Hugh Miller has it right when he says&rdquo;: a paraphrase of Miller, not Miller&rsquo;s own words. The letter opens: &ldquo;I am bound to carry the war into Carthage&rdquo; (previous slide).'), GARFIELD))
A(SIDE(LIST('After the debate', 'Science at Hiram', [
    'A geology class that &ldquo;recited at five o&rsquo;clock in the morning&rdquo;',
    'A natural history society to survey &ldquo;Hiram Hill&rdquo;',
    '&ldquo;Geology and Religion&rdquo; lectures in the nearby towns',
  ], 'Before the debate he taught languages, not science. Hinsdale, <i>President Garfield and Education</i> (1882): in 1853&ndash;54, still a student, he is listed as &ldquo;Teacher in the English Department, and of the Ancient Languages&rdquo;; the next two years &ldquo;arithmetic, grammar, algebra, penmanship, geometry, and classes in classics&rdquo; (p. 37); from 1857 &ldquo;Principal, and Teacher of Ancient Languages&rdquo; (p. 47). Over his Hiram years as a whole: &ldquo;classics and mathematics, history, philosophy, criticism, English literature, rhetoric, English analysis, and geology&rdquo; (p. 51); the geology came after Denton. A Latin and Greek teacher came out of the debate and started a geology class at five in the morning. (Checked against the vault text of Hinsdale, 2026-12-12.) '
     '[ai] wording. Hinsdale (1882) for the five o&rsquo;clock class; Garfield to Hinsdale, Jan. 10, 1859 and Smith I, pp. 126, 136 for the society and lectures (note 03). Smith dates the start of his public career to &ldquo;the hall at Chagrin Falls.&rdquo; (Ohio Senate, 1859: cut from the list, Micah 2026-12-12.) Ten years later, the next slide.'), GARFIELD))
A(SIDE(Q('&ldquo;' + 'This age&hellip; recognizes more fully than any other ' + G('the reign of law;') + ' that not physical nature alone, but man and great communities of men, are modified and controlled by laws which are as old as creation. It is a part of that great reform which Bacon applied to science, and which modern nations are applying to politics.' + '&rdquo;',
    'James A. Garfield, April 6, 1869 &middot; <i>Works</i>, ed. Hinsdale, I, p. 444', 'Garfield')
  + N('&ldquo;It&rdquo; is the age&rsquo;s recognition of the reign of law, the sentence before, now on screen (Micah asked, 2026-12-11). Speech in the House on the bill for the ninth census. The ellipsis drops &ldquo;is pre-eminently distinguished by the fact that it&rdquo;. Checked against the vault text of <i>Works</i> I, p. 444.',
      'Garfield, a Disciples preacher before he was president; in 1858 he debated the materialist William Denton.',
      'Hold this sentence: it is the whole chapter in one line.'), GARFIELD))


# ---------- 3b. BACON COLLEGE (own beat after Garfield, Micah 2026-12-11) ----------
# Micah, 2026-12-12: "Make a vertical timeline that shows Hiram, Bethany, and Bacon, revealing each with a click, revealing Bacon as the first college"
def _row(o, year, name, place, extra=''):
    return ('<div class="frag" data-o="%d" style="display:flex;align-items:center;gap:3.2vmin;margin:0 0 5.2vmin;position:relative">'
            '<div style="width:3.4vmin;height:3.4vmin;border-radius:50%%;background:var(--gold);flex:none;margin-left:-1.7vmin;box-shadow:0 0 0 1vmin #100d0a"></div>'
            '<div style="font-family:\'IM Fell English SC\',Georgia,serif;color:var(--gold);font-size:6.4vmin;min-width:3.2em">%s</div>'
            '<div><div style="font-size:5.4vmin;line-height:1.1">%s</div><div style="font-size:2.9vmin;color:var(--bone-dim);margin-top:.6vmin">%s</div>%s</div></div>') % (o, year, name, place, extra)
A('<section class="slide" data-a=colleges-timeline><div style="text-align:left;width:min(78vw,1250px);margin:0 auto">'
  '<div class=eyebrow style="margin-bottom:4vmin">Our colleges</div>'
  '<div style="border-left:.5vmin solid var(--gold);padding-left:0;margin-left:2vmin">'
  + _row(3, '1836', 'Bacon College', 'Georgetown, Kentucky',
         '<div style="font-size:3.6vmin;color:var(--gold);font-style:italic;margin-top:1vmin">the first</div>')
  + _row(2, '1840', 'Bethany College', 'Bethany, Virginia (now West Virginia) &middot; Alexander Campbell')
  + _row(1, '1850', 'Western Reserve Eclectic Institute', 'Hiram, Ohio &middot; Hiram College from 1867 &middot; Garfield&rsquo;s school')
  + '</div></div>'
  + N('Three clicks, in reverse: Hiram (Garfield&rsquo;s school, just seen), then Bethany (Campbell&rsquo;s), then Bacon, the first.',
      'Bacon College: &ldquo;the first true institution of higher learning to be founded by members of the Stone-Campbell Movement&rdquo;; opened 1836 in Georgetown, Kentucky (<i>Encyclopedia of the Stone-Campbell Movement</i>, &ldquo;Bacon College,&rdquo; p. 55).',
      'Bethany: &ldquo;Founded in 1840 by Alexander Campbell&rdquo;; &ldquo;The oldest continuing institution of higher education established by the Stone-Campbell Movement&rdquo; (<i>Encyclopedia</i>, &ldquo;Bethany College,&rdquo; p. 74). Opened 1841.',
      'Hiram: the Western Reserve Eclectic Institute, &ldquo;established in 1850&rdquo;, first term Nov. 27, 1850, a high-school-level institution at first; renamed Hiram College Feb. 20, 1867 (<i>Encyclopedia</i>, &ldquo;Hiram College,&rdquo; p. 394).',
      'Checked against the vault extract of the <i>Encyclopedia</i>, 2026-12-12. [ai] layout and labels.'))

A(SIDE(CARD('Bacon College<div class=cite style="margin-top:.9em;font-size:.32em">Georgetown, Kentucky &middot; November 1836</div>',
  'Micah: in this era Bacon is science, the way Newton stands for physics. Naming a college for Bacon is like naming it Science University. Bacon College, Georgetown, Ky., 1836. (The on-screen &ldquo;&asymp; Science University&rdquo; line was cut, Micah 2026-12-12; say it aloud if wanted.) Date: organized Nov. 10, 1836, classes Nov. 14 (Stevenson 1946, p. 164). '
  'Portrait: Walter Scott, invited &ldquo;by unanimous vote, to become the first president of Bacon College&rdquo; (Stevenson, <i>Voice of the Golden Oracle</i>, 1946, pp. 164&ndash;68).', ''), WSCOTT))

A(SIDE(LIST('The founding', 'Bacon College, 1836', [
    'Thornton F. Johnson, professor of mathematics and civil engineering, is pushed out of Baptist Georgetown College',
    'He starts a new college: organized Nov. 10, 1836; classes begin Nov. 14',
    'First proposed name: ' + G('&ldquo;Collegiate Institute and School for Civil Engineers&rdquo;'),
    'Walter Scott, first president, by unanimous vote',
    'Chartered by the Kentucky legislature, Feb. 23, 1837',
  ], '[ai] wording. Stevenson, <i>Voice of the Golden Oracle</i> (1946), p. 164: &ldquo;a split from Georgetown College, forced by the Baptists&rsquo; exclusion of Thornton Johnson&rdquo;; the first proposed name shows &ldquo;the preponderance of science in the curriculum.&rdquo; The Encyclopedia (Harrison, &ldquo;Bacon College,&rdquo; p. 55) has &ldquo;a period of conflict with the Baptists&rdquo; and calls it the movement&rsquo;s first true institution of higher learning.'), WSCOTT))
HIDE(SIDE(Q('Man, the servant and interpreter of nature, understands and practices ' + G('just in proportion to his knowledge of nature&rsquo;s laws.'),
    'Walter Scott, president&rsquo;s address, Bacon College, Feb. 1837, rendering the first aphorism of Bacon&rsquo;s <i>Novum Organum</i> &middot; <i>The Christian</i> (Georgetown, Ky.), 1837, p. 41', 'The president&rsquo;s address')
  + N('&ldquo;The State-System&rdquo; (pp. 25&ndash;71). Its first half is the Reformation, Bacon&rsquo;s life and a long account of the <i>Novum Organum</i>; its second half builds the curriculum under nature, art, society and religion (note 36 &sect;5b; Stevenson p. 166).',
      'Scott&rsquo;s line pairing Luther and Bacon, and the founders&rsquo; reason for the name, come later, in the Bacon section.'), WSCOTT))
HIDE(LIST('Harrodsburg', 'A college that kept going', [
    'Scott leaves after a year; D. S. Burnet, president 1837&ndash;39',
    '1839: moves to Harrodsburg, Ky.; James Shannon, president 1840&ndash;50',
    'Early 1850s: the money runs out, and it shrinks to a preparatory school',
    '1859: reopens as ' + G('Kentucky University'),
  ], '[ai] wording. Encyclopedia of the Stone-Campbell Movement (2004): &ldquo;Bacon College,&rdquo; p. 55 (move, Shannon, preparatory school, 1859); &ldquo;Burnet, David Staats&rdquo; (president 1837&ndash;39); &ldquo;Shannon, James&rdquo; (&ldquo;From 1840 to 1850&rdquo;).'))
# Micah, 2026-12-12: a tree of the splits and joins instead of a list. Dates from the Encyclopedia entries "Bacon College" (p. 55) and "Lexington Theological Seminary".
_BC = ('<svg viewBox="0 0 1600 900" style="position:absolute;inset:0;width:100%;height:100%" font-family="Spectral,Georgia,serif">'
  '<g fill="none" stroke-width="6" stroke-linecap="round" style="stroke:var(--bone-dim)">'
  '<path d="M110,190 H690 C760,190 750,450 800,450" stroke-dasharray="2 14"/>'
  '<path d="M110,450 H980"/>'
  '<path d="M980,450 C1050,450 1050,230 1120,230 H1520"/>'
  '<path d="M980,450 H1520"/>'
  '<path d="M980,450 C1050,450 1050,690 1120,690 H1520"/></g>'
  '<g style="fill:var(--gold)"><circle cx="110" cy="450" r="11"/><circle cx="420" cy="450" r="8"/><circle cx="600" cy="450" r="8"/>'
  '<circle cx="800" cy="450" r="13"/><circle cx="980" cy="450" r="11"/><circle cx="1520" cy="230" r="11"/><circle cx="1520" cy="450" r="11"/><circle cx="1520" cy="690" r="11"/></g>'
  '<text x="800" y="70" text-anchor="middle" font-family="\'IM Fell English SC\',Georgia,serif" font-size="30" letter-spacing="4" style="fill:var(--gold)">What Bacon College became</text>'
  '<g style="fill:var(--bone)" font-size="36">'
  '<text x="110" y="420">Bacon College</text>'
  '<text x="600" y="420" text-anchor="middle">Kentucky University</text>'
  '<text x="110" y="170">Transylvania University, Lexington</text></g>'
  '<g style="fill:var(--bone-dim)" font-size="24">'
  '<text x="110" y="492">1836, Georgetown</text>'
  '<text x="420" y="492" text-anchor="middle">1839, Harrodsburg</text>'
  '<text x="600" y="492" text-anchor="middle">1859</text>'
  '<text x="700" y="540" text-anchor="middle" font-style="italic">Civil War: a hospital, then fire</text>'
  '<text x="110" y="228" font-style="italic">the oldest college west of the Alleghenies</text>'
  '<text x="965" y="372" text-anchor="end">1877&ndash;78</text>'
  '<text x="965" y="402" text-anchor="end">they separate</text></g>'
  '<g text-anchor="middle" font-size="24" style="fill:var(--bone)">'
  '<text x="800" y="610" style="fill:var(--gold)" font-size="28">1865 &middot; one university, in Lexington</text>'
  '<text x="800" y="648">College of the Bible, 1865</text>'
  '<text x="800" y="680">Arts and Sciences</text>'
  '<text x="800" y="712">Agricultural and Mechanical College, 1866</text></g>'
  '<g text-anchor="end" font-size="34" style="fill:var(--gold)">'
  '<text x="1495" y="210">Transylvania University</text>'
  '<text x="1495" y="430" font-size="30">Lexington Theological Seminary</text>'
  '<text x="1495" y="670">University of Kentucky</text></g>'
  '<g text-anchor="end" font-size="22" style="fill:var(--bone-dim)">'
  '<text x="1495" y="268">called Kentucky University until 1908</text>'
  '<text x="1495" y="488">the College of the Bible until 1965</text>'
  '<text x="1495" y="728">from the state&rsquo;s A&amp;M college</text></g>'
  '<text x="800" y="860" text-anchor="middle" font-size="18" style="fill:var(--bone-dim)"><tspan font-style="italic">Encyclopedia of the Stone-Campbell Movement</tspan> (2004), &ldquo;Bacon College&rdquo; and &ldquo;Lexington Theological Seminary&rdquo;</text>'
  '</svg>')
# Micah, 2026-12-13: "put the image on 48 behind 47" (Morrison Hall behind the tree; the photo slide hidden)
A('<section class="slide" style="padding:0"><img src="' + _b64('morrison-hall-habs-1940.jpg') + '" alt="" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.32">'
  '<div style="position:absolute;inset:0;background:radial-gradient(ellipse at center,rgba(16,13,10,.55) 0%,rgba(16,13,10,.8) 100%)"></div>' + _BC + '<aside class=notes>' + 'Behind: Morrison Hall, Transylvania, Lexington (Lester Jones, Historic American Buildings Survey, June 1, 1940; public domain). Built 1833 by Gideon Shryock (<i>Encyclopedia</i>, &ldquo;Transylvania University,&rdquo; p. 745). ' + ' '.join([
  'Read the tree left to right: Bacon College (Georgetown, 1836; Harrodsburg, 1839; reopened as Kentucky University, 1859) joins Transylvania at Lexington in 1865 as one university with a College of the Bible (1865), arts and sciences, and the state A&amp;M (1866); in 1877&ndash;78 it comes apart into three.',
  'Encyclopedia, &ldquo;Lexington Theological Seminary&rdquo;: &ldquo;In 1877 an independent College of the Bible was created. The state legislature pulled the A &amp; M College out of the university and established what would ultimately become the University of Kentucky&rdquo;; the arts college kept the name Kentucky University and in 1908 reclaimed the Transylvania name. [ai] The A&amp;M separation is usually dated 1878; the Encyclopedia gives no year for it, hence &ldquo;1877&ndash;78.&rdquo;',
  'Dashed line: Transylvania before the merger (its founding date is not in the Encyclopedia entry, so it is not on the slide).',
]) + ' ' + ' '.join(['Source: Richard L. Harrison Jr., &ldquo;Bacon College,&rdquo; <i>Encyclopedia of the Stone-Campbell Movement</i> (2004), p. 55. '
     'Its line: the A&amp;M college &ldquo;would become the University of Kentucky&rdquo;; the liberal arts college kept the name Kentucky University &ldquo;until 1908, when the name of Transylvania University was reclaimed&rdquo;; the College of the Bible was &ldquo;renamed Lexington Theological Seminary&rdquo; in 1965. '
     'Also: during the Civil War the Harrodsburg building was a hospital and then burned. Robert Milligan, president of Bacon College and Kentucky University in the 1850s, headed the College of the Bible from 1865 (Encyclopedia, Milligan caption). '
     '[ai] The A&amp;M date the Encyclopedia gives is 1866; its separation from Kentucky University (1878) is not in this entry, so say &ldquo;later became.&rdquo;']) + '</aside></section>')
HIDE(SKY('morrison-hall-habs-1940.jpg', 'Morrison Hall, Transylvania, Lexington',  # hidden, Micah 2026-12-13: its image now behind the tree slide
  'Built 1833 by Gideon Shryock; &ldquo;the centerpiece of the campus in the twenty-first century&rdquo; (<i>Encyclopedia</i>, &ldquo;Transylvania University,&rdquo; p. 745). After the Civil War, when Bacon College&rsquo;s Harrodsburg campus was destroyed, &ldquo;a remnant of Bacon College&rsquo;s faculty and students moved to Lexington, becoming part of Kentucky University,&rdquo; which merged with Transylvania in 1865 (same entry). '
  'No picture of Bacon College&rsquo;s own buildings in Georgetown or Harrodsburg has been found yet. Note: this entry says Bacon moved to Harrodsburg &ldquo;By 1840&rdquo;; the tree slide gives 1839, from the &ldquo;Bacon College&rdquo; entry.',
  credit='Lester Jones, Historic American Buildings Survey, June 1, 1940 (public domain)'))

# ---------- 4. WHY WE COULD BE OPEN TO SCIENCE (moved before the question, Micah 2026-12-11) ----------
A(SECT('Why we could be open to science', 'Science of Scripture', '', 'Micah (2026-12-12): Campbell read Scripture the way you would read any ancient text, with a scientific mind. Quotes: Facts and Story (Campbell and Wright) note 01 &sect;3.'))
HIDE(SIDE(Q('&ldquo;' + 'The Bible is a book of facts, not of opinions, theories, abstract generalities, nor of verbal definitions' + '&rdquo;',
    'Alexander Campbell, <i>The Christian System</i>, ch. II &sect;VII, p. 19', 'Scripture read like evidence')
  + N('Campbell reads Scripture the way science reads evidence. The same literal, historical reading freed the study of nature (Harrison).',
      'Tammany Hall (speaker&rsquo;s note): in New York, 1834, Campbell asked to address the skeptics of the &ldquo;Halls of Science&rdquo;; Thanksgiving evening, an hour and a half. &ldquo;Christianity, a religion of facts, and not of opinions, was to be tried in the proper court, as other questions of fact are to be tried&rdquo;; it &ldquo;submits to the common judges, laws, and witnesses&rdquo; (MH 1834, pp. 39&ndash;40). A faith that asks to be tried by evidence cannot refuse the court when geology testifies.'), CAMPBELL))
A(SIDE(Q('The words and sentences of the Bible are to be translated, interpreted, and understood according to ' + G('the same code of laws and principles of interpretation by which other ancient writings') + ' are translated and understood',
    'Alexander Campbell, <i>The Christian System</i>, ch. II &sect;IV, p. 16', 'Like any ancient writing')
  + N('He goes on: God &ldquo;spoke as one person converses with another&rdquo;; &ldquo;otherwise it would be no revelation, but would always require a class of inspired men to unfold and reveal its true sense to mankind.&rdquo; No priestly class of interpreters.'), CAMPBELL))
A(SIDE(Q('We plead for ' + G('no special rules for the Bible.') + ' We take all the rules necessary for translating or expounding any ancient human composition.',
    'Campbell, &ldquo;On the Laws of Interpretation, No. I,&rdquo; <i>Millennial Harbinger</i> 1831, p. 490', 'No special rules')
  + N('Two pages earlier (p. 488): most readers &ldquo;have a system of religion already perfected before they undertake the interpretation of the book, and that decides more than all the rules of interpretation.&rdquo; The system first, the evidence after: the very fault Bacon found in the schools.'), CAMPBELL))
A(SIDE(Q('On opening any book in the sacred Scriptures, consider first ' + G('the historical circumstances of the book.'),
    'Campbell, Rule 1 of seven, <i>The Christian System</i>, p. 16 (from <i>Christianity Restored</i>, 1835)', 'Rule 1')
  + N('The rule goes on: &ldquo;These are the order, the title, the author, the date, the place, and the occasion of it.&rdquo; (Cut from the slide, Micah, 2026-12-12.)', 'Rule 2: &ldquo;observe who it is that speaks, and under what dispensation he officiates.&rdquo; Rules 3&ndash;5: ordinary philology, usage, context. Rule 7: &ldquo;We must come within the understanding distance&hellip; God himself is the centre of that circle, and humility is its circumference.&rdquo; (Bacon: enter &ldquo;as a little child.&rdquo;)'), CAMPBELL))
HIDE(SIDE(Q('&ldquo;' + 'by the application of all those rules by which you arrive at the meaning of any book or writing in the world' + '&rdquo;',
    'Campbell, <i>Living Oracles</i>, Preface to the Narratives (1826), p. xvi', 'Scripture read like evidence')
  + N('Scott and Galileo&rsquo;s telescope (speaker&rsquo;s note): &ldquo;It is related of Galileo, that he one day invited a man who was his opponent, to look through his telescope, and behold Jupiter and his four moons.&rdquo; The man refused. Scott: &ldquo;Are you that man?&rdquo; (<i>Messiahship</i>, 1859, p. 94). Ask the room.'), CAMPBELL))
HIDE(Q('Mr. Campbell ' + G('strictly applied the inductive method to the Bible,') + ' and made its facts and revelations the great basis of religious thought',
    'Robert Richardson, <i>Memoirs of Alexander Campbell</i> II, p. 106', 'Richardson on Campbell')
  + N('Richardson was a physician and chemist, and Campbell&rsquo;s colleague at Bethany. The sentence opens: &ldquo;Lifting himself above all human theories and speculations.&rdquo;'))
HIDE(Q('It pleased God the Father, Son, and Holy Ghost&hellip; in the beginning, to create or make of nothing the world, and all things therein&hellip; ' + G('in the space of six days,') + ' and all very good.',
    'Westminster Confession of Faith (1647), ch. IV.1, &ldquo;Of Creation&rdquo; &middot; Schaff, <i>Creeds of Christendom</i> 3:611', 'The creed the Campbells left')
  + N('The Campbells were Seceder Presbyterians, bound to this Confession. The Shorter Catechism Q. 9 has the same phrase (Schaff 3:677). Checked against Schaff&rsquo;s English column (the Latin is interleaved in the OCR).'))
# ---------- 4. THE QUESTION ----------
A(CARD('Why were they so<br>' + G('invested in science?'), 'The question the rest of the chapter answers.'))
# Micah, 2026-12-12: "Make a summary slide before Benedict"
# Micah, 2026-12-13: "49, drop 'in summary', and then make these items bullets and larger"
def BULLETS(eyebrow, items, note, size='clamp(30px,7.2vmin,96px)'):   # a list with gold bullets, no title, one item per click
    bul = '<span style="display:inline-block;width:1.1em;text-indent:0;color:var(--gold)">&bull;</span>'
    return LIST(eyebrow, '', [bul + it for it in items], note,
                size=size + ';padding-left:1.1em;text-indent:-1.1em;line-height:1.2', gap='3.2vmin').replace('<h2 style="max-width:none"></h2>', '')
A(BULLETS('So far', [
    # Micah, 2026-12-13: reworded to match the left column of 'The mirror' (slide 64), gold on the same words
    'Nature reveals God',
    'Science against ' + G('atheism'),
    'No creed: ' + G('open') + ' to discovery',
    'Children of the ' + G('Enlightenment') + '?',
  ], 'Micah&rsquo;s points (2026-12-12), reworded 2026-12-13 to match the mirror&rsquo;s &ldquo;We said&rdquo; column (was: Science was evangelism; Non-creedalism meant openness to scientific discovery; The Enlightenment). The fourth leads into the usual charge, next: the movement as a child of the Enlightenment.'))
# ---------- 5. THE TURN: BENEDICT ----------
A(Q('&ldquo;' + 'The symbolism of the name &lsquo;Bacon College&rsquo; pointed to the grounding of the Stone-Campbell Movement ' + G('in the rationalism of the Enlightenment.') + '&rdquo;',
    'Richard L. Harrison, Jr., &ldquo;Bacon College,&rdquo; <i>Encyclopedia of the Stone-Campbell Movement</i> (2004), p. 55', 'What we usually hear')
  + N('Micah, 2026-12-12: the charge the talk answers. Stone-Campbell is often criticized as a child of the Enlightenment, which presumably we have moved beyond.<br>'
      'Checked against the vault extract of the <i>Encyclopedia</i>. The sentence before it: John Locke &ldquo;was frequently referred to by Alexander Campbell as &lsquo;the Christian philosopher.&rsquo;&rdquo;<br>'
      'The sharper form, from inside Churches of Christ: C. Leonard Allen, <i>Things Unseen</i> (2004), p. 185: the tradition &ldquo;has been notably shaped and compromised by the spirit of its founding age: the moderate Enlightenment and American democracy.&rdquo; Also the <i>Encyclopedia</i>, &ldquo;Mormonism&rdquo; (Richard T. Hughes), p. 545: the Campbell movement &ldquo;combined the restoration vision with Enlightenment rationalism.&rdquo;'))
# Micah, 2026-12-12: "before Pope Benedict and the Enlightenment, have a slide just introducing the pope"
A(SIDE(CARD('Pope Benedict XVI<div class=cite style="margin-top:.9em;font-size:.32em">Joseph Ratzinger &middot; 1927&ndash;2022<br>Pope, 2005&ndash;2013</div>',
  'Born April 16, 1927 (Holy Saturday), Marktl am Inn, Bavaria; ordained priest 1951; archbishop of Munich and Freising 1977; from Nov. 25, 1981 prefect of the Congregation for the Doctrine of the Faith under John Paul II; elected pope April 19, 2005, taking the name Benedict XVI (<i>The Essential Pope Benedict XVI</i>, 2008, chronology, pp. 37&ndash;41). '
  'Resigned: announced Feb. 11, 2013, effective Feb. 28, 2013, the first pope to resign in some 600 years; died Dec. 31, 2022, aged 95, at the Mater Ecclesiae Monastery in the Vatican (Vatican News, official biography and obituary, Dec. 31, 2022, https://www.vaticannews.va/en/vatican-city/news/2022-12/pope-emeritus-benedict-xvi-official-biography.html ; accessed 2026-12-12). '
  '[ai] slide wording.', ''), BENEDICT))
A(SECT('The turn', 'Pope Benedict on the Enlightenment', '', 'Subiaco, April 1, 2005, the day before John Paul II died.'))
A(SIDE(Q('&ldquo;' + 'From the beginning, Christianity has understood itself as the religion of the Logos, as ' + G('the religion according to reason.') + '&rdquo;',
    'Joseph Ratzinger, Subiaco, 2005 &middot; <i>The Essential Pope Benedict XVI</i> (2008), p. 333', 'Benedict')
  + N('Logos: word, reason. The religion of reason.', 'He spoke at Subiaco as Cardinal Ratzinger, two and a half weeks before his election. Photo: Benedict XVI in Berlin, 2011, by WDKrause, Wikimedia Commons, CC BY-SA 3.0.'), BENEDICT))
# Micah, 2026-12-13: "Yes" (add the church-and-state sentence between "religion according to reason" and "the same dignity")
A(SIDE(Q('&ldquo;' + 'As a religion of the persecuted, a universal religion beyond the different states and peoples, it has ' + G('denied the state the right to regard religion as a part of state ordering,') + ' thus postulating freedom of faith.' + '&rdquo;',
    'Ratzinger, Subiaco &middot; <i>Essential Pope Benedict XVI</i>, p. 333', 'Church and state')
  + N('The sentence between &ldquo;the religion according to reason&rdquo; and &ldquo;the same dignity&rdquo;, in the book&rsquo;s wording (checked against the Library text, 2026-12-13). The next slide&rsquo;s &ldquo;In this connection, the Enlightenment is of Christian origin&rdquo; reaches back to both this and the dignity sentence.',
      'Reason, freedom of faith, the limits of the state and equal dignity, in three consecutive sentences.'), BENEDICT))
A(SIDE(Q('&ldquo;' + 'It has always defined men, all men without distinction, as creatures and images of God, proclaiming for them, in terms of principle&hellip; ' + G('the same dignity.') + '&rdquo;',
    'Ratzinger, Subiaco &middot; <i>Essential Pope Benedict XVI</i>, p. 333', 'Reason and dignity')
  + N('Cut at the ellipsis (Micah, 2026-12-12): &ldquo;although within the imperative limits of social ordering,&rdquo;.', 'Micah: reason is about reasoning, a way of relating to another person as a fellow rational creature, appealing to their own conscience, which the church identified as the image of God, rather than to force or violence.'), BENEDICT))
A(CARD('Not being intellectual:<br>' + G('How we stand in relation to each other.'),  # Micah 2026-12-13: cut " or smart"
  'Micah&rsquo;s words (note 38 outline): how we talk to each other, and what we impose on each other.', 'What reason means'))
A(SIDE(Q('&ldquo;' + 'In this connection, ' + G('the Enlightenment is of Christian origin,') + ' and it is no accident that it was born precisely and exclusively in the realm of the Christian faith' + '&rdquo;',
    'Ratzinger, Subiaco &middot; <i>Essential Pope Benedict XVI</i>, p. 333', 'Benedict')
  + N('&ldquo;In this connection&rdquo;: the connection is the sentence before, all men images of God with the same dignity.'), BENEDICT))
A(SIDE(Q('&ldquo;' + 'whenever Christianity, against its nature and unfortunately, had become a tradition and religion of the state' + '&rdquo;',
    'Ratzinger, Subiaco &middot; <i>Essential Pope Benedict XVI</i>, p. 333', 'The embarrassing admission')
  + N('Where the Enlightenment was born: in the realm of the faith, but where the faith had become a state religion.'), BENEDICT))
A(SIDE(Q('&ldquo;' + 'the voice of reason had become too domesticated. &hellip; It was and is the merit of the Enlightenment to have again proposed ' + G('these original values of Christianity') + ' and of ' + G('having given back to reason its own voice.') + '&rdquo;',
    'Ratzinger, Subiaco &middot; <i>Essential Pope Benedict XVI</i>, p. 333', 'The embarrassing admission')
  + N('The church had muzzled reason; the Enlightenment gave it back its voice.',
      'Like John Paul II on Galileo (1992): &ldquo;The error of the theologians of the time&rdquo;; &ldquo;a tragic mutual incomprehension&rdquo; (pas.va). It is an admission, not strictly an apology.',
      'Rome&rsquo;s own road (optional): Syllabus of Errors (1864) condemned no. 15, &ldquo;Every man is free to embrace and profess that religion&hellip;&rdquo;; <i>Dignitatis Humanae</i> (1965) affirms religious freedom. Say &ldquo;condemned in 1864, affirmed in 1965,&rdquo; not &ldquo;Rome contradicted itself&rdquo; (note 24).',
      'Why I quote Catholics: they often understand Christian history and its relation to doctrine better than many of us do (Micah).'), BENEDICT))
A(LIST('Benedict', 'What has universal validity', [
    '&ldquo;religion <span style="color:var(--gold)">cannot be imposed by the state</span> but can only be accepted in freedom&rdquo;' + '<span class=cite style="font-size:.5em;display:block;margin-top:.2em">Subiaco, 2005, p. 331</span>',
    '&ldquo;respect of the <span style="color:var(--gold)">fundamental rights of man equal for all</span>&rdquo;' + '<span class=cite style="font-size:.5em;display:block;margin-top:.2em">Subiaco, 2005, p. 331</span>',
    '&ldquo;the <span style="color:var(--gold)">separation of powers</span> and control of power&rdquo;' + '<span class=cite style="font-size:.5em;display:block;margin-top:.2em">Subiaco, 2005, p. 331</span>',
    'Religious freedom, &ldquo;an essential principle of the modern State,&rdquo; recovers &ldquo;<span style="color:var(--gold)">the deepest patrimony of the Church</span>&rdquo;' + '<span class=cite style="font-size:.5em;display:block;margin-top:.2em">To the Roman Curia, Dec. 22, 2005</span>',
  ], 'Micah, 2026-12-13: &ldquo;there might be several quotes from him we need to pull. If they are short, they could go together on one page.&rdquo; Title: [ai] wording, from his phrase: these are &ldquo;important acquisitions that can pretend to universal validity&rdquo; (Subiaco, <i>Essential Pope Benedict XVI</i>, p. 331; the three items there are one sentence, quoted in full). The fourth is Benedict XVI, Christmas address to the Roman Curia, Dec. 22, 2005 (vatican.va; vault extract): &ldquo;The Second Vatican Council, recognizing and making its own an essential principle of the modern State with the Decree on Religious Freedom, has recovered the deepest patrimony of the Church.&rdquo; The slide paraphrases its frame ([ai]); the quoted words are his. Same address, if asked: &ldquo;the American Revolution was offering a model of a modern State that differed from the theoretical model with radical tendencies that had emerged during the second phase of the French Revolution.&rdquo; Caution: Benedict does not credit the Protestant Reformation for any of this. He traces it to Christianity itself and to the Enlightenment&rsquo;s recovery of it. The Reformation link is our witnesses&rsquo; (Kepler, Bacon, Campbell, Garrison), next section.', size='clamp(22px,3.6vmin,46px)'))
A(CARD('When the church stops giving reason its voice,<br>' + G('Reason finds a way.'),
  'Micah (2026-12-11): if the church could not remain open to ongoing reform, reason would not stop. It would continue in the form of secularism and unbelief. Our predecessors understood this too.', ''))
A(SIDE(Q('This creed system has been the fruitful source of all the corruptions in morals, as well as the parent of all the religious discords now in Christendom. ' + G('But for it Deism, Atheism, and Scepticism would have found no resting place amongst us.'),
    'Alexander Campbell, debating Robert Owen, 1829 &middot; <i>Debate on the Evidences of Christianity</i>, vol. II, p. 108', 'Our predecessors saw it')
  + N('Same page: &ldquo;Many of the sceptics, and even Mr. Owen himself, have been attacking anti-christ and thought they were opposing Christ.&rdquo;',
      'Also vol. I, p. 13: the sectarian spirit and absurd tenets &ldquo;afford more relevant reasons for the prevalence of scepticism than most of our professors are able to offer for their faith.&rdquo; Stone and Thomas Campbell say the same (note 11).'), CAMPBELL))
A(CARD('The antidote to unbelief:<br>' + G('a church open to reform.'),
  'Micah: open, as Benedict says, to all that is truly rational. Fully open to correction and change and evolution in its understanding of the Word of God and the work of God in creation.', ''))
A(SIDE(Q('&ldquo;' + 'we Christians must be very careful to remain faithful to this fundamental line: to live a faith that comes from the Logos, from creative reason, which, because of this, is also ' + G('open to all that is truly rational.') + '&rdquo;',
    'Ratzinger, Subiaco &middot; <i>Essential Pope Benedict XVI</i>, p. 334', 'Open to correction')
  + N('Cut (Micah, 2026-12-12): &ldquo;it is necessary that both sides engage in self-reflection and be willing to correct themselves.&rdquo; The quote now starts at &ldquo;we Christians must be very careful&rdquo; (Micah, 2026-12-12), the start of the sentence in the book (p. 334); the full sentence begins &ldquo;In the so-necessary dialogue between secularists and Catholics, we Christians&hellip;&rdquo;. &ldquo;Both sides&rdquo;: the church and the Enlightenment. The second half closes the same paragraph as the creative-reason line.'), BENEDICT))
# Micah, 2026-12-13: "Swap 60 and 61, then swap 61 and 62": the card, then Open to correction, then Creative reason
A(SIDE(Q('&ldquo;' + 'Only ' + G('creative reason,') + ' which in the crucified God is manifested as love, can really show us the way.' + '&rdquo;',
    'Ratzinger, Subiaco &middot; <i>Essential Pope Benedict XVI</i>, p. 334', 'Creative reason')
  + N('Micah: the primacy of creative reason as the nature of the human person, and the ordering principle of how people relate in society.'), BENEDICT))
# Micah, 2026-12-13: "Same for 63" (as slide 49: drop 'In summary'; bullets, larger)
A(BULLETS('Benedict', [
    # Micah, 2026-12-13: "make 63 match the Benedict column of the mirror" (slide 64), gold on the same words
    'Christianity is the religion of the ' + G('Logos'),
    'Close the church to reason, and reason ' + G('finds a way'),
    '&ldquo;' + G('open') + ' to all that is truly rational&rdquo;',
    '&ldquo;the ' + G('Enlightenment') + ' is of Christian origin&rdquo;',
  ], 'Reworded 2026-12-13 to match the mirror&rsquo;s &ldquo;Benedict says&rdquo; column (was: Christianity is the religion of Reason; One Reform: reason, dignity, religion, society; When the church becomes closed to Reason, Reason finds a way; We must become open to all that is truly rational). Quotation marks only on Benedict&rsquo;s own words (Subiaco, pp. 333&ndash;34). Earlier: merged (Micah, 2026-12-12: &ldquo;realizing that &lsquo;unity dignity and reason&rsquo; is the same point as One Reform&rdquo;; he chose &ldquo;One Reform: reason, dignity, religion, society&rdquo;, [ai] wording offered as option B). Micah&rsquo;s points, verbatim (2026-12-12; revised the same day: &ldquo;new point 1: Christianity is the religion of Reason&rdquo;; &ldquo;One Reform: reason, religion, society&rdquo;). His first wording of One Reform: &ldquo;Equal Dignity calls for reform of all society, including freedom of religion, separation of church and state&rdquo;. The eyebrow is [ai] wording; its title &ldquo;In summary&rdquo; was dropped (Micah, 2026-12-13).'))

# Micah, 2026-12-13: "Build the mirror": the Churches of Christ arc and the Benedict arc, pair by pair (wording [ai], from the reply Micah accepted)
def MIRROR(pairs, note):
    cite = '<div style="font-family:\'IM Fell English SC\',Georgia,serif;font-size:.5em;letter-spacing:.08em;color:var(--bone-dim);margin-top:.35em">%s</div>'
    head = ('<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:6vw;width:min(90vw,1700px);margin:0 auto 2.6vmin;'
            'font-family:\'IM Fell English SC\',Georgia,serif;font-size:clamp(18px,3.4vmin,44px);letter-spacing:.12em;color:var(--gold);text-align:center">'
            '<div style="border-bottom:1px solid rgba(201,162,74,.5);padding-bottom:.4em">We said</div>'
            '<div style="border-bottom:1px solid rgba(201,162,74,.5);padding-bottom:.4em">Benedict says</div></div>')
    rows = ''.join(
        '<div class=frag style="display:grid;grid-template-columns:1fr 1fr;column-gap:6vw;width:min(90vw,1700px);margin:0 auto 3vmin;'
        'font-family:\'IM Fell English\',Georgia,serif;font-size:clamp(22px,4.8vmin,64px);line-height:1.15;color:var(--bone);text-align:center;align-items:start">'
        '<div>%s%s</div><div>%s%s</div></div>' % (l, cite % lc, r, cite % rc) for l, lc, r, rc in pairs)
    return ('<section class="slide" data-a=mirror><div class=eyebrow>The mirror</div>%s%s<aside class=notes>%s</aside></section>' % (head, rows, note))
_MIRROR = MIRROR([
    ('Nature reveals God', 'Dicus',
     'Christianity is the religion of the ' + G('Logos'), 'Subiaco'),
    ('Science against ' + G('atheism'), 'Campbell &middot; Garfield',
     'Close the church to reason, and reason ' + G('finds a way'), 'Subiaco'),
    ('No creed: ' + G('open') + ' to discovery', 'No &ldquo;six days&rdquo; clause',
     '&ldquo;' + G('open') + ' to all that is truly rational&rdquo;', 'Subiaco, p. 334'),
    ('Children of the ' + G('Enlightenment') + '?', 'The usual charge',
     '&ldquo;the ' + G('Enlightenment') + ' is of Christian origin&rdquo;', 'Subiaco, p. 333'),
  ], '&bull; One click per pair. Each pair shares a word: Logos/God, atheism/finds a way, open, Enlightenment.<br>'
     '&bull; The hinge of pair 2: Campbell, 1829, &ldquo;But for it Deism, Atheism, and Scepticism would have found no resting place amongst us&rdquo; (Owen debate II, p. 108; side paths off 34 and 60). Campbell already said Benedict&rsquo;s point: a church that shuts out reason drives reason into unbelief.<br>'
     '&bull; Pair 4, said aloud: they call us children of the Enlightenment; Benedict says the Enlightenment is a child of the church.<br>'
     '&bull; Next: One Reform, where the two arcs meet.<br>'
     '&bull; Quotation marks only on Benedict&rsquo;s own words (slides 61 and 57); the other cells summarize slides 53 and 60 and the Churches of Christ arc. Wording [ai] (2026-12-13).')
A(_MIRROR)

# ---------- 6. PROTESTANTS USED TO BELIEVE THIS ----------
# Micah, 2026-12-13: "the One Reform thesis moves from this list [slide 63] into a separate slide before 'Not an accident'"
# Micah, 2026-12-13: "I actually like it with a faded mirror behind it": the whole mirror (all four pairs), faded, behind the card
def FADED(section, opacity=.16):   # a slide's body as a faded backdrop: its notes, anchors and build-ins removed
    body = re.sub(r'<aside.*?</aside>', '', section, flags=re.S)
    body = body[body.index('>') + 1:body.rindex('</section>')].replace('class=frag ', '')
    body = re.sub(r'<div class=eyebrow>.*?</div>', '', body)   # its label off: the faded copy is only the backdrop
    return ('<div aria-hidden=true style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;'
            'opacity:%s;pointer-events:none">%s</div>' % (opacity, body))
A('<section class="slide breath">' + FADED(_MIRROR)
  + '<h2 style="max-width:none;position:relative;z-index:1;text-shadow:0 0 30px #100d0a,0 0 12px #100d0a">One Reform:<br>' + G('reason, dignity, religion, society.') + '</h2>'
  + '<aside class=notes>Micah&rsquo;s words (2026-12-12; on the Benedict summary until 2026-12-13). Where the two arcs of the mirror meet: the mirror stays behind it, faded (Micah, 2026-12-13). His first wording: &ldquo;Equal Dignity calls for reform of all society, including freedom of religion, separation of church and state.&rdquo;</aside></section>')
A(LIST('In 300 years', 'Not an accident', [
    'The scientific revolution', 'Modern republics and democracies', 'The nation-state',
    'Freedom of religion', 'Human rights',
  ], 'Micah: it is no accident these all happened within about 300 years. They did not think it was an accident. They thought it was all part of one thing.'))
# Micah, 2026-12-13: "swap 66 67" (again): the 300-years list now before the timeline
A('<section class="slide" style="padding:0;background:#100d0a"><img src="%s" alt="One Reformation timeline, 1500 to 1800" '
  'style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:contain"><aside class=notes>'
  '&bull; These didn&rsquo;t happen alongside each other by coincidence. They are one reformation.<br>'
  '&bull; Micah, 2026-12-12: the chart ends at 1800; the Freedom and rights lane (Utrecht 1579, Roger Williams 1636, Toleration Act 1689, Bill of Rights 1791) is dropped, and &ldquo;Republics and states&rdquo; is renamed &ldquo;Freedom&rdquo;.<br>'
  '&bull; Simplified (Micah, 2026-12-12): the 95 Theses (1517) and Worms (1521) are one entry, &ldquo;Luther starts the Protestant Reformation&rdquo;; the Virginia Statute (1786), Rights of Man (1789) and First Amendment (1791) are one entry, the Bill of Rights (ratified Dec. 15, 1791 [ai, standard date]).<br>'
  '&bull; Dates checked 2026-12-10 against Britannica and others (note 38). Cautions: the 1517 door posting is &ldquo;according to tradition&rdquo;; the Toleration Act covered dissenting Protestants only; &ldquo;Westphalia: sovereign states&rdquo; is a debated reading.'
  '</aside></section>' % _b64('one-reformation-timeline.png'))
# Micah, 2026-12-13: "swap 66 67", then "swap 67 68" (the timeline and the 300-years list now come before this card)
A(CARD('<span style="font-size:1.8em">' + G('Protestants') + '</span>',
  'Micah: not long ago, Protestants believed what Benedict is saying. (Micah, 2026-12-13: &ldquo;68, just say, big letters: &lsquo;Protestants&rsquo;&rdquo;; was &ldquo;Protestants used to believe this.&rdquo;)', ''))
A(SIDE(Q('From that moment to the present, the march of mind has been onward and upward&hellip; learning awoke from the slumber of centuries; ' + G('science assumed her proper rank') + '&hellip;',
    'Alexander Campbell, opening the Rice debate, 1843 &middot; <i>Millennial Harbinger</i> 1843, pp. 529&ndash;30', 'Campbell to Rice')
  + N('&ldquo;That moment&rdquo; is the Reformation. Same passage: it asserted &ldquo;the rights of man,&mdash;liberty of thought, liberty of speech, and liberty of action.&rdquo;',
      'Rice, his opponent: &ldquo;With regard to the reformation of the sixteenth century and its glorious results, I perfectly agree with my friend.&rdquo; Common ground, not a Campbell quirk (quote bank C33&ndash;C36). Cut if short.'), CAMPBELL))
A(SKY('luther-worms-von-werner-1877.jpg', 'Worms, April 1521',
  'Flashback. Luther before Emperor Charles V and the Diet: his conscience &ldquo;captive to the Word of God.&rdquo; This is the root of the list; then: these are One Reformation.',
  credit='Anton von Werner, <i>Luther at the Diet of Worms</i>, 1877 (public domain)'))

# ---------- 7a. ONE REFORMATION (Micah 2026-12-11: split of old step 8) ----------
A(CARD('These are ' + G('One Reformation.'),
  'Micah: across church, government, education and research, for centuries; not accomplished once for all, but continually advanced. '
  'Coming out of Worms: the root of all of it.', ''))
# Micah, 2026-12-12: "70 moves to after 67 / the luther quote on 68 will move before the Bacon quote on 71, which will move before 73"
A(SECT('The scientists', 'Science saw itself as reformation', '', '[ai] section title wording (Micah, 2026-12-12: &ldquo;For everything after Benedict, put a section title between every real beat, to highlight the point being made&rdquo;).'))
A(SIDE(Q('&ldquo;' + 'the ' + G('Luther') + ' of [astronomy]' + '&rdquo;',
    'Johannes Kepler, of himself &middot; in Harrison, <i>The Bible, Protestantism, and the Rise of Natural Science</i> (1998), p. 106', 'Kepler')
  + N('Kepler&rsquo;s word is &ldquo;astrology&rdquo;; the slide puts [astronomy] in brackets (Micah, 2026-12-12). &ldquo;Astrology&rdquo; then covered what we call astronomy. Harrison: Kepler &ldquo;had actually claimed for himself the designation &lsquo;the Luther of astrology&rsquo;&rdquo; (citing Webster, <i>From Paracelsus to Newton</i>, p. 4). Not yet checked in Kepler&rsquo;s own words.',
      'Same page, Harrison&rsquo;s paraphrase (not a quotation): for the Paracelsian Robert Bostocke, Copernicus and Paracelsus were &ldquo;the Luther and Calvin of natural philosophy.&rdquo; From Micah&rsquo;s Notational notes (2021).'), KEPLER))
A(SIDE(Q('&ldquo;' + 'priests of the most high God, with respect to the book of nature' + '&rdquo;',
    'Johannes Kepler to Herwart, 1598, in Harrison (1998), p. 198', 'Kepler')
  + N('Kepler sees himself as a priest. Also: &ldquo;I wished to be a theologian; for a long time I was troubled, but now see how God is also praised through my work in astronomy&rdquo; (Harrison 2015, p. 111). Cut if short.'), KEPLER))
A(SIDE(Q('&ldquo;' + 'discovering to others the perfections of God displayed in the creatures is ' + G('a more acceptable act of religion, than the burning of sacrifices') + '&rdquo;',
    'Robert Boyle &middot; in Harrison (1998), p. 198', 'Robert Boyle, chemist')
  + N('Boyle (1627&ndash;1691): one of the founders of modern chemistry, a founding fellow of the Royal Society. Same passage: the study of nature is &ldquo;the first act of religion, and equally obliging in all religions.&rdquo; The priest&rsquo;s work is no longer ritual but showing people what God has made: a Protestant priesthood. Swapped onto the main path (Micah, 2026-12-12: &ldquo;swap 70 boyle quote for side 3 boyle quote&rdquo;). Quoted from Harrison, not yet checked in Boyle&rsquo;s <i>Works</i>.'), BOYLE))
A(Q('&ldquo;' + 'The naturall Philosophie of Aristotle doth differ from the trueth of Gods worde&hellip; and is ' + G('iniurious to sounde doctrine.') + '&rdquo;',
    'Robert Bostocke, Paracelsian, 1585 &middot; in Harrison, <i>The Bible, Protestantism, and the Rise of Natural Science</i> (1998), p. 105', 'A reformation of medicine')
  + N('Bostocke, <i>The Difference between the auncient Phisicke&hellip; and the Latter Phisicke</i> (London, 1585), per Harrison&rsquo;s bibliography. Harrison quotes the two halves with his own words between (&ldquo;alleged paracelsian controversialist Robert Bostocke&rdquo;); the ellipsis marks that join.<br>'
      'Same pages (pp. 105&ndash;6), Bostocke on the medicine of his day: like Roman religion, &ldquo;mixed with impurities, and standeth in outward ceremonies and traditions.&rdquo; Harrison&rsquo;s summary (not a quotation): for Bostocke, Copernicus and Paracelsus were the Luther and Calvin of natural philosophy, restoring it to its &ldquo;former puritie.&rdquo;<br>'
      'Harrison, p. 105: the followers of Paracelsus &ldquo;regarded the movement back to the books of scripture and nature as part of a single revival of learning which would overturn the unholy alliance of Aristotle and the Church.&rdquo; Found through Micah&rsquo;s Notational note &ldquo;Scientific Revolution as Reformation&rdquo; (2021).'))
A(LIST('1650s England', 'Reform the universities next', [
    'Thomas Culpeper, 1655: dethrone &ldquo;the pope in philosophy&rdquo;',
    'Samuel Hartlib: the &ldquo;reformation from Antichristianisme&rdquo; is the source of &ldquo;all progressive Reformations&rdquo;',
    'Thomas Hall, 1654: the universities, &ldquo;this last peece of Reformation&rdquo;',
  ], 'All three from Harrison, <i>The Bible, Protestantism, and the Rise of Natural Science</i> (1998), p. 104; the words outside the quotation marks are a short paraphrase of Harrison [ai]. '
     'Culpeper, <i>Morall Discourses and Essayes</i> (1655), p. 63: the reformations in religion and philosophy could only be fully accomplished when &ldquo;the pope in philosophy&rdquo; (Aristotle) was dethroned along with the other Pope. '
     'Hartlib (Milton&rsquo;s friend), petition to Parliament: once religion was set on its true course, the next step was the &ldquo;reformation and advancement of learning&rdquo; (Hartlib Papers XLVIII 17, in Webster, <i>Great Instauration</i>, app. 1). '
     'Hall, Presbyterian, petition to Parliament (<i>Vindiciae literarum</i>, 1654). Harrison, p. 105 (Webster): this talk of general reformation looked forward, to the millennium, as much as back to Luther.'))
A(SIDE(Q('&ldquo;' + 'I esteem the world a temple&hellip; ' + G('if the world be a temple, man sure must be the priest') + '&rdquo;',
    'Robert Boyle &middot; in Harrison (1998), p. 198', 'Robert Boyle')
  + N('Harrison cites Boyle, <i>The Usefulness of Experimental Natural Philosophy</i>. Quoted from Harrison, not yet checked in Boyle&rsquo;s <i>Works</i>.'), BOYLE))
A(SIDE(CARD('Bacon: science as a ' + G('recovery'),
  'Micah&rsquo;s point: Bacon and the Royal Society framed their science as the recovery of Christian thinking over paganism, and Protestants received it that way. '
  'Caution: neither Bacon nor Sprat uses the word &ldquo;pagan&rdquo; in these lines. Bacon says &ldquo;the Greeks&rdquo;; Sprat says the &ldquo;Peripatetick&rdquo; (Aristotelian) opinions. &ldquo;Heathen&rdquo; is our people&rsquo;s word (J. T. Johnson, 1837).', 'Francis Bacon, 1561&ndash;1626'), BACON))
A(SIDE(Q('The sciences which we possess come for the most part from the Greeks&hellip; Now the wisdom of the Greeks was professorial and much given to disputations; a kind of wisdom ' + G('most adverse to the inquisition of truth.'),
    'Bacon, <i>Novum Organum</i> I.71 (Spedding trans.)', 'Against the Greeks')
  + N('He goes on to call Plato, Aristotle, Zeno and Epicurus, the whole class, Sophists.'), BACON))
A(SIDE(Q('natural philosophy is after the word of God at once the surest medicine against superstition, and the most approved nourishment for faith',
    'Bacon, <i>Novum Organum</i> I.89 (Spedding trans.)', 'Science and faith')
  + N('Same aphorism: she is &ldquo;rightly given to religion as her most faithful handmaid, since the one displays the will of God, the other his power.&rdquo; Cut if short.'), BACON))
A(SIDE(Q('that Church adopted, and cherish&rsquo;d, some of the Peripatetick opinions&hellip; and so the Laity being kept blind, were forc&rsquo;d in all things to depend on the Lips of the Roman Clergy.',
    'Thomas Sprat, <i>History of the Royal-Society</i> (1667), pp. 13&ndash;14', 'The Royal Society&rsquo;s historian')
  + N('Sprat&rsquo;s section heading: &ldquo;The Philosophy under the Church of Rome.&rdquo; Aristotle (the Peripatetics) married to Rome; the Reformation and the new science break both. Page images checked 2026-12-11; spelling modernized from the long s (&ldquo;cherifh&rsquo;d, fome&rdquo;).'), SPRAT))
A(SIDE(Q('Our Institution has been denominated &ldquo;Bacon College,&rdquo; in honor of Sir Francis Bacon, that illustrious ' + G('reformer of the Heathen Philosophy,') + ' who contributed so much by means of his &ldquo;Inductive Philosophy&rdquo; to dispel the mystic science of Aristotle and his followers',
    'J. T. Johnson, editor, &ldquo;Bacon College,&rdquo; <i>The Christian</i> (Georgetown, Ky.), 1837, p. 19', 'Why the name')
  + N('The founders&rsquo; own stated reason for the name. Johnson goes on: to wrest from Aristotle&rsquo;s followers &ldquo;the sceptre which, for more than 200 years, they had swayed over the human mind.&rdquo;',
      'Scott, same volume (pp. 30&ndash;31): the founders offered &ldquo;the name of &lsquo;the Father of Experimental Philosophy,&rsquo; as a symbol of the uncorrupted interpretation of nature which they have themselves embraced.&rdquo;',
      'Micah (2026-12-10): these lines show &ldquo;they perceived embracing science as overthrowing paganism.&rdquo; Quote bank E23&ndash;E24.'), JTJOHNSON))
A(SIDE(Q('And thus I conceive that I perform ' + G('the office of a true priest of the sense') + ' (from which all knowledge in nature must be sought, unless men mean to go mad)&hellip;',
    'Francis Bacon, <i>The Great Instauration</i>, &ldquo;The Plan of the Work&rdquo; (Spedding trans.)', 'Bacon: a priest')
  + N('Micah (2026-12-11): priest, not interpretation (&ldquo;interpreter&rdquo; would sound like our facts-versus-interpretations contrast). The cut words: &ldquo;and a not unskillful interpreter of its oracles.&rdquo;',
      'Bacon sees the experimenter as a priest. From Micah&rsquo;s Notational note &ldquo;Scientist as Priest&rdquo; (2021), which also has the Latin <i>Novum Organum</i> version: the senses as &ldquo;sacred high priests of nature.&rdquo;'), BACON))
A(SECT('The reformers', 'They called it the same Reformation', '', '[ai] section title wording (Micah, 2026-12-12: &ldquo;For everything after Benedict, put a section title between every real beat, to highlight the point being made&rdquo;).'))
A(SIDE(Q('&ldquo;' + G('We are now living in the dawn of the future') + ' life&hellip; for we are now again beginning to acquire the knowledge of the creatures&hellip; We can see the creatures properly now, more than was ever possible under the papacy.' + '&rdquo;',  # Micah, 2026-12-13: highlight "We are now living in the dawn of the future"; cut "which we lost at Adam's Fall."
    'Martin Luther, <i>Table Talk</i> (WA TR 1, no. 1160, pp. 573&ndash;74)', 'Luther')
  + N('Luther anticipates the advance of science.', 'Cut at the second ellipsis (Micah, 2026-12-13): &ldquo;which we lost at Adam&rsquo;s Fall.&rdquo;',
      'Wording: Micah&rsquo;s version (2026-12-12: &ldquo;acquire&rdquo; instead of &ldquo;have&rdquo;, &ldquo;which sounds more active. That&rsquo;s the version I have&rdquo;), source of his English not recorded. Checked against the Latin and German, WA TR 1, pp. 573&ndash;74 (page image): Latin &ldquo;cognitionem omnium creaturarum incipimus <i>nancisci</i>&rdquo; (begin to obtain); Aurifaber&rsquo;s German &ldquo;wir fahen an wiederum zu <i>erlangen</i> das Erkenntni&szlig; der Creaturen&rdquo; (begin again to acquire). So &ldquo;acquire&rdquo; is closer to Luther than Harrison&rsquo;s &ldquo;have&rdquo;.',
      'Second sentence: German &ldquo;Itzt sehen wir die Creaturen gar recht an, mehr denn im Papstthum etwan&rdquo; (now we see the creatures quite rightly, more than formerly under the papacy); Latin &ldquo;Introspicimus nunc penitius creaturas quam olim sub papatu&rdquo; (we now look more deeply into the creatures than formerly under the papacy). &ldquo;Ever possible&rdquo; is a little stronger than <i>etwan</i>/<i>olim</i> (formerly).',
      'Harrison&rsquo;s English, <i>The Bible, Protestantism, and the Rise of Natural Science</i> (1998), p. 106 (via Ebeling): &ldquo;&hellip;beginning to have the knowledge of the creatures which we lost at Adam&rsquo;s Fall. Now we observe the creatures rightly, more than popery does.&rdquo;'), LUTHER))
# Bacon introduced: science as the recovery of Christian thinking over pagan philosophy
A(SIDE(Q('&ldquo;' + 'when it pleased God to call the Church of Rome to account&hellip; at one and the same time it was ordained by the Divine Providence that there should attend withal ' + G('a renovation and new spring of all other knowledges') + '&rdquo;',
    'Francis Bacon, <i>The Advancement of Learning</i> (1605), book I &middot; <i>Works</i>, ed. Spedding, vol. 3 (1857), p. 300', 'Bacon, 1605')
  + N('Checked against the Spedding text in the Library (bacon1857works). Before the quotation: &ldquo;in the age of ourselves and our fathers,&rdquo;. Cut at the ellipsis: &ldquo;for their degenerate manners and ceremonies, and sundry doctrines obnoxious and framed to uphold the same abuses;&rdquo;.<br>'
      'Harrison (1998), p. 103 quotes it (as &ldquo;a renovation and a new spring&rdquo;) and adds: the corruption of religion came from forsaking scripture, the corruption of natural philosophy from forsaking nature; Bacon, <i>The Interpretation of Nature</i>: searchers were &ldquo;ever inclined to leave the oracles of God&rsquo;s word&rdquo;, and &ldquo;in the inquisition of nature they have ever left the oracles of God&rsquo;s works&rdquo; (Harrison, p. 104).'), BACON))
A(SIDE(Q('&ldquo;&hellip;' + 'a Luther had been required in regard to the first; a Bacon was now required in regard to the last; and men were to be recalled ' + G('to the works of God') + ' as they had been recalled ' + G('to the words of God') + ' by the other' + '&rdquo;',  # Micah, 2026-12-13: in quotes, led in with an ellipsis
    'Walter Scott, &ldquo;The State-System,&rdquo; address as president of Bacon College &middot; <i>The Christian</i> (Georgetown, Ky.), Feb.&ndash;Mar. 1837, p. 29', 'How Protestants received it')
  + N('Cut at the start (Micah, 2026-12-13): &ldquo;If, therefore,&rdquo;. ', 'Cut (Micah, 2026-12-12): &ldquo;by the one,&rdquo; after &ldquo;to the works of God&rdquo;.', 'The sentence before: &ldquo;It was in science as it was in religion, the ministers of nature, like the ministers of revelation, had lost the key of knowledge.&rdquo;',
      'Scott&rsquo;s ordinals are loose (read literally they reverse); quote it whole and let &ldquo;works of God / words of God&rdquo; carry it. Same page: Luther and others &ldquo;had poured merited contempt upon the entitities and quidities&mdash;the verbiage of the Aristotelian philosophy.&rdquo;',
      'Source: SCRL retyped edition, archive.org scrl-christian-georgetown-ky-vol-1-1837 (quote bank E22).'), WSCOTT))
A(SIDE(Q('They both may lay equal claim to the word ' + G('Reformation') + '; the one having compass&rsquo;d it in Religion, the other purposing it in [Science].',  # Micah, 2026-12-13: replace philosophy with [Science]
    'Sprat, <i>History of the Royal-Society</i> (1667), p. 371', 'Church and Society')
  + N('The Royal Society&rsquo;s own historian on our side. Page inferred from running heads.', 'Sprat wrote &ldquo;Philosophy&rdquo; (natural philosophy, what we call science); bracketed as [Science] (Micah, 2026-12-13).'), SPRAT))

# ---------- 7b. THE REFORM CONTINUES ----------
# (Micah 2026-12-11: "The reform was ongoing, and we understood it as ongoing, and needing to be continued in our time by us.")
A(SECT('One Reformation', 'The reform continues', '', 'Micah (2026-12-11): the reform was ongoing, and we understood it as ongoing, and needing to be continued in our time by us.'))
A(Q('God is decreeing to begin some new and great period in his Church, ' + G('ev&rsquo;n to the reforming of Reformation it self'),
    'John Milton, <i>Areopagitica</i> (1644)', 'Protestants knew it')
  + N('Checked against the Dartmouth Milton Reading Room text (Luxon, ed.).',
      'The Catholic echo: Ratzinger, &ldquo;Ecclesia semper reformanda, the church is always needful of reform&rdquo; (<i>The Essential Pope Benedict XVI</i>, 2008).'))
A(SIDE(Q('at his death there was no Joshua to lead the people, who rallied under the banners of the Bible, ' + G('out of the wilderness in which Luther died.'),
    'Alexander Campbell, <i>The Christian System</i>, Preface (London ed., 1843), p. ii', 'Campbell')
  + N('Next: &ldquo;the spirit of reformation gradually forsook the Protestant church.&rdquo;',
      '[ai] Checked against the vault OCR (Google Books scan, London 1843); the page number is inferred from the preface&rsquo;s running heads.'), CAMPBELL))
A(SIDE(Q('Reformation, however, became the order of the day&hellip; It was a revolution, and ' + G('revolutions seldom move backward.'),
    'Alexander Campbell, <i>The Christian System</i>, Preface (London ed., 1843), p. ii', 'Campbell')
  + N('He then traces it on: Calvin, Arminius, Fox, the Church of England, the Kirk, &ldquo;every few years&rdquo; a new &ldquo;dissension and reformation&rdquo;, until &ldquo;within the present generation&rdquo; the attempt &ldquo;to restore primitive Christianity&rdquo; (p. iv).',
      'Same page iv: &ldquo;Tired of new creeds and new parties in religion, and of the numerous abortive efforts to reform the reformation.&rdquo;'), CAMPBELL))
A(CARD('&ldquo;as pleaded in<br>' + G('the current Reformation') + '&rdquo;',
  'The full title: <i>The Christian System, in reference to the union of Christians, and a restoration of primitive Christianity, as pleaded in the current Reformation</i>. Campbell names his own movement a reformation still under way.', 'Campbell&rsquo;s title page'))
A(SIDE(Q('the divine plan has been, by ' + G('successive and progressive reformations,') + ' to restore his people ultimately to the purity and integrity of Primitive Christianity; and that the highest claim which any past reformation can sustain, is to have contributed ' + G('partially and imperfectly') + ' to this grand result',
    'I. E. [Isaac Errett], &ldquo;A Plea for Reformation&rdquo; No. 3, <i>Millennial Harbinger</i> 1861, p. 132', 'Successive and progressive')
  + N('Page image checked 2026-12-11. Every past reformation, ours included, is partial: the work is handed on.', 'Haynes, <i>History of the Disciples in Illinois</i> (1915), pp. 15&ndash;16, of Wycliffe through Luther, Calvin, Robinson and Wesley: &ldquo;Severally and successively they led the generations to higher planes of Christian truth and life.&rdquo;'), ERRETT))
A(SIDE(Q('carrying out the true Protestant principle to its legitimate issue',
    'A. C., &ldquo;Address to Non-Subscribers,&rdquo; <i>Millennial Harbinger</i> 1837, p. 48', 'The Protestant principle')
  + N('Campbell, 1837 (p. 250): &ldquo;A farther reformation is needed, or, at least, a carrying fully out of the Protestant principles to the legitimate issue.&rdquo;',
      'Campbell, 1856, on Rice: &ldquo;We, indeed, carry the Protestant principle out, while Mr. Rice does not and dare not.&rdquo;'), CAMPBELL))
A(Q('Since the days of Bacon our scientific men have adopted the practical and truly scientific mode&hellip; We plead for the same principle in the contemplation of religious truth.',
    'Unsigned, &ldquo;Speculation in Religion,&rdquo; <i>Christian Baptist</i> IV (June 4, 1827), p. 218', 'They knew it')
  + N('Say &ldquo;the <i>Christian Baptist</i>&rdquo; unless authorship is confirmed.'))
A(CARD('The reform was ongoing,<br>' + G('and ours to continue in our time.'),
  'Micah (2026-12-11): the reform was ongoing, and we understood it as ongoing, and needing to be continued in our time by us.', ''))

# ---------- 7c. BACONIAN SCIENCE WAS A REFORM OF COMMUNITY ----------
A(SECT('What Bacon brought', 'A reform of community before a reform of beliefs', '', 'Micah, 2026-12-11 outline. Title changed from &ldquo;A reform of community, not of beliefs&rdquo; (Micah, 2026-12-12).'))
# Micah, 2026-12-13: "move 83 before 81" (humility first)
A(SIDE(Q('the entrance into&hellip; the sciences, being not much other than the entrance into the kingdom of heaven, whereinto none may enter except ' + G('as a little child.'),
    'Bacon, <i>Novum Organum</i> I.68', 'Bacon: humility')
  + N('Matt. 18:3. The scientist enters the way the disciple enters.', 'Shortened at Micah&rsquo;s request; the full text: &ldquo;the entrance into the kingdom of man, founded on the sciences, being not much other than the entrance into the kingdom of heaven&rdquo;.'), BACON))
A(SIDE(Q('places all wits and understandings ' + G('nearly on a level.'),
    'Francis Bacon, <i>Novum Organum</i> I.61 (Spedding trans.)', 'Bacon: equal dignity')
  + N('Bacon&rsquo;s claim is about method: the work no longer depends on one great mind. Equality as participants in a common work.',
      'Also I.122: &ldquo;my way of discovering sciences goes far to level men&rsquo;s wits.&rdquo;'), BACON))
A(SIDE(Q('for the benefit and use of life; and that they perfect and ' + G('govern it in charity.'),
    'Bacon, <i>The Great Instauration</i>, Preface (Spedding, p. 21)', 'Bacon: love')
  + N('Next sentence: &ldquo;of charity there can be no excess.&rdquo;'), BACON))
HIDE(SIDE(Q('they have freely admitted Men of different Religions, Countries, and Professions of Life',
    'Thomas Sprat, <i>History of the Royal-Society</i> (1667), p. 63', 'The Royal Society')
  + N('Founded 1660; Boyle a founding fellow; Newton its president 1703&ndash;27.',
      'Say &ldquo;one of the oldest scientific societies in the world, still meeting today&rdquo; or &ldquo;which calls itself the oldest scientific academy in continuous existence&rdquo; (royalsociety.org). Not &ldquo;longest-running&rdquo;: the Leopoldina (1652) is older.',
      'Sprat also: they escaped &ldquo;the prejudices that use to arise from Authority, from unequality of Persons&rdquo; (p. 92).'), SPRAT))
A(CARD('We order the community<br>' + G('before we order the knowledge.'),
  'Micah&rsquo;s thesis (2026-12-10). The breakthrough was a new way of standing toward each other before it was a new theory.', 'What Bacon teaches'))

# ---------- 8. OUR REFORM WAS A REFORM OF COMMUNITY ----------
A(SECT('Our reform', 'Precisely what our movement was seeking', '', 'Title: Micah, 2026-12-12: &ldquo;we argued this is precisely what Campbell and our movement were seeking&rdquo;. The hinge of the chapter. Title changed from &ldquo;not of beliefs&rdquo; to &ldquo;before&rdquo; (Micah, 2026-12-12: &ldquo;Fix this to before across the board&rdquo;).'))
A(SIDE(Q('&ldquo;' + 'One of the two great Reformers ' + G('attacked the <i>practices,</i>') + ' and the other the <i>opinions</i> of the earlier part of the sixteenth century. The former was by far the most useful reformer. He gave the deadliest blow to the Beast. The other, intent on making men think right, only made converts from among the converted.' + '&rdquo;',
    'Alexander Campbell, <i>Millennial Harbinger</i> 1, no. 1 (January 1830), pp. 6&ndash;7', 'Luther and Calvin')
  + N('Cut (Micah, 2026-12-12): &ldquo;and puissant&rdquo; after &ldquo;the most useful&rdquo;; Campbell wrote &ldquo;the most useful and puissant reformer.&rdquo;', 'The next sentence names them: &ldquo;As Luther excelled Calvin, so did Wesley excel the Erskines.&rdquo; Luther attacked the practices; Calvin, the opinions. The italics are Campbell&rsquo;s.',
      'Text checked against the site transcription of the issue (vault, 91 Extracted Text); pages from the OCR running heads; the page image was not checked.',
      '[ai] Campbell frames it as practice versus opinions. Reading it as a reordering of relationships is Micah&rsquo;s interpretation (Micah, 2026-12-12: &ldquo;Campbell on Luther vs Calvin. How our movement was about the right ordering of relationships before beliefs.&rdquo;)'), CAMPBELL))
A(SIDE(Q('the grand design and native tendency of our holy religion [is] to reconcile and unite men ' + G('to God, and to each other,') + ' in truth and love.',
    'Thomas Campbell, <i>Declaration and Address</i> (1809)', 'Declaration and Address')
  + N('Exact text: &ldquo;That it is the grand design and native tendency of our holy religion to reconcile and unite men to God, and to each other, in truth and love.&rdquo; The bracketed [is] is ours; drop it and show the exact line if preferred.'), TCAMPBELL))
HIDE(SIDE(Q('That the Church of Christ upon earth is essentially, intentionally, and constitutionally ' + G('one'),
    '<i>Declaration and Address</i>, Proposition 1', 'Declaration and Address') + N('Before any doctrine: what the church is.'), TCAMPBELL))
HIDE(SIDE(Q('should consider each other as the precious saints of God, should ' + G('love each other as brethren,') + ' children of the same family and Father, temples of the same Spirit, members of the same body',
    '<i>Declaration and Address</i>, Proposition 9', 'Declaration and Address') + N('The relationships themselves.'), TCAMPBELL))
HIDE(SIDE(Q('not formally binding upon the consciences of Christians farther than they perceive the connection, and evidently see that they are so',
    '<i>Declaration and Address</i>, Proposition 6, of inferences', 'Declaration and Address')
  + N('Opinions demoted. (The grammar is Campbell&rsquo;s: &ldquo;are they not formally binding&hellip;&rdquo;)'), TCAMPBELL))
A(CARD('Before a reform of beliefs,<br>rightly ordering the people of God:<br>' + G('to each other, to Christ, to God&rsquo;s future.'),
  'Micah (2026-12-10): unlike many reformations, theirs was not focused on correcting specific beliefs, but on rightly ordering the people of God in relationship to each other, and to Christ, and to God&rsquo;s future, and allowing advancement in knowledge to proceed from that. '
  '[ai] Contrast: Augsburg (1530) and Westminster (1646) fixed beliefs in confessions. Wording changed from &ldquo;Not a reform of beliefs, but&rdquo; (Micah, 2026-12-12: &ldquo;Fix this to before across the board&rdquo;).', ''))
# Micah, 2026-12-12: "What science did was reform towards the equal dignity of all. This is the priesthood move in our reform." (replaces the [ai] evidence/table parallel, which "doesn't work")
A(CARD('Science reformed toward ' + G('the equal dignity of all.') + '<br>Our reform made the same move:<br>' + G('the priesthood of all believers.'),
  'Micah (2026-12-12): &ldquo;Scientists reformed their community around&hellip;what? Evidence isn&rsquo;t a parallel to communion. I think the parallels don&rsquo;t work. What science did was reform towards the equal dignity of all. This is the priesthood move in our reform.&rdquo; [ai] slide wording from his words. '
  'Bacon earlier: &ldquo;places all wits and understandings nearly on a level&rdquo; (slide 77). Garrison 1891 counts among the movement&rsquo;s contributions &ldquo;the common priesthood of all Christians and the absolute equality of all believers in rights, privileges and spiritual prerogatives&rdquo; (item 14, p. 454).', 'The priesthood'))
A(SIDE(Q('that Protestant principle which, striking down priestly tyranny, and recognizing ' + G('the dignity of human nature,') + ' gives the Bible to the people as the common property of all.',
    'I. E. [Isaac Errett], &ldquo;A Plea for Reformation&rdquo; No. 8, <i>Millennial Harbinger</i> 1861, p. 495', 'The Protestant principle')
  + N('Page image checked 2026-12-10. The surrounding article is a sectarian Protestant-vs-Catholic comparison; quote the sentence, not the argument.'), ERRETT))
HIDE(CARD('&ldquo;Who said so?&rdquo;<br>' + G('&ldquo;Is it so?&rdquo;'),
  'Acts 17:11, the Bereans searched the scriptures &ldquo;whether those things were so.&rdquo; The table is also the future: the chain of ideas begins &ldquo;The table is eschatological.&rdquo;', ''))

# ---------- 9. ON THE GROUND (Micah 2026-12-11: placement undecided) ----------
A(SIDE(Q('the Bible itself was regarded as enshrouded in an impenetrable mystery, save to the elect few whose duty it was to expound it.',
    'J. H. Garrison, <i>The Old Faith Restated</i> (1891), p. 441', 'Before')
  + N('Micah: &ldquo;It&rsquo;s spiritual.&rdquo; Equal dignity in a person&rsquo;s own hands. (Page from OCR running heads.)'), GARRISON))
A(LIST('In their own words', 'The Bible in their hands', [
    '&ldquo;then it was I leaped out of darkness&rdquo; <span style="color:var(--bone-dim);font-size:.6em">&mdash; J. R. M., Mississippi, 1834</span>',
    '&ldquo;It seems like a new book.&rdquo; <span style="color:var(--bone-dim);font-size:.6em">&mdash; Mrs. William Smith, Indiana, 1847</span>',
    '&ldquo;I have no education&hellip; I am a free man, and have a right to read any work I choose.&rdquo; <span style="color:var(--bone-dim);font-size:.6em">&mdash; H. O. Smith, 1853</span>',
  ], 'MH 1834, p. 186; MH 1848, p. 119; MH 1854, pp. 618&ndash;20 (note 26; page images read 2026-12-08). The third line joins two sentences on p. 620 with an ellipsis.'))
HIDE(CARD('&ldquo;My sheep ' + G('know my voice.&rdquo;'), 'John 10:27. Micah&rsquo;s link.', ''))
HIDE(SIDE(Q('&ldquo;' + 'It was and is the merit of the Enlightenment to have again proposed these ' + G('original values of Christianity') + ' and of having given back to reason its own voice.' + '&rdquo;',
    'Ratzinger, Subiaco &middot; <i>Essential Pope Benedict XVI</i>, p. 333', 'A child of the Enlightenment?')
  + N('The callback to &ldquo;What we usually hear&rdquo; (the Encyclopedia, p. 55). Micah, 2026-12-12: &ldquo;do the callback. Don&rsquo;t say lineage not insult; say the Benedict line about proposing the original values of christianity back to itself.&rdquo;',
      'Same sentence as the earlier Benedict slide (&ldquo;The embarrassing admission&rdquo;), here whole. Checked against the Library text (ratzinger2008essential).'), BENEDICT))

A(SECT('The reform continues', 'The Reformation was never finished', '', '[ai] section title wording (Micah, 2026-12-12: &ldquo;For everything after Benedict, put a section title between every real beat, to highlight the point being made&rdquo;).'))
# Micah, 2026-12-13: "move the robinson slide to the beginning of that section"
# Micah, 2026-12-13: "can we find a picture of John Robinson?"
A(SIDE(Q('I am verily persuaded &mdash; I am very confident &mdash; that ' + G('the Lord has more truth to break forth out of his Holy Word.') + ' For my part I cannot sufficiently bewail the condition of the reformed churches, who are come to a period in religion, and will go at present no farther than the instruments of their reformation.',
    'John Robinson, farewell to the Pilgrims, Leiden, July 1620 &middot; as printed in the <i>Christian-Evangelist</i>, July 5, 1900, p. 833', 'Protestants knew it')
  + N('Robinson goes on: &ldquo;The Lutheran cannot be drawn to go beyond what Luther saw&hellip; the Calvinists, you see, stick fast where they were left by that great man of God, who yet saw not all things.&rdquo;',
      'Our own paper printed it earlier too: <i>Millennial Harbinger</i> 1846, pp. 277&ndash;78, sent to Campbell by A. S. Hayden (Euclid, Ohio, Dec. 22, 1845), quoting Cotton Mather, <i>Magnalia</i>, pp. 59&ndash;60. That wording: &ldquo;I am verily persuaded, I am very confident, that the Lord has more truth yet to break forth out of his holy word.&rdquo; The next three slides quote it.',
      'Our own paper printed it for the Fourth of July, 1900, and asked: &ldquo;Have WE all truth? Is there more truth to be found?&rdquo;',
      '[ai] Robinson&rsquo;s words survive only as reported, first by Edward Winslow, <i>Hypocrisie Unmasked</i> (1646); this wording is the later, smoothed version. Checked against the vault OCR of the 1900 issue; Winslow not checked. Page 833 inferred from the next page&rsquo;s number.',
      'The 1909 Centennial Convention (Proceedings, p. 516): &ldquo;Truth is a flowing stream. There is more truth yet to break out of this Word.&rdquo;',
      'Picture: no portrait of Robinson from life exists. This is Robert W. Weir&rsquo;s imagined Robinson, praying, in <i>Embarkation of the Pilgrims</i> (Brooklyn Museum version, 1857; the large version is in the U.S. Capitol Rotunda). Say &ldquo;as an American painter imagined him.&rdquo;'), ROBINSON))
# Micah, 2026-12-13: "add more Robinson quote after 92" (from the fuller text our own paper printed, MH 1846)
A(SIDE(Q('The Lutherans cannot be drawn to go beyond what Luther saw&hellip; and the Calvinists, you see, ' + G('stick fast where they were left by that great man of God, who yet saw not all things.'),
    'John Robinson, farewell to the Pilgrims, Leiden, 1620 &middot; as printed in the <i>Millennial Harbinger</i> 1846, p. 277', 'Robinson')
  + N('The ellipsis drops: &ldquo;whatever part of his will our good God has revealed to Calvin, they will rather die than embrace it:&rdquo;.', 'Sent to Campbell by A. S. Hayden, Euclid, Ohio, Dec. 22, 1845, the anniversary of the landing (&ldquo;Landing of the Pilgrims,&rdquo; <i>MH</i> 1846, pp. 276&ndash;78), quoting Cotton Mather, <i>Magnalia</i>, pp. 59&ndash;60. Hayden: &ldquo;Let it resound throughout New England.&rdquo; He closes: &ldquo;Dear brother, let us not come to a &lsquo;period in religion;&rsquo; let us follow on to know the Lord, and the whole truth as it is in Jesus.&rdquo; ''[ai] Hayden became the first principal of the Western Reserve Eclectic Institute (Hiram), Garfield&rsquo;s school. Checked against the vault OCR of <i>MH</i> 1846 (OCR slips corrected: &ldquo;Jamented&rdquo;, &ldquo;counsel]&rdquo;, &ldquo;te&rdquo;, &ldquo;receive its&rdquo;); page image not yet viewed.'), ROBINSON))
A(SIDE(Q('though they were burning and shining lights in their times, yet they penetrated not into the whole counsel of God; but were they now living, would be ' + G('as willing to embrace farther light') + ' as that which they first received.',
    'John Robinson, farewell to the Pilgrims, Leiden, 1620 &middot; as printed in the <i>Millennial Harbinger</i> 1846, p. 277', 'Robinson')
  + N('Luther and Calvin, &ldquo;burning and shining lights&rdquo; (John 5:35, of John the Baptist).', 'Same source as the slide before.'), ROBINSON))
A(SIDE(Q('for it is not possible the Christian world should come so lately out of antichristian darkness, and that ' + G('perfection of knowledge should break forth at once.'),
    'John Robinson, farewell to the Pilgrims, Leiden, 1620 &middot; as printed in the <i>Millennial Harbinger</i> 1846, p. 278', 'Robinson')
  + N('Just before: &ldquo;take heed what you receive as truth. Examine it, consider it, and compare it with the scriptures of truth, before you receive it.&rdquo;', 'Then: &ldquo;study union with them in all things wherein you can have it without sin.&rdquo; Same source as the slides before.'), ROBINSON))
A(SIDE(Q('A farther reformation is needed, or, at least, ' + G('a carrying fully out of the Protestant principles to the legitimate issue,') + ' as is confessed by all intelligent and pious Protestants. For that effort we plead',
    'A. C., &ldquo;Aspects of Romanism,&rdquo; <i>Millennial Harbinger</i> 1837, p. 250', 'A farther reformation')
  + N('[ai] Checked against the vault OCR of MH 1837 (OCR slips only: &ldquo;atleast&rdquo;, &ldquo;carrytne&rdquo;, &ldquo;levitimate&rdquo;); page image not yet viewed.'), CAMPBELL))
HIDE(SIDE(Q('But the revolution had gone too far to be stopped. Men soon outgrew their creed&hellip; and with the growth of mind, ' + G('reformation succeeded reformation; nor has the work yet ceased.'),  # dropped, Micah 2026-12-13 ("drop 94")
    'I. E. [Isaac Errett], &ldquo;A Plea for Reformation&rdquo; No. 3, <i>Millennial Harbinger</i> 1861, p. 132', 'Reformation succeeded reformation')
  + N('Page image checked 2026-12-11 (archive.org millennialharbinger1861, n138). Exact; the ellipsis drops &ldquo;and a new creed and a new party necessarily succeeded;&rdquo;.',
      'Same page: the Calvinists, Anglicans, Nonconformists, Baptists, Quakers, Methodists: &ldquo;We recognize a need for all of them, and a good work which every one has in turn accomplished.&rdquo;'), ERRETT))
A(SIDE(Q('In its efforts to free the human mind and conscience from the fetters forged by past generations, thereby making possible what God evidently intends, ' + G('perpetual progress in the knowledge of our Lord Jesus Christ') + ' and of his wonderful revelation.',
    'J. H. Garrison, <i>The Old Faith Restated</i> (1891), p. 453', 'Garrison, 1891')
  + N('Fuller form (Micah, 2026-12-12). Item 7 of Garrison&rsquo;s list, &ldquo;What This Reformation Has Contributed to Religious Thought&rdquo;: &ldquo;In what respects has this reformatory movement contributed to the progress of religious thought&hellip;?&rdquo; (pp. 452&ndash;53). Checked against the vault transcription proofread against the page images.', 'Garrison: the movement must keep investigating &ldquo;or it must cease to be a movement and become only a monument&rdquo; (pp. 455&ndash;56). &ldquo;We help it by facing the future, not the past&rdquo; (p. 455).'), GARRISON))
# ---------- 12. IT POINTS FORWARD ----------
# Micah, 2026-12-12: "the last turn, before the nice wrap-up with Glover, is that someone will carry on this reformation if we do not. It's the point that the pope highlights, it's the point from the author in 1891 reflecting on our movement."
# Micah, 2026-12-12: "We need a bit more from Garrison, on how he sees our movement as having been raised up by God to carry on this reformation"
HIDE(SECT('Raised up', 'God raised us up to carry it on', '', '[ai] section title wording (Micah, 2026-12-12: &ldquo;For everything after Benedict, put a section title between every real beat, to highlight the point being made&rdquo;).'))  # dropped, Micah 2026-12-13
A(SIDE(Q('It was but carrying out to its legitimate results the Protestant battle-cry of the 16th century&hellip; The time was ripe for such a movement. The world needed it&hellip; ' + G('God&rsquo;s providence had opened up the way and raised up the men for it') + ' and it must needs be.',
    'J. H. Garrison, <i>The Old Faith Restated</i> (1891), p. 423', 'Raised up')
  + N('The battle-cry: &ldquo;The Bible and the Bible alone is the religion of Protestants.&rdquo; First cut: that quotation. Second cut: &ldquo;a growing sense of the evil of a divided church demanded it.&rdquo; The page before: the movement&rsquo;s &ldquo;providential character&rdquo; stands despite its mistakes (p. 422). Checked against the vault transcription proofread against the page images (91 Extracted Text, Manifesto Evidence, garrison-1891).'), GARRISON))
A(SIDE(Q('<i>We</i> may, indeed, fail through faithlessness to these truths which it has been our mission to emphasize, but if so, and in <i>any</i> event, ' + G('God will raise up others who will carry on this work of reformation') + ' until there is a purified and united church in the world.',
    'J. H. Garrison, <i>The Old Faith Restated</i> (1891), p. 455', 'If we do not')
  + N('Fuller form (Micah, 2026-12-12). The sentence before: &ldquo;This is not saying that the success of the gospel depends on <i>our</i> advocacy of these principles, but only that the principles themselves are so vital, so fundamental, that they cannot fail if Christianity succeeds.&rdquo; Checked against the vault transcription proofread against the page images (91 Extracted Text, Manifesto Evidence, garrison-1891).'), GARRISON))
A(SIDE(Q('We help it by ' + G('recognizing for what purpose God has raised us up,') + ' and by discerning the times in which we live. ' + G('We help it by facing the future, not the past.'),  # Micah 2026-12-13: highlight
    'J. H. Garrison, <i>The Old Faith Restated</i> (1891), p. 455', 'Why we were raised up')
  + N('&ldquo;It&rdquo; is &ldquo;such a glorious consummation&rdquo;: a purified and united church (the sentence before: &ldquo;It is ours to help or to hinder such a glorious consummation&rdquo;). He goes on: we hinder it &ldquo;by failing to see that what has been accomplished is only the beginning of the Reformation which the church needs,&rdquo; and the movement must keep investigating &ldquo;or it must cease to be a <i>movement</i> and become only a <i>monument</i>&rdquo; (pp. 455&ndash;56). Checked against the vault transcription proofread against the page images (91 Extracted Text, Manifesto Evidence, garrison-1891).'), GARRISON))
A(CARD('Someone will carry on this reformation<br>' + G('if we do not.'),
  'Micah&rsquo;s words (2026-12-12). The pope&rsquo;s point: when the church becomes closed to reason, reason finds another voice. Garrison&rsquo;s, in 1891, just before (order swapped, Micah, 2026-12-12).', ''))

A(SECT('The future', 'Do we still have this spirit?', '', 'Micah&rsquo;s words (2026-12-13): &ldquo;This section could be, Do we still have this spirit? It could lead in with the Freed Hardeman photo, then a thing about the ACU nuclear reactor, then Glover.&rdquo; Earlier [ai] title: &ldquo;Science is part of our mission, and our future&rdquo;.'))
# Micah, 2026-12-12: moved here from after the space images, to the forward ending. Then after the "if we do not" card, just before Glover (Micah, 2026-12-12: "move 86, after 90").
A(FULLBG(Q('We must prepare for a new future.',
    'Freed-Hardeman College catalogue, July 1919, p. 24', 'Freed-Hardeman, 1919')
  + N('Same catalogue: &ldquo;&lsquo;The War&rsquo; is over. We are entering the &lsquo;Reconstruction.&rsquo;&rdquo;',
      'Later catalogues, &ldquo;Atmosphere of Optimism&rdquo;: &ldquo;They go out believing there is no height to which they may not climb&rdquo; (1920&ndash;21, p. 22). The student paper was <i>The Sky-Rocket</i> (1924).',
      'Background: students before the college building, frontispiece of this same 1919&ndash;20 catalogue (<i>Bulletin</i> vol. I no. 1). Scan: FHU Archives, https://fhu.edu/wp-content/uploads/fhc-1919-20.pdf (accessed 2026-12-11).'), 'fhc-1919-building.jpg'))

# ---------- 12b. ABILENE CHRISTIAN'S REACTOR (Micah, 2026-12-13: "then a thing about the ACU nuclear reactor, then Glover") ----------
# Micah, 2026-12-13: sent CT's post image (screenshot of the Christianity Today Facebook post, Dec. 2026)
A(CARD('<i>Christianity Today</i>, December 10, 2026:<br>' + G('&ldquo;As Data Centers Strain the Grid, a Christian College Builds a Nuclear Reactor&rdquo;'),
  'Public copy: the article&rsquo;s image is not shown here (&copy; <i>Christianity Today</i>). Adam MacInnis, Dec. 10, 2026.', '', ';font-size:5.6vmin;line-height:1.25') if PUBLIC else
  '<section class="slide" style="padding:0;background:#100d0a"><img src="%s" alt="Christianity Today: As data centers strain the grid, a Christian college builds a nuclear reactor" '
  'style="position:absolute;inset:0;width:100%%;height:100%%;object-fit:contain"><aside class=notes>'
  '&bull; <i>Christianity Today</i>, December 2026: Adam MacInnis, &ldquo;As Data Centers Strain the Grid, a Christian College Builds a Nuclear Reactor&rdquo; (Dec. 10, 2026).<br>'
  '&bull; Image: CT&rsquo;s own post of the story (cropped from a screenshot Micah supplied, 2026-12-13). The worker in the photo is not named in the post.'
  '</aside></section>' % _b64('acu-reactor-ct-2026.jpg'))
A(LIST('Abilene Christian University', 'A nuclear reactor on campus', [
    'A molten salt research reactor, built with Natura Resources',
    'September 2024: the NRC grants the construction permit',
    'The first advanced reactor test facility in the U.S. outside a national laboratory',
    'Expected to go live in 2028',
  ], '[ai] wording. Permit: ACU news, Sept. 16, 2024, https://acu.edu/2024/09/16/nrc-issues-construction-permit-for-natura-resources-molten-salt-reactor-at-acu/ (vault note 06 &sect;6). '
     'First outside a national lab, and 2028: Adam MacInnis, &ldquo;As Data Centers Strain the Grid, a Christian College Builds a Nuclear Reactor,&rdquo; <i>Christianity Today</i>, Dec. 10, 2026 (read 2026-12-13): &ldquo;the first advanced reactor test facility in the US located outside a national laboratory&rdquo;; &ldquo;expected to go live in 2028&rdquo;; it &ldquo;has run into some regulatory delays&rdquo;; the building is finished. '
     'Earlier targets were late 2026, then 2027 (Natura, Jan. 2026): say 2028 and no more. It has not gone critical. Do not call it the first university or first liquid-fueled reactor: the CT article does not say so. '
     'Its aims, from ACU (2024, Schubert): &ldquo;reliable energy, medical isotopes, and clean water.&rdquo;'))
A(Q('&ldquo;' + 'I want to be able to take ' + G('the talents that God has blessed me with') + ' and make the world a better place' + '&rdquo;',
    'Rusty Towell, director of ACU&rsquo;s NEXT Lab &middot; <i>Christianity Today</i>, Dec. 10, 2026', 'Abilene Christian')
  + N('Adam MacInnis, <i>Christianity Today</i>, Dec. 10, 2026 (read 2026-12-13). The article says the lab&rsquo;s mission is tied to Matthew 25:35 (&ldquo;I was thirsty and you gave me drink&rdquo;), which Towell cites at orientation; and Towell: &ldquo;How can we literally purify water to give the world water?&rdquo;',
      'Natura&rsquo;s CEO, Jordan Robison, same article: &ldquo;we can bless the world with this technology by providing abundant energy, clean water, and medical isotopes.&rdquo;'))

# Micah, 2026-12-13: "There's a quote in that article where he talks about medicine for the sick"
A(Q('&ldquo;' + 'How can we raise the standard of living of people around the world by giving them clean, safe, affordable energy? ' + G('How can we address their ills with medical isotopes?') + ' How can we literally purify water to give the world water?' + '&rdquo;',
    'Rusty Towell, director of ACU&rsquo;s NEXT Lab &middot; <i>Christianity Today</i>, Dec. 10, 2026', 'Abilene Christian')
  + N('Adam MacInnis, <i>Christianity Today</i>, Dec. 10, 2026 (read 2026-12-13). Untrimmed. Just before: &ldquo;Our mission statement is really addressing those type of things,&rdquo; Towell said. The article ties that mission to Matthew 25:35.',
      'From the article&rsquo;s narration: &ldquo;Some medical isotopes form as a natural byproduct of the nuclear fission process.&rdquo; Natura&rsquo;s CEO, Jordan Robison: &ldquo;we can bless the world with this technology by providing abundant energy, clean water, and medical isotopes.&rdquo;'))

# ---------- 13. GLOVER AND COMMUNION ----------
# Micah, 2026-12-12: "make this more into a narrative, not just his quote out of context. Give slides that tell the story about him we're telling."
A(SIDE(LIST('', 'Victor Glover', [  # Micah 2026-12-13: "replace One of Ours with Victor Glover" (eyebrow, which also said Victor Glover, cleared)
    'NASA astronaut and U.S. Navy captain',
    'Southeast Church of Christ, Friendswood, Texas, about six miles from Space Center Houston',
    'November 2020: launches to the space station, for 168 days',
  ], '[ai] wording. Sources: research vault note 36 &sect;1 (<i>Christian Chronicle</i>, Apr. 17, 2026: the 168 days, Nov. 2020 to May 2021; his church &ldquo;about 6 miles from NASA&rsquo;s Space Center Houston&rdquo;). In 2020, during the pandemic, he worshiped online with League City, Southeast and Renaissance (Atlanta) Churches of Christ. '
     'Photo: NASA official portrait, June 15, 2020 (NASA/Norah Moran).'), GLOVER_OFFICIAL))
A(SIDE(Q('&ldquo;' + 'I actually sent up ' + G('communion cups and a Bible,') + ' and we have really good internet connectivity' + '&rdquo;',
    'Victor Glover, before the launch &middot; <i>Christian Chronicle</i>, Nov. 10, 2020', 'Packing for orbit')
  + N('Bobby Ross Jr., &ldquo;Christian astronaut &mdash; and his communion cups &mdash; lifting off on space mission,&rdquo; <i>Christian Chronicle</i>, Nov. 10, 2020. Rechecked on the page 2026-12-12. The context: on the station &ldquo;there is no physical church building.&rdquo;'), GLOVER_OFFICIAL))
A(SIDE(CARD('&ldquo;What is it like to take the ' + G('Lord&rsquo;s Supper in space?') + '&rdquo;',
  'The interviewer&rsquo;s question, B. T. Irwin, <i>Christian Chronicle</i> podcast (published June 14, 2023). The next slides are Glover&rsquo;s answer, in order.', 'The question'), GLOVER))
HIDE(SIDE(Q('&ldquo;' + 'It was ' + G('special and not special') + ' at the same time.' + '&rdquo;',  # hidden, Micah 2026-12-12 (special and not special)
    'Victor Glover &middot; <i>Christian Chronicle</i>, June 14, 2023', 'His answer')
  + N('B. T. Irwin, &ldquo;&lsquo;There are no atheists &hellip; on top of rockets,&rsquo;&rdquo; <i>Christian Chronicle</i>, June 14, 2023: edited excerpts of the <i>Chronicle</i> podcast, ep. 20, &ldquo;lightly edited for clarity and style.&rdquo; Rechecked on the page 2026-12-12; the audio was not heard.', 'He goes on: &ldquo;First of all, it felt amazing.&rdquo;'), GLOVER))
A(SIDE(Q('&ldquo;' + '[When] I finally found my communion supplies and had communion the first time, I prayed. My prayer was that ' + G('every time I take communion that it would feel as special as this.') + '&rdquo;',  # Micah 2026-12-13: "But when" -> "[When]"
    'Victor Glover &middot; <i>Christian Chronicle</i>, June 14, 2023', 'The first time')
  + N('Same answer, a little later. Before it: he was &ldquo;in constant prayer and thanksgiving&rdquo; for the mission going well.'), GLOVER))
A(SIDE(Q('&ldquo;' + 'And when I finished that prayer, what I realized was ' + G('being in space doesn&rsquo;t make taking communion special.') + '&rdquo;',
    'Victor Glover &middot; <i>Christian Chronicle</i>, June 14, 2023', 'The realization')
  + N('The next sentence: &ldquo;The fact that God said not just, &lsquo;Remember me, remember what I did for you&rsquo; &mdash; he said, &lsquo;Do this, take this action&hellip;&rsquo;&rdquo;'), GLOVER))
A(SIDE(Q('&ldquo;' + 'the beauty of communion is that when we take this, we&rsquo;re all together in God&rsquo;s presence, thinking about the sacrifice that was made, the lives that we&rsquo;re supposed to live now ' + G('and his return.') + '&rdquo;',  # Micah 2026-12-13: cut "Wait, "
    'Victor Glover &middot; <i>Christian Chronicle</i>, June 14, 2023', 'Communion in orbit')
  + N('Past, present and future at one table. The future the whole chapter has pointed at is in the bread and cup.', 'Then: &ldquo;Wow, I should have known that before getting here. But now I know that in my bones because I&rsquo;m doing this in space.&rdquo;'), GLOVER))
A(SIDE(Q('&ldquo;' + 'And when I take communion now, I try to remember that it&rsquo;s just as special as when I did it in space &mdash; not because of where I am, but ' + G('because of who I am.') + '&rdquo;',
    'Victor Glover &middot; <i>Christian Chronicle</i>, June 14, 2023', 'Back on earth')
  + N('The end of his answer. We still have this, just as 728b does.'), GLOVER))
HIDE(SECT('Faith and science', '&ldquo;An ambassador to both sides&rdquo;', '', '[ai] section title wording (Micah, 2026-12-12: &ldquo;For everything after Benedict, put a section title between every real beat, to highlight the point being made&rdquo;).'))  # dropped, Micah 2026-12-13
A(SIDE(Q('&ldquo;' + 'And my preacher used to say to me, &lsquo;Yeah, but ' + G('NASA is wrong') + ' because I know the Earth is about 10,000 years old.&rsquo; I said, &lsquo;How do you know that?&rsquo;' + '&rdquo;',
    'Victor Glover &middot; <i>Christian Chronicle</i>, June 14, 2023', 'Faith and science')
  + N('Same interview, earlier: &ldquo;it&rsquo;s this idea of &lsquo;creation versus evolution.&rsquo; And I&rsquo;m not a believer in that conflict.&rdquo; Before this line: the Earth is &ldquo;about 4.5 billion years&rdquo; old.', '[ai] Echoes Campbell&rsquo;s &ldquo;twenty-four thousand years&rdquo; and Garfield&rsquo;s &ldquo;millions of years&rdquo;; the pairing is ours, not the source&rsquo;s.'), GLOVER))
A(SIDE(Q('&ldquo;' + 'the power of the Gospel is ' + G('not in a timeline.') + ' It&rsquo;s in that message, in that promise, ' + G('and that promise being kept.') + '&rdquo;',  # Micah 2026-12-13: highlight
    'Victor Glover &middot; <i>Christian Chronicle</i>, June 14, 2023', 'Faith and science')
  + N('Before it: the preacher walked him through the biblical genealogies; Glover: &ldquo;But that doesn&rsquo;t mark any specific time period.&rdquo; &ldquo;And it doesn&rsquo;t need to because&hellip;&rdquo;'), GLOVER))
HIDE(SIDE(Q('&ldquo;' + 'I believe in both, and I don&rsquo;t find them to be in conflict. And I think it&rsquo;s helped me to be ' + G('an ambassador to both sides.') + '&rdquo;',  # hidden, Micah 2026-12-12 (after Glover's answer to the preacher)
    'Victor Glover &middot; <i>Christian Chronicle</i>, June 14, 2023', 'Faith and science')
  + N('Both = his faith and science (&ldquo;because of my faith and my belief in science&rdquo;).'), GLOVER))
HIDE(SIDE(LIST('April 2026', 'Around the Moon', [  # hidden, Micah 2026-12-12 (after Glover's answer to the preacher)
    'Pilot of Artemis II, launched April 1, 2026',
    'A record 252,756 miles from Earth',
    'From Orion: &ldquo;we love you from the moon.&rdquo;',
  ], '[ai] wording. Launch date: <i>Christian Chronicle</i>, Apr. 17, 2026 (vault note 36). Distance: Bobby Ross Jr., <i>Religion Unplugged</i>, Apr. 10, 2026 (&ldquo;Artemis II&rsquo;s record 252,756-mile journey from Earth&rdquo;, checked 2026-12-12). '
     'The quote is secondhand: &ldquo;To all of you down there on Earth and around Earth &hellip; we love you from the moon,&rdquo; as the <i>Christian Chronicle</i> editorial &ldquo;Thank you, Victor Glover&rdquo; (Apr. 21, 2026) gives it; the NASA broadcast was not checked. '
     'No source says he took communion on Artemis II: do not say so. On Easter Sunday, to CBS, from Orion (secondhand, Ross): &ldquo;you&rsquo;re on a spaceship called Earth that was created to give us a place to live in the universe.&rdquo;'), GLOVER_OFFICIAL))

# ---------- 14. CLOSE ----------
HIDE(CARD('Our movement is an expression of<br>' + G('the pursuits of the universal church.'),  # dropped, Micah 2026-12-12
  'The manifesto&rsquo;s opening line (live: stone-campbell.micahredding.com/manifesto/). The melody is not ours to finish.', 'The manifesto'))
A(CARD('Next week: ' + G('every voice.'),
  'Chapter 12: the congregation takes up the melody, &ldquo;not by proxy, but in person&rdquo; (Campbell, <i>MH</i> 1849, p. 299).', 'Chapter 12'))

A(BLACK)
