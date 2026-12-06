# -*- coding: utf-8 -*-
# Chapter 10 (Chapter 11 until Micah, 2026-12-04): A Church Called Liberty (believers' baptism and the recovery of assurance, 1804-1828).
# The shape Micah agreed (2026-12-03): cold open (Smith's ride home, 1815); two things our people said could not be
# (that infants who die might be damned; that those who wish to come to Christ are turned away); the stories
# (Smith; the waiting; Smith's turn; Walter Scott); the idea, "The immediacy of baptism is the immediacy of God's
# welcome"; the homecoming (Luther, the Creed); a current voice (Rowan Williams); candor; Smith's mother; close.
# Research: stone-campbell-database, 10 Research Projects/One Baptism/ (notes 10, 11, 13, 14).
# Build:  python3 decks/src/week10map/build.py   ->  decks/chapter10.html
# Quotations: every quote slide carries data-chk=<source key>; python3 decks/src/week10/check_quotes.py.
import importlib.util, os, re

_H = os.path.dirname(os.path.abspath(__file__))
def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_H, '..', rel))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
w9 = _load('w9slides', 'week9/slides.py')
w8, w4, w3b = w9.w8, w9.w4, w9.w3b
C, CARD, G, BLACK, Q, N = w4.C, w4.CARD, w4.G, w4.BLACK, w8.Q, w8.N
PATDEFS, CHRISTENDOM_CSS = w8.PATDEFS, w8.CHRISTENDOM_CSS
QK, LIST, BIGQ, K = w8.QK, w8.LIST, w8.BIGQ, w8.K
PORTRAIT, WITHBG = w9.PORTRAIT, w9.WITHBG

WIL = 'J. A. Williams, <i>Life of Elder John Smith</i> (1870)'
BAX = 'William Baxter, <i>Life of Elder Walter Scott</i> (1874)'
HAY = 'A. S. Hayden, <i>Early History of the Disciples in the Western Reserve</i> (1875)'
RICH = 'Robert Richardson, <i>Memoirs of Alexander Campbell</i>, vol. 2 (1870)'
CB = '<i>Christian Baptist</i>, July 2, 1827'
MH30 = 'Alexander Campbell, &ldquo;Christian Experience.&mdash;No. IV,&rdquo; <i>Millennial Harbinger</i> (1830)'
CS = 'Alexander Campbell, <i>The Christian System</i> (1839)'
CB28 = 'Alexander Campbell, &ldquo;Ancient Gospel&mdash;No. I,&rdquo; <i>Christian Baptist</i>, January 7, 1828, p. 129'

def TALK(eyebrow, lines, note, size='clamp(34px,6.2vmin,78px)'):
    # a conversation, one line per click: (speaker, words, source key)
    rows = ''.join('<div class="frag" style="text-align:left;margin:0 0 2.2vmin"><span style="color:var(--gold);font-style:italic;font-size:%s">%s:</span> '
                   '<p class=bigquote style="display:inline;font-size:%s;line-height:1.3"><span class=q data-chk="%s">%s</span></p></div>' % (size, s, size, k, w) for s, w, k in lines)
    return ('<section class="slide"><div class=eyebrow>%s</div><div style="max-width:86vw">%s</div>'
            '<aside class=notes>%s</aside></section>' % (eyebrow, rows, note))

def BIGLABEL(slide, word):
    # a large word above the slide's content ("Before" / "After"; Micah, 2026-12-06)
    i = slide.index('<section'); j = slide.index('>', i) + 1
    return slide[:j] + '<div style="font-size:clamp(64px,14vmin,176px);line-height:1;color:var(--gold);font-style:italic;margin-bottom:2vmin">%s</div>' % word + slide[j:]

def SIDEBG(slide, img, dim=.42, left='-9vw', h=100):
    # a portrait at the left edge, fading into the dark, the text moved right (Micah, 2026-12-06: Bentley "more to the side")
    slide = re.sub(r'(<div class=cite[^>]*>.*?</div>)', lambda m: re.sub(r'(pp?\.) ', r'\1&nbsp;', m.group(1)), slide, flags=re.S)   # keep 'p. 59' together
    i = slide.index('<section'); j = slide.index('>', i)
    tag = slide[i:j]
    tag = tag.replace('class="slide', 'class="slide withbg', 1) if 'class="slide' in tag else tag.replace('class=slide', 'class="slide withbg"', 1)
    tag = tag + ' style="padding-left:37vw;padding-right:3vw"' if 'style=' not in tag else tag
    side = 'linear-gradient(to left,transparent 0%,rgba(0,0,0,.6) 40%,#000 75%)'
    if h < 100:   # shorter than the slide: fade top and bottom too
        mask = ('-webkit-mask-image:%s,linear-gradient(transparent 0%%,#000 18%%,#000 82%%,transparent 100%%);-webkit-mask-composite:source-in;'
                'mask-image:%s,linear-gradient(transparent 0%%,#000 18%%,#000 82%%,transparent 100%%);mask-composite:intersect' % (side, side))
    else:
        mask = '-webkit-mask-image:%s;mask-image:%s' % (side, side)
    layer = ('<img class=bgl src="%s" alt="" style="position:absolute;left:%s;top:%s%%;height:%s%%;width:auto;max-width:48vw;object-fit:cover;object-position:center 20%%;'
             'filter:sepia(.35) brightness(%s);z-index:0;%s">'
             '<style>.withbg>*:not(.bgl):not(aside){position:relative;z-index:1}.withbg{text-shadow:0 2px 14px #000}</style>') % (w9.b64(img), left, (100 - h) / 2, h, dim, mask)
    return slide[:i] + tag + slide[j:j + 1] + layer + slide[j + 1:]

def CANNOT(k, note):
    # Micah's frame (2026-12-03): two things our people said could not be.
    # k = 1 (end of Part I): only "This cannot be." k = 2 (end of Part II): the list, one item per click.
    if k == 1:
        return ('<section class="slide room"><div class=eyebrow>Our people said</div>'
                '<h1 style="max-width:none;font-size:clamp(64px,14vmin,180px);font-style:italic;color:var(--gold)">This cannot be.</h1>'
                '<aside class=notes>%s</aside></section>' % note)
    items = ['that infants who die might be <span style="color:var(--gold)">damned;</span>',
             'that those who wish to come to Christ are <span style="color:var(--gold)">turned away.</span>']
    rows = ''.join('<div class="no frag" style="font-size:clamp(38px,7.4vmin,94px);line-height:1.2">%s</div>' % t for t in items)
    return ('<section class="slide room"><div class=eyebrow>Our people said</div>'
            '<h2 style="max-width:none;font-size:clamp(48px,10vmin,128px);font-style:italic;color:var(--gold)">This cannot be:</h2>'
            '<div class=litany style="text-align:left;gap:2.4vmin;max-width:88vw;margin-top:3vmin">%s</div>'
            '<aside class=notes>%s</aside></section>' % (rows, note))

S = []
A = S.append
def HIDE(slide): pass

# ---------- OPENING ----------
A(w3b.S[0])   # the class title

# The public copy (CH10_PUBLIC=1, built for the class site; Micah, 2026-12-06: "It is as taught... ship the version without side paths"):
# labels the AI quiz images and drops the Nicaea-icon crop behind the Creed (rights unverified).
PUBLIC = os.environ.get('CH10_PUBLIC') == '1'
# Quiz (Micah, 2026-12-04): "Which image depicts baptism?" Three images, which Micah will supply.
# Drop them in decks/src/week9/images/ as quiz-baptism-a.jpg, -b.jpg, -c.jpg (or .png/.webp); empty slots show a dashed frame.
def _quiz_img(letter):
    for ext in ('jpg', 'png', 'webp'):
        n = 'quiz-baptism-%s.%s' % (letter, ext)
        if w9.have(n):
            return '<img src="%s" alt="" style="width:29vw;height:44vh;object-fit:cover;border:1px solid rgba(201,162,74,.55)">' % w9.b64(n)
    return '<div style="width:26vw;height:44vh;border:2px dashed rgba(201,162,74,.5);display:flex;align-items:center;justify-content:center;color:rgba(201,162,74,.6);font-size:clamp(18px,2.6vmin,32px)">image to come</div>'
A('<section class="slide"><div class=eyebrow>Quiz</div>'
  '<h2 style="max-width:none;font-size:clamp(40px,7.4vmin,94px)">Which image depicts baptism?</h2>'
  '<div style="display:flex;gap:3vw;justify-content:center;align-items:flex-end;margin-top:4vmin">'
  + ''.join('<div style="display:flex;flex-direction:column;align-items:center;gap:1.6vmin">%s'
            '<span style="color:var(--gold);font-size:clamp(34px,6vmin,76px)">%s.</span></div>' % (_quiz_img(l.lower()), l) for l in 'ABC') +
  '</div>' + ('<div class=cite style="margin-top:1.4vmin">AI-generated illustrations</div>' if PUBLIC else '') + '<aside class=notes>Quiz (Micah, 2026-12-04). A: an infant, water poured from a pitcher at a font. B: John the Baptist pouring water over Jesus in the Jordan. C: an adult immersed in a river. Answer: C, as our tradition reads the word (Greek <i>baptizo</i>, to dip or immerse); notice that B, the Jordan itself, is painted with pouring. All three are AI-generated illustrations, not photographs (supplied by Micah).</aside></section>')

def _recap_img(name, cap):
    return ('<figure style="margin:0;display:flex;flex-direction:column;align-items:center;gap:1.2vmin">'
            '<img src="%s" alt="" style="height:46vh;max-width:40vw;object-fit:contain;filter:sepia(.15)">'
            '<figcaption style="font-size:clamp(14px,2vmin,24px);color:rgba(236,226,206,.6)">%s</figcaption></figure>' % (w9.b64(name), cap))
A('<section class="slide room"><div class=eyebrow>Recap</div>'
  '<div style="display:flex;gap:4vw;justify-content:center;align-items:flex-end;margin-top:1vmin">'
  + _recap_img('cane-ridge-window-lexington-handshake.jpg', 'Lexington, 1832: the handshake over the Bible')
  + _recap_img('raines-1828-reconstruction.png', 'Aylett Raines, the young Universalist (a reconstruction)') +
  '</div><h2 style="max-width:none;margin-top:3vmin">Bible is Story.<br>' + G('Story does the work.') + '</h2>'
  '<aside class=notes>Recap of Chapters 8 and 9. Left: the Cane Ridge window of the Lexington handshake (Stone and Smith, 1832), uniting on the Bible, not on readings of it. Right: Aylett Raines as he might have looked in 1828, a modern reconstruction, not a period likeness. &ldquo;The Tale of a Young Universalist.&rdquo; Windham, Ohio, 1828: Aylett Raines came to heckle Walter Scott and could not. Scott read whole chapters as one story, night after night, and the story did the work. When some wanted the Universalist expelled at Warren, Thomas Campbell would sooner put his right arm in the fire; the assembly said no law of Christ condemned him. This morning: the same Scott, the same Reserve, the same year. What Scott offered at the end of the story: baptism, that same hour.</aside></section>')
A(CARD(G('NoCreedButChrist.org'), 'From this week&rsquo;s email: a modern meditation on our forgotten and controversial slogan, &ldquo;No Creed but Christ.&rdquo;', 'A modern meditation on the slogan', ';font-size:clamp(48px,10vmin,128px)'))

A('<section class="slide"><div class=eyebrow>Our Wild Democracy &middot; Chapter 10</div>'
  '<h1>A Church Called Liberty</h1><div class=table-line></div>'
  '<div class=sub>Raccoon John Smith, Walter Scott, and the recovery of assurance &middot; 1804&ndash;1828</div>'
  '<aside class=notes>Chapter 10, Baptism. Two stories, one discovery. Every word of Smith&rsquo;s comes to us through his biographer, J. A. Williams (1870), who heard much of it from Smith; Scott&rsquo;s through Baxter (1874) and Hayden (1875). Sympathetic biographers, reconstructed dialogue.</aside></section>')

# ---------- I. THE RIDE HOME ----------
A(CARD('A father rides home<br>' + G('to a burned cabin.'),
  'That night the cabin burned. Smith had ridden out on Saturday, January 7, to preach to strangers who loved his late father; a messenger met him on the road the next day. The cabin was new, near Huntsville, Alabama. (Williams pp. 99&ndash;102.)', 'January 8, 1815 &middot; north Alabama'))
A(QK('&ldquo;Was it Eli? Was it my boy? And did Anna have to stand and see it all? O my God! my God!&rdquo;',
     WIL + ', p. 102', 'On the road', 'wil',
     'Eli was in his seventh year; Elvira two years younger. Hold the silence.'))
A(QK('&ldquo;that elect infants, dying in infancy, will be &hellip; saved&mdash;while non-elect infants will be left to perish in their corruption &hellip; and in the guilt imputed to them.&rdquo;',
     WIL + ', p. 90', 'What he had preached', 'wil',
     'Williams&rsquo;s summary of the Calvinism Smith preached as a young Baptist (not the Confession&rsquo;s own words). Williams goes on: &ldquo;This last doctrine he did not, it is true, love to preach; but neither did he, at that time, venture to call it in question.&rdquo; Now it was his own children.', size='clamp(36px,7.4vmin,92px)', width='36ch'))
A(QK('&ldquo;If I tell her that our babies are glorified, the thought that possibly they were&hellip; <span style="white-space:nowrap">non-elect</span> will only aggravate her woe.&rdquo;',
     WIL + ', p. 103', 'What he could not say', 'wil',
     'His thoughts as Williams gives them. In his theology a dying child&rsquo;s fate lay in God&rsquo;s secret decree; baptism had nothing to do with it (he was a Baptist; they did not baptize infants). He had no word of comfort to give. Williams: &ldquo;they were of the non-elect&rdquo;; &ldquo;of the&rdquo; cut on the slide.', size='clamp(38px,8vmin,100px)', width='34ch'))

# ---------- II. THE YOUNG MAN WHO WAITED ----------
A(PORTRAIT('smith-sartain-oval.png', '&ldquo;Raccoon&rdquo; John Smith', 'Baptist preacher<br>Kentucky and Alabama &middot; 1784&ndash;1868',
  'Our first story. Born 1784 on the Tennessee frontier, raised a Baptist under the Philadelphia Confession, and a Baptist preacher. In 1815 he is thirty, with a young family, in a new cabin near Huntsville, Alabama. Sartain&rsquo;s engraving (1870) shows him old. How he got the name is a side path, coming up.', eyebrow='Our first story', h='66vh', frame=False))
A(SIDEBG(QK('&ldquo;the fact would be made known to him by an audible voice&mdash;a significant vision&mdash;a well-defined feeling or mental change&rdquo;',
     WIL + ', p. 59', 'What he waited for', 'wil',
     'The sign that God had forgiven him: &ldquo;should it ever please God to grant it, he was persuaded that the fact would be made known to him by&hellip;&rdquo; He believed faith itself was &ldquo;the gift of God, which the sinner could neither reject nor accept at will.&rdquo; So he could only wait.'), 'smith-sartain-bg.jpg', .5))
A(TALK('Clear Fork church &middot; 1804', [
    ('The elder', '&ldquo;Do you begin, my brother, where the Lord began with you.&rdquo;', 'wil'),
    ('An old man', '&ldquo;One morning, I went out into my woods to pray, and I saw the devil!&rdquo;', 'wil'),
    ('An old brother', '&ldquo;And how did he look?&rdquo;', 'wil'),
    ('The old man', '&ldquo;He was about the size of a yearlin&rsquo;.&rdquo;', 'wil')],
  'Four clicks. Williams pp. 63&ndash;64. His brother urged him to go before the church: they could give him &ldquo;the assurance which he could not obtain from his feelings.&rdquo; First he went to listen, standing outside the log meetinghouse and watching through a crack between the logs, to learn what an accepted experience sounded like. (&ldquo;Of&rdquo;: the scan reads &ldquo;af.&rdquo;) The man went on: the next day the devil was gone, &ldquo;Then I was happy, for I knew that the Lord had saved me.&rdquo;'))
A(QK('&ldquo;Young Smith turned away from the house with sorrow and disgust.&rdquo;',
     WIL + ', p. 64', 'Outside, at the crack in the logs', 'wil',
     'He prayed &ldquo;to keep his poor heart from error.&rdquo; In the end, on December 26, he told his own experience to the church; every hand was raised, and he was baptized the next day (p. 64).'))
A(SIDEBG(QK('&ldquo;The thought that he was, perhaps, one of the reprobate, would sometimes paralyze his heart like a touch of death.&rdquo;',
     WIL + ', p. 62', 'Ten months', 'wil',
     'The reprobate: the non-elect, passed over by God&rsquo;s decree. He was willing; the question was whether God was.'), 'smith-sartain-bg.jpg', .5))
A(SIDEBG(TALK('His mother', [('His mother', '&ldquo;you must wait the Lord&rsquo;s time.&rdquo;', 'wil'),
                      ('John', '&ldquo;I don&rsquo;t believe that the Lord&rsquo;s time will ever come; I shall die and be lost forever!&rdquo;', 'wil')],
  'Two clicks. Williams p. 62. Williams prints &ldquo;do n&rsquo;t,&rdquo; the period&rsquo;s spacing of the contraction; closed up here, as with modernized type.'), 'smith-sartain-bg.jpg', .5))
A(QK('&ldquo;Brother and sister perished there that night together, in the very bed where&hellip; they had fallen asleep in each other&rsquo;s arms&rdquo;',
     WIL + ', p. 101', 'Eli and Elvira', 'wil',
     'The cabin burned in the night. Neighbors gathered the children&rsquo;s bones into a handkerchief. Omitted after &ldquo;where&rdquo;: &ldquo;at twilight.&rdquo;'))
A(QK('&ldquo;He tried to say something to her; but the thought of reprobation choked him.&rdquo;',
     WIL + ', p. 103', 'Anna', 'wil',
     'She asked him: &ldquo;Can you ever forgive me&hellip; for leaving home as I did last night?&rdquo;'))
A(QK('&ldquo;the heart of the father could not accept the doctrine of <i>Infant Damnation</i>. &lsquo;My children are happy, for they were innocent&rsquo;&rdquo;',
     WIL + ', p. 110', 'On the road back to Kentucky', 'wil',
     'The first thread he pulled. Williams: Smith knew Calvinism was &ldquo;a logically constructed body of Divinity, and the unsoundness of any one tenet must compromise the whole system&rdquo; (p. 135). It took seven more years.'))
A(QK('&ldquo;I am John Smith, from Stockton&rsquo;s Valley. In more recent years, I have lived in Wayne, among the rocks and hills of the Cumberland. Down there, saltpeter caves abound, and raccoons make their homes.&rdquo;',
     WIL + ', p. 115', 'Side path &middot; how he got the name', 'wil',
     'Side path. Crab Orchard, Kentucky, 1815, at the Tate&rsquo;s Creek Association: he arrived ragged, his white cravat buried with his wife; a young minister asked, &ldquo;Why does that dirty fellow follow us?&rdquo; This was his introduction. The name stuck.'))
A(CANNOT(1, 'Say it plainly: that a child who dies might be damned. Our people said, this cannot be. The list comes at the end of Part III, the mourners&rsquo; bench. (Micah&rsquo;s frame; no quotation marks.)'))

# ---------- IV. NOT ONLY SMITH ----------
A(PORTRAIT('james-b-finley-portrait.png', 'James B. Finley', 'A Presbyterian boy in Kentucky, later a Methodist preacher',
  'Finley (1781&ndash;1856): the young skeptic in the crowd at Cane Ridge (Chapter 1). Raised Presbyterian; found release among the Methodists. Engraved portrait (public domain).', eyebrow='Side path &middot; a Presbyterian boy', h='60vh'))
A(QK('&ldquo;If I am one of the elect, I will be saved in God&rsquo;s good time; and if I am one of the non-elect, praying will do me no good, as Christ did not die for them.&rdquo;',
     'James B. Finley, as a boy, to his father &middot; <i>Autobiography of Rev. James B. Finley</i> (1855), p. 162', 'Finley, as a boy', 'fin',
     'His father asked why he did not pray. A catechism child&rsquo;s logic. Finley: &ldquo;This doctrine had well nigh ruined me.&rdquo; He later found release among the Methodists and became one of their great preachers.'))
A(PORTRAIT('david-purviance-engraved-nocap.jpg', 'David Purviance', 'Cane Ridge, Kentucky &middot; 1792 &middot; about twenty-five',
  'Purviance (1766&ndash;1847): elder at Cane Ridge, one of Stone&rsquo;s Springfield Presbytery, a signer of the Last Will (Chapter 4). The portrait: an engraving captioned &ldquo;Rev. David Purviance,&rdquo; showing him as a younger man (supplied by Micah, 2026-12-06; source not recorded).', eyebrow='A young man', h='64vh'))
A(SIDEBG(QK('&ldquo;The salvation of the <span style="white-space:nowrap">non-elect</span> must remain as it ever was, an impossibility.&rdquo;',
     'The book he was handed, as Purviance quotes it &middot; Levi Purviance, <i>Biography of Elder David Purviance</i> (1848), p. 138', 'What he read', 'pur',
     'Troubled by election, he asked a friend, Samuel Wilson, who handed him a book he thought would help. Purviance took it home and began reading &ldquo;with eager hope of relief.&rdquo; The writer, unnamed, showed &ldquo;the stability and certainty of every thing contained in the covenant of redemption,&rdquo; and then added this. Let it sit; the next slide is what he did.'), 'david-purviance-engraved-nocap.jpg', .5))
A(SIDEBG(QK('<span style="font-style:italic;color:var(--gold)">&ldquo;I dashed the book across the room and never opened it again.&rdquo;</span>',
     'David Purviance, recalling 1792 &middot; Levi Purviance, <i>Biography of Elder David Purviance</i> (1848), p. 138', 'Cane Ridge, 1792', 'pur',
     'He had just read: &ldquo;The salvation of the non-elect must remain as it ever was, an impossibility.&rdquo; Earlier: &ldquo;The thought that God was hard, wounded my conscience and increased my distress.&rdquo; Purviance became one of Stone&rsquo;s Springfield Presbytery, and signed the Last Will (Chapter 4).'), 'david-purviance-engraved-nocap.jpg', .5))

# ---------- V. THE SECOND: WAITING ----------
A(LIST('The standard practice', 'How the mourners&rsquo; bench worked', [
    'The &ldquo;mourners&rdquo; come to the front.',
    'They sit on a bench; the church prays over them.',
    'They wait to <i>feel</i> pardoned.',
    'Baptists: tell it to the church, and the church votes.',
    'Only then: baptism, membership, the table.'],
  'One click each. The Presbyterians called it the anxious seat, the Methodists the mourners&rsquo; bench; Baptists added the vote. Presbyterians had it from the start: the benches at the front began in the Presbyterian revivals of the Cumberland country, Kentucky, about 1800 (Conkin, <i>Cane Ridge</i>, p. 168: &ldquo;these places were called mourner&rsquo;s benches in the Cumberland revivals, and later made famous as the &lsquo;anxious bench&rsquo; by Charles Finney&rdquo;), and Finney was a Presbyterian minister when he made the anxious seat famous in the 1830s. Scott, 1841: &ldquo;the Anxious Seat of the Presbyterians&rdquo; (next on the side path). Presbyterian mourners were already baptized as infants, so the bench led to membership and the table, not the water. The feeling might come in an hour, or after years; some never had it. Until it came, they waited. Stone at Concord, c. 1807: &ldquo;Mourners were invited every day to collect before the stand, in order for prayers, (this being the custom of the times.) The brethren were praying daily for the same people, and none seemed to be comforted.&rdquo;', 'clamp(34px,6.4vmin,80px)', '2.2vmin'))
A(CARD('Many people wanted to come,<br>but the church ' + G('would not accept them.'), 'The second thing. The seekers: willing to come, and kept waiting.', 'The mourners'))
A(QK('&ldquo;the Anxious Seat of the Presbyterians, the Mourning Bench of the Methodists and the Experience of the Baptists had usurped the place of christian Baptism&rdquo;',
     'Walter Scott, <i>The Evangelist</i>, June 1841', 'Side path &middot; in baptism&rsquo;s place', 'ev41',
     'Three churches, three waiting places. Presbyterians baptized infants, but conversion came later and opened the Lord&rsquo;s Supper (the token, Chapter 1). Methodists held God willing, but the assurance had to be felt. Baptists voted on your experience before the water. In all three, baptism did not settle it; a feeling did.'))
A(LIST('Side path &middot; three doors', 'Three doors', [
    '<b>Presbyterian:</b> baptized as an infant; waiting for conversion, and the Lord&rsquo;s table',
    '<b>Methodist:</b> baptized as an infant; God is willing; waiting to <i>feel</i> it',
    '<b>Baptist:</b> waiting for an experience the church would approve, and the water'],
  'Three churches, three waiting places. Presbyterians and Methodists both baptized infants, so most of their mourners were already baptized, and baptism settled nothing; Baptists kept the unbaptized waiting for the water itself. Methodist Articles of Religion (1784), Art. XVII: &ldquo;The baptism of young children is to be retained in the church.&rdquo; Methodists fenced the table by conduct, not by a told experience. Wesley, Journal, June 27, 1740, against the Moravian &lsquo;stillness&rsquo; party: &ldquo;experience shows the gross falsehood of that assertion that the Lord&rsquo;s Supper is not a converting ordinance&rdquo;; June 28: &ldquo;there is no previous preparation indispensably necessary, but a desire to receive whatsoever He pleases to give.&rdquo; A seeker joined a class on trial (two months in 1785, six by 1791) on the General Rules&rsquo; &ldquo;one only Condition&rdquo;: &ldquo;a Desire to flee from the Wrath to come, to be saved from their Sins.&rdquo; No congregational vote; the preacher admitted on the class leader&rsquo;s word. The Discipline (1785, Q. 44): no non-member &ldquo;admitted to the Communion without a Sacrament Ticket&rdquo;; from 1791, &ldquo;without examination, and some token given by an Elder or Deacon.&rdquo; Quarterly tickets admitted members to society meetings; strangers came to love feasts &ldquo;with the utmost Caution.&rdquo; So the Methodist fence stood around feeling saved, not around the table. (Checked against the 1784 Sunday Service, Curnock&rsquo;s Journal vol. II pp. 360&ndash;62, the General Rules 1747, and the Disciplines of 1785, 1791, 1798; One Baptism dossier.) Two problems: the decree (God might not want you) and the feeling (you cannot know until you feel it). Scott&rsquo;s gospel met both.'))
A(LIST('How long?', 'Waiting', [
    '<b>John Smith:</b> ten months',
    '<b>R. L. Coleman:</b> three years at the mourners&rsquo; bench',
    '<b>John Applegate:</b> six years',
    '<b>Isaac Reneau:</b> eleven years',
    '<b>John Wesley:</b> thirteen years',
    '<b>An elder&rsquo;s brother, Grassy Lick:</b> twenty-six years'],
  'One click each. Coleman: Richardson, <i>Memoirs</i> II pp. 314&ndash;316. Applegate: Hayden pp. 276&ndash;278 (&ldquo;I can do nothing but wait; if I am to be lost, I can but fulfill my destined doom&rdquo;). Reneau: Williams p. 409 (&ldquo;had at last begun to despair&rdquo;). Wesley: Baxter p. 123 (before Aldersgate, 1738). The elder&rsquo;s brother: next slide.'))
A(QK('&ldquo;a believer in the Lord Jesus Christ for more than twenty-six years; but, because he could not tell what we have always been in the habit of calling a Christian experience, he has been kept out of the fold of God ever since&rdquo;',
     'An elder at Grassy Lick, Kentucky, of his brother, April 19, 1828 &middot; ' + WIL + ', p. 211', 'Twenty-six years', 'wil',
     'The writer: James Mason, an elder of the church at Grassy Lick, Kentucky, in a letter about Smith&rsquo;s preaching. His brother is not named. A believer, not a doubter, kept out because he could not tell a story the church would accept. Unaware he was a believer &ldquo;till he heard Brother Smith proclaiming the Ancient Gospel&rdquo;; a few days ago &ldquo;he then went down into the water,&rdquo; and is &ldquo;as happy a man as can be found.&rdquo;'))
A(QK('&ldquo;She stands as a criminal at the bar in the presence of her judges, who at the end of her confession will pass the verdict of Guilty or Not Guilty.&rdquo;',
     'A Baptist correspondent &middot; ' + CB, 'The trial of experience', 'cb4',
     'A Baptist candidate telling her experience before the church, which then voted. &ldquo;One false step and she is rejected. Awful crisis! Portentous moment!&rdquo; The letter goes on, next slide.'))
A(QK('&ldquo;I have seen men of strong nerves&hellip; turn pale, shake like the aspin, and be perfectly unmanned&hellip; But how much more severe is the trial for the young, the poor, the ignorant&hellip;&rdquo;',
     'A Baptist correspondent &middot; ' + CB, 'The young, the poor, the ignorant', 'cb4',
     'The same letter, the next sentences (pp. 252&ndash;253). Omitted after &ldquo;strong nerves&rdquo;: &ldquo;of good understanding, who could converse sensibly on the christian religion around the social hearth, and could even speak eloquently on other subjects in public.&rdquo; Omitted after &ldquo;unmanned&rdquo;: &ldquo;in attempting to relate their experience before the church as candidate for admission.&rdquo; The last sentence goes on: &ldquo;and those who have not acquired confidence by mingling in society&mdash;if ever they have known the truth, scarcely a vestige of it can be traced by them.&rdquo; His conclusion: &ldquo;The propriety of things and the ancient order of things alike forbid this practice.&rdquo; Campbell replied in the same issue: &ldquo;we have no right, no law, nor precedent for putting off an applicant for one single day.&rdquo;', size='clamp(32px,6.4vmin,80px)', width='40ch'))
A(SIDEBG(QK('&ldquo;Brethren, something must be wrong; we have been laboring with these mourners earnestly, and they are deeply penitent; <span style="color:var(--gold)">why have they not found relief?</span>&rdquo;',
     'Barton W. Stone, as Samuel Rogers remembered him &middot; Samuel Rogers, <i>Autobiography of Elder Samuel Rogers</i> (1880), pp. 55&ndash;56', 'Stone, at the mourners&rsquo; bench', 'rog',
     'Rogers was there, at Millersburg, Kentucky: &ldquo;After laboring with the mourners until a late hour of the night, without being able to comfort them, Brother Stone arose and thus addressed the audience.&rdquo; Stone went on: &ldquo;We all know that God is willing to pardon them, and certainly they are anxious to receive it.&rdquo; Many had professed religion, &ldquo;and many more, who were at the mourners&rsquo; bench, refused to be comforted.&rdquo; Stone went on: &ldquo;The cause must be that we do not preach as the Apostles did. On the day of Pentecost, those who &lsquo;were pierced to the heart&rsquo; were promptly told what to do for the remission of sins.&rdquo; Rogers: &ldquo;we were all completely confounded; and, for my part, though I said nothing, I thought our dear old brother was beside himself.&rdquo; Stone tried it a few more times, &ldquo;with the same effect,&rdquo; and gave it up. The habit outlived the doctrine: Gen. Samuel Williams told Smith, &ldquo;though we now reject it as absurd, we still strangely act under its influence&rdquo; (Williams p. 201).'), 'stone-1847-bg.jpg', .5))
A(CANNOT(2, 'The list: two clicks, one per item. The first we met in Part I; the second is Parts II and III. Same root: a hidden decree, or a feeling, that no one could read. Next: how Smith and Scott each found the way out.'))

# ---------- VI. SMITH'S TURN ----------
A(QK('&ldquo;Brethren&hellip; something is wrong&mdash;I am in the <span style="white-space:nowrap">dark&mdash;we</span> are all in the dark&rdquo;',
     WIL + ', p. 146', 'Spencer&rsquo;s Creek &middot; March 1822', 'wil',
     'He goes on: &ldquo;but how to lead you to the light, or to find the way myself, before God, I know not.&rdquo; Mid-sermon he saw it: if the elect don&rsquo;t believe, his preaching is false; if the non-elect believe, their faith is false. He could no longer honestly say &ldquo;come.&rdquo; He sat down. &ldquo;The song hardly arose from the lips of the congregation.&rdquo;'))
A(CARD('She laid the baby under the elder bushes<br>' + G('and weeded the corn alone.'),
  'Williams pp. 239&ndash;240. Another time her grain stood ripe with no reapers; she woke one moonlit night to find the field reaped and every sheaf shocked: young converts had come by night to do it. The cost of the work was paid at home.', 'Side path &middot; Nancy'))
A(QK('&ldquo;he then went down into the water&hellip; Like the eunuch of old, he is now going on his way <span style="color:var(--gold)">rejoicing, as happy a man as can be found.</span>&rdquo;',
     'An elder at Grassy Lick, Kentucky, of his brother, April 19, 1828 &middot; ' + WIL + ', p. 211', 'The brother who waited twenty-six years', 'wil',
     'The same letter as the twenty-six years in Part II. Kept out &ldquo;of the fold of God ever since, till a few days ago, when he found that to believe in the Lord Jesus Christ, and to obey his commands, was all that the Gospel required; he then went down into the water and told Brother Smith he wished him to say immerse, instead of baptize.&rdquo; The eunuch: Acts 8:39, &ldquo;he went on his way rejoicing.&rdquo; The writer, James Mason, an elder at Grassy Lick; his brother is not named.', size='clamp(36px,7.2vmin,90px)', width='34ch'))
A(QK('&ldquo;he was no sooner buried in baptism than he arose from the water with entirely new views and feelings&hellip; <span style="color:var(--gold)">From that moment his former anxieties and fears for ever disappeared.</span>&rdquo;',
     'Richardson, of R. L. Coleman &middot; ' + RICH + ', p. 316', 'R. L. Coleman, at last', 'rich2',
     'The Virginian from Part II, three years at the Methodist bench. He gave up waiting for assurance and asked a Baptist church to baptize him; it judged him fit. &ldquo;Next morning, when he went down to be baptized, his mind remained still dark and gloomy in relation to the assurance of pardon which had so long engrossed it; but&hellip;&rdquo; And: he &ldquo;had received, in baptism, the assurance he had so long sought in vain.&rdquo; (Richardson pp. 315&ndash;316; Richardson&rsquo;s words, not Coleman&rsquo;s.)', size='clamp(34px,6.6vmin,84px)', width='36ch'))
A(QK('&ldquo;the torches and lanterns of the multitudes flared on the ghostly sycamores&hellip;&rdquo;',
     WIL + ', p. 200', 'Night baptisms &middot; 1828', 'wil',
     'Williams, just before: &ldquo;Many a night, in that memorable year,&rdquo; and &ldquo;he did not think it right to postpone obedience.&rdquo; The sentence goes on: &ldquo;that grew along the streams, while soul-stirring songs, from hundreds of voices, rolled over the waters, and died away in the dark and distant forests.&rdquo; People were baptized the night they believed. Hold this picture: it is the first idea.'))
A(WITHBG(QK('&ldquo;he organized a church of one hundred members, and called it Liberty.&rdquo;',
     WIL + ', p. 219', 'On the banks of the Slate', 'wil',
     'The whole sentence: &ldquo;On the banks of the Slate, where he had liberated himself and so many of his brethren from the thraldom of an unauthorized custom, he organized a church of one hundred members, and called it Liberty.&rdquo; Today&rsquo;s title.', size='clamp(40px,8.4vmin,104px)'), 'bg-baptism.jpg', .32))

# ---------- VII. WALTER SCOTT ----------
A(PORTRAIT('walter-scott-oval.png', 'Walter Scott', 'A young Scottish schoolteacher<br>Pittsburgh &middot; 1819',
  'Our second story. Born in Moffat, Scotland, October 31, 1796; educated at Edinburgh; raised Presbyterian. In 1819 nobody has heard of him. The engraving (Baxter, 1874) shows him later.', eyebrow='Our second story', frame=False))
A(BIGLABEL(CARD('Fifteen churches.<br>' + G('Thirty-four baptisms.'),
  'Before: the Mahoning Baptist Association, eastern Ohio, in its report of 1827 (Baxter p. 89). That August it had chosen Scott, not even a member, as its evangelist; he left home &ldquo;dropping the bitterest tears he ever shed over his infant household&rdquo; (p. 102). After: next slide.', 'The Mahoning Association &middot; 1827'), 'Before'))
A(LIST('Side path &middot; the five fingers', 'The order, as Scott found it', ['Faith', 'Repentance', 'Baptism', 'Remission of sins', 'The Holy Spirit', 'Eternal life'],
  'Side path. One click each. Autumn 1827. Hayden pp. 70&ndash;71: &ldquo;Scott was transported with the discovery.&rdquo; Worked out with local preachers (Bentley, Osborne): &ldquo;impossible to tell, whether Mr. Scott was leading them, or they him.&rdquo; He taught it to children on the five fingers of the left hand, &ldquo;so plain, that little boys could carry it home&rdquo; (Hayden p. 143).', size='clamp(30px,5.6vmin,70px)', gap='1vmin'))
A(QK('&ldquo;that at any hour when a sinner yields and obeys the Lord Jesus, that same hour will the Lord receive him into favor and forgive his sins&rdquo;',
     HAY + ', p. 74', 'New Lisbon, Ohio &middot; November 18, 1827', 'hay',
     'Hayden&rsquo;s statement of what Scott preached, from Matthew 16:16 and Acts 2:38. &ldquo;the promise of the gospel is his evidence and assurance of this salvation.&rdquo; Not a feeling: a promise.'))
A(WITHBG(TALK('At home, near New Lisbon', [
    ('His wife', '&ldquo;William, you will never find any one that will agree with you on that subject.&rdquo;', 'hay'),
    ('Amend', '&ldquo;When I find any person preaching, as did the apostle Peter in the second chapter of Acts, I shall offer myself for obedience and go with him.&rdquo;', 'hay')],
  'Two clicks. Hayden p. 75. His promise is the &ldquo;condition&rdquo; he will remember when Scott preaches. Hayden: &ldquo;This man was &lsquo;waiting for the consolation of Israel.&rsquo;&rdquo;'), 'new-lisbon-howe-1847.jpg', .22, 'center 60%'))
A(WITHBG(TALK('William Amend', [
    ('Scott', '&ldquo;Is there any man present who will take God at his word, and be baptized for remission of sins?&rdquo;', 'bax'),
    ('Amend', '&ldquo;Glory to God! I have found the man whom I have long sought for.&rdquo;', 'bax')],
  'Two clicks. Amend&rsquo;s letter, 1833, in Baxter pp. 111&ndash;113. A Presbyterian, he had read Acts 2 and waited for a preacher who would say it; his wife had told him, &ldquo;William, you will never find any one that will agree with you on that subject&rdquo; (Hayden p. 75). He came in fifteen minutes before the end. Hayden&rsquo;s version of his thought: &ldquo;The time has come at last&hellip; God has accepted my condition; he has sent a man to preach as the New Testament reads; shall I fail to fulfill my pledge of obedience?&rdquo; (p. 75). The &ldquo;condition&rdquo; is the one Amend had set himself, his promise to his wife: when he found a preacher preaching as Peter did in Acts 2, he would &ldquo;offer myself for obedience.&rdquo; Not a feeling that God had accepted him: the preacher he had prayed for had come, and now he would keep his word. &ldquo;My pledge is on high; my prayer is answered.&rdquo; Scott: &ldquo;Who is this man?&rdquo; &ldquo;The confusion of all, the preacher not excepted, was indescribable.&rdquo;'), 'new-lisbon-howe-1847.jpg', .22, 'center 60%'))
A(SIDEBG('<section class="slide"><div class=eyebrow>Warren &middot; winter 1827&ndash;28</div>'
  '<h1 style="max-width:none;font-size:clamp(56px,11vmin,140px);line-height:1.05">Adamson Bentley</h1>'
  '<div style="font-style:italic;color:var(--gold);font-size:clamp(28px,5.4vmin,68px);margin-top:2vmin">Baptist preacher at Warren, Ohio</div>'
  '<aside class=notes>He had first ordered the meetinghouse kept shut against Scott. Then twenty-nine were baptized in eight days. Drawing from Wilcox (1918).</aside></section>',
  'wilcox-adamson-bentley-nocap.jpg', left='-2vw', h=74))
A(PORTRAIT('wilcox-adamson-bentley.jpg', 'Adamson Bentley', 'Baptist preacher at Warren, Ohio',
  'A Baptist father on the Western Reserve, a Calvinist of the Philadelphia Confession, his &ldquo;feelings and practice thus often getting the better of his theology&rdquo; (Baxter p. 136). We meet him again in Part V, Liberty. Drawing from Wilcox (1918).', eyebrow='A father in Ohio', h='60vh'))
A(SIDEBG(QK('&ldquo;to take my little children on my knee, and to look upon them as they played in harmless innocence about me, and wonder which of them was to be finally and forever lost!&rdquo;',
     'Adamson Bentley, as Baxter gives it &middot; ' + BAX + ', p. 137', 'Adamson Bentley, before', 'bax',
     'Baptist preacher at Warren, Ohio, remembering his Calvinist years: &ldquo;I used,&rdquo; said he, &ldquo;to take&hellip;&rdquo; He goes on: &ldquo;It can not be that God has been so good to me as to elect all my children&hellip; Some of these little ones are, then, of the non-elect.&rdquo;'), 'wilcox-adamson-bentley-nocap.jpg', left='-2vw', h=74))
A(SIDEBG(QK('&ldquo;if I only knew which of my children were to dwell in everlasting burnings, Oh how kind and tender would I be to them, knowing that all the comfort they would ever experience would be here in this world!&rdquo;',
     'Adamson Bentley, as Baxter gives it &middot; ' + BAX + ', p. 137', 'Which of my children', 'bax',
     'The same speech, the next breath. Baxter: &ldquo;his paternal heart swelling with unutterable emotions.&rdquo; His release comes in Part V, Liberty, in the same speech: &ldquo;But now I see the gospel admits all to salvation!&rdquo;'), 'wilcox-adamson-bentley-nocap.jpg', left='-2vw', h=74))
A(SIDEBG(QK('&ldquo;But now I see the gospel admits all to salvation! Now I can have hope of every one for eternal happiness!&rdquo;',
     'Adamson Bentley &middot; ' + BAX + ', p. 137', 'Bentley, after', 'bax', 'Release. The same father as in the first section.'), 'wilcox-adamson-bentley-nocap.jpg', left='-2vw', h=74))
A(QK('&ldquo;if the Lord, as they believed, had received them, why should the church reject whom he had accepted?&rdquo;',
     BAX + ', p. 162', 'Sharon, Ohio &middot; 1828', 'bax',
     'The Baptists refused Scott&rsquo;s converts: &ldquo;they had given in no experience.&rdquo; Thomas Campbell pleaded for three weeks.'))
A(QK('&ldquo;Brethren, I can not accept your offer; if you reject my brethren I must go with them, for they are better men than I am.&rdquo;',
     'Old John McCleary &middot; ' + BAX + ', p. 164', 'Sharon', 'bax',
     'Offered membership himself. Afterward, over the door: &ldquo;Let no Campbellite put his foot over this threshhold!&rdquo; The excluded met in a barn.'))
A(SIDEBG(QK('&ldquo;Why have I been waiting so long? why has no one ever told me that before?&rdquo;',
     'A. S. Hayden, age fourteen, Austintown, March 1828 &middot; ' + HAY + ', p. 130', 'Austintown &middot; March 1828', 'hay',
     'Scott had preached that &ldquo;all things are now ready, and had been ready for eighteen hundred years.&rdquo; The boy grew up to write the history we are reading. Beside him: A. S. Hayden as a young man, from a daguerreotype of four young people (supplied by Micah; source not recorded).', size='clamp(36px,7.4vmin,92px)'), 'as-hayden-young.jpg', .55, left='0vw', h=84))
A(BIGLABEL(QK('&ldquo;Not far from one thousand new converts had been made&rdquo;',
     BAX + ', p. 188', 'Warren &middot; August 1828', 'bax',
     'More than the Association&rsquo;s whole membership at the start of the year. &ldquo;Nearly every convert became a preacher either in public or private&rdquo; (p. 183). Night baptisms &ldquo;by the blaze of torches or the moon&rsquo;s pale beams&rdquo; (p. 182).'), 'After'))

# ---------- VIII. THE IDEA ----------
A(QK('&ldquo;as certain as I am that Jesus is the Messiah, so certain am I that all my former sins were remitted in immersion.&rdquo;',
     MH30 + ', p. 501', 'Alexander Campbell', 'mh30',
     'Assurance rests on God&rsquo;s promise, received in an act, not on the memory of a feeling.'))
A('<section class="slide"><div class=eyebrow>Side path &middot; Campbell, on assurance</div>'
  '<p class=bigquote style="font-size:clamp(38px,7.6vmin,96px);max-width:36ch;line-height:1.22">God&rsquo;s command <span class=q data-chk="cs">&ldquo;engages the will and affections of men, and puts it in their power to have an assurance of their salvation&rdquo;</span></p>'
  '<div class=cite>' + CS + ', p. 205</div>'
  '<aside class=notes>&bull; Campbell, earlier (<i>Millennial Harbinger</i> 1830, &ldquo;Christian Experience.&mdash;No. IV&rdquo;): &ldquo;On testimony true and faithful, the ancients built; on inference the moderns rely.&rdquo; The moderns inferred their pardon from their feelings: &ldquo;Their feelings were the premises, and their pardon is the conclusion.&rdquo; When the feeling faded, the doubts came back. The ancients built on God&rsquo;s testimony, and the command gave them something to do. The whole second sentence: &ldquo;To present the gospel in the form of a command is an act of favour, because it engages&hellip;&rdquo; (<i>Christian System</i> p. 205). And p. 254: &ldquo;It is hard to make a slave feel and act as a freeman.&rdquo; God&rsquo;s pledge, and your yes.</aside></section>')
A(QK('&ldquo;We must remember that we have no right, no law, nor precedent for putting off an applicant for one single day.&rdquo;',
     'Alexander Campbell &middot; ' + CB, 'Side path &middot; no waiting', 'cb4',
     'Next sentence: &ldquo;The applicant may, and, indeed, ought, to solicit baptism the hour he believes.&rdquo; And: &ldquo;we are assured that all who believe what they confess, are born of God; but we are not sure that all who have felt as that candidate feels, are born of God.&rdquo;'))
A(QK('&ldquo;But when he was yet a great way off, his father saw him, and had compassion, and ran, and fell on his neck, and kissed him.&rdquo;',
     'Luke 15:20 (KJV)', 'The father ran', 'none',
     'The God the mourner&rsquo;s bench had hidden. And the jailer, baptized &ldquo;the same hour of the night&rdquo; (Acts 16:33); the eunuch, &ldquo;what doth hinder me to be baptized?&rdquo; (Acts 8:36).'))
A(QK('&ldquo;It held the precise place that the anxious seat does now, as a public manifestation of their determination to be Christians.&rdquo;',
     'Charles Finney, <i>Lectures on Revivals of Religion</i> (1835), p. 248', 'A witness from outside: the anxious seat&rsquo;s great promoter', 'none',
     'Of baptism in the days of the apostles. Checked against the 1835 edition (archive.org), 2026-12-01; not in the local database. Scott reprinted it in 1841. Finney popularized the anxious seat; he did not invent it: the mourners&rsquo; bench was already &ldquo;the custom of the times&rdquo; when Stone preached at Concord, c. 1807, and Finney&rsquo;s ministry began in 1824.'))

# ---------- IX. HOMECOMING ----------
A(SIDEBG(QK('&ldquo;Nevertheless I am baptized; but if I am baptized, it is promised me that I shall be saved and have eternal life, both in soul and body.&rdquo;',
     'Martin Luther, <i>Large Catechism</i> (1529), IV, &sect;44 (tr. Bente and Dau)', 'Luther', 'none',
     '&ldquo;when our sins and conscience oppress us, we strengthen ourselves and take comfort and say&rdquo;&hellip; For Luther, baptism was assurance. Two centuries of revival piety moved assurance from the font to the feelings; Smith and Scott moved it back, and made it the person&rsquo;s own act. Checked at bookofconcord.org, 2026-12-01. Behind it: Lucas Cranach the Elder, <i>Martin Luther</i> (1526), public domain.'), 'luther-cranach-1526.jpg', .6, left='0vw'))
A((lambda x: x if PUBLIC else WITHBG(x, 'nicene-creed-scroll.jpg', .26))(QK('&ldquo;I acknowledge one Baptism for the remission of sins.&rdquo;',
     'The Nicene Creed (381), as said at Orthodox baptisms &middot; Isabel Hapgood, <i>Service Book of the Holy Orthodox-Catholic Apostolic Church</i> (1906), p. 276', 'The whole church', 'hap',
     'Acts 2:38&rsquo;s own phrase, the text Scott preached at New Lisbon. Confessed by Orthodox, Catholic, Anglican and Lutheran Christians for sixteen centuries. Reaching for the original, we found ourselves holding the inheritance.', size='clamp(40px,8vmin,100px)')))

# ---------- X. A CURRENT VOICE ----------
A(QK('&ldquo;as we come up out of the waters of baptism with Jesus, we hear what he hears: &lsquo;This is my son, this is my daughter, this is the one who has the right to call me Father.&rsquo;&rdquo;',
     'Rowan Williams, <i>Being Christian</i> (2014), p. 6', 'A voice from outside our walls: Rowan Williams', 'none',
     'Archbishop of Canterbury, 2002&ndash;2012. Baptism as the Father&rsquo;s welcome spoken to you. Checked against the SPCK preview, 2026-12-01. Learning from Christians beyond our walls is itself our tradition (Lunenburg).'))

# ---------- XI. CANDOR ----------
A(CARD('Years later, the water itself<br>' + G('became a fence.'), 'Side path. The same doctrine later bred its own anxiety: was my baptism valid? Did I understand it rightly? John Thomas re-immersed Baptists who had not known baptism was for remission. In 1837 a woman in Lunenburg County, Virginia, read Campbell saying there were Christians among the Protestant parties, and wrote to ask how.', 'Side path &middot; Lunenburg'))
A(QK('&ldquo;Does the name of Christ or Christian belong to any but those who believe the gospel, repent, and are buried by baptism into the death of Christ?&rdquo;',
     'A sister in Lunenburg, Virginia, July 8, 1837 &middot; <i>Millennial Harbinger</i> (1837), p. 411', 'Her question', 'mh37',
     'Her letter also asks: &ldquo;Will you be so good as to let me know how any one becomes a Christian?&rdquo; Our own logic, turned into a fence: if baptism is the door, are the unimmersed outside?'))
A(QK('&ldquo;But who is a Christian? I answer, Every one that believes in his heart that Jesus of Nazareth is the Messiah, the Son of God; repents of his sins, and obeys him in all things according to his measure of knowledge of his will.&rdquo;',
     'Alexander Campbell, the Lunenburg letter &middot; <i>Millennial Harbinger</i> (1837), p. 411', 'His answer', 'mh37',
     'Just before: if there are no Christians among the sects, there have been none for centuries, &ldquo;and the gates of hell have prevailed against his church! This cannot be; and therefore there are Christians among the sects.&rdquo; (His own &ldquo;This cannot be.&rdquo;) Note &ldquo;according to his measure of knowledge.&rdquo;'))
A(QK('&ldquo;I cannot, therefore, make any one duty the standard of Christian state or character, not even immersion into the name of the Father, of the Son, and of the Holy Spirit&rdquo;',
     'Alexander Campbell, the Lunenburg letter &middot; <i>Millennial Harbinger</i> (1837), p. 412', 'Not even immersion', 'mh37',
     'He goes on: nor &ldquo;in my heart regard all that have been sprinkled in infancy without their own knowledge and consent, as aliens from Christ and the well-grounded hope of heaven.&rdquo; The man who taught baptism for remission refuses to make it a fence.'))
A(QK('&ldquo;Should I find a Pedobaptist more intelligent in the Christian Scriptures, more spiritually-minded and more devoted to the Lord than a Baptist, or one immersed on a profession of the ancient faith, I could not hesitate a moment in giving the preference of my heart to him that loveth most.&rdquo;',
     'Alexander Campbell, the Lunenburg letter &middot; <i>Millennial Harbinger</i> (1837), p. 412', 'Him that loveth most', 'mh37',
     'Pedobaptist: one who baptizes infants. &ldquo;Did I act otherwise, I would be a pure sectarian, a Pharisee among Christians.&rdquo;'))
A(QK('&ldquo;It is the image of Christ the Christian looks for and loves; and this does not consist in being exact in a few items, but in general devotion to the whole truth as far as known.&rdquo;',
     'Alexander Campbell, the Lunenburg letter &middot; <i>Millennial Harbinger</i> (1837), p. 412', 'The image of Christ', 'mh37',
     'The sentence the class has heard all semester; here in its place, the close of his answer. Not exactness in a few items: general devotion to the whole truth as far as known.'))

A(QK('&ldquo;Ignorance is always a crime when it is voluntary; and innocent when it is involuntary.&rdquo;',
     'Alexander Campbell, the Lunenburg letter &middot; <i>Millennial Harbinger</i> (1837), p. 413', 'Mistakes', 'mh37',
     'Just before: &ldquo;Many a good man has been mistaken.&rdquo; &ldquo;John Bunyan and John Newton were very different persons, and had very different views of baptism&hellip; yet they were both disposed to obey, and to the extent of their knowledge did obey the Lord in every thing.&rdquo; The same God who will not keep the willing waiting does not condemn the honestly mistaken.'))
# ---------- XII. HOMECOMING, 1831 ----------
# Today's ideas (Micah, 2026-12-05): welcome, assurance, priesthood. Chapter 9's format: "Idea k of 3" where each lands, then all three.
IDEAS = [
    ('The immediacy of baptism<br>' + G('is the immediacy of God&rsquo;s welcome.'),
     'Not hurry because God is strict; now, because God is ready. The father who ran; Scott&rsquo;s &ldquo;that same hour&rdquo;; the torches at Slate Creek. No one is kept from what they can do.'),
    ('Baptism is God&rsquo;s assurance:<br>' + G('a promise to rest on.'),
     'Campbell: &ldquo;as certain as I am that Jesus is the Messiah, so certain am I that all my former sins were remitted in immersion.&rdquo; Luther: &ldquo;Nevertheless I am baptized.&rdquo; The Creed: one baptism for the remission of sins.'),
    ('Baptism<br>' + G('confers priesthood.'),
     'Campbell: the water is the priest&rsquo;s washing; the baptized are &ldquo;kings and priests to God,&rdquo; with a right to break the loaf. God takes your yes, however small, and makes it a priest&rsquo;s.'),
]
def IDEA(k):
    h, n = IDEAS[k - 1]
    return ('<section class="slide idea room"><div class=eyebrow>Idea %d of %d</div><h2 style="max-width:none">%s</h2><aside class=notes>%s</aside></section>' % (k, len(IDEAS), h, n))
A('<section class="slide room"><div class=eyebrow>Three ideas</div>'
  '<div class="litany ideasum" style="text-align:left;gap:1vmin;margin-top:2vmin">'
  + ''.join('<div class="no frag" style="font-size:clamp(30px,5.6vmin,70px)"><span style="color:var(--gold);display:inline-block;width:1.6em">%d.</span>%s</div>' % (n, h.replace('<br>', ' ')) for n, (h, _) in enumerate(IDEAS, 1))
  + '</div><aside class=notes>Three clicks. The map of what follows: three things the water meant. Welcome, assurance, priesthood; we take them one at a time.</aside></section>')
A('<section class="slide room"><div class=eyebrow>Today&rsquo;s ideas</div>'
  '<div class="litany ideasum" style="text-align:left;gap:1vmin;margin-top:2vmin">'
  + ''.join('<div class=no style="font-size:clamp(30px,5.6vmin,70px)"><span style="color:var(--gold);display:inline-block;width:1.6em">%d.</span>%s</div>' % (n, h.replace('<br>', ' ')) for n, (h, _) in enumerate(IDEAS, 1))
  + '</div><aside class=notes>All three together. No one is condemned for what they cannot do; no one is kept from what they can do. God won&rsquo;t force you, and he will not deny you. God takes your yes, however small, and makes it a priest&rsquo;s.</aside></section>')
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>Prompts: Where do we still ask people for proof of an inner experience before they fully belong? What is the modern mourners&rsquo; bench? When has the church kept someone waiting whom God had already received?</aside>',
         w3b.pick('&#9670; for discussion', 0), flags=re.S).replace('&#9670; for discussion', '&#9670; for discussion &middot; Chapter 10', 1))
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>The site: stone-campbell.micahredding.com. Today&rsquo;s sources: Williams, <i>Life of Elder John Smith</i> (1870); Baxter, <i>Life of Elder Walter Scott</i> (1874); Hayden, <i>Early History of the Disciples in the Western Reserve</i> (1875); Campbell, <i>Christian Baptist</i> (1827), <i>Millennial Harbinger</i> (1830, 1837), <i>Christian System</i>; Luther, <i>Large Catechism</i>; Rowan Williams, <i>Being Christian</i>.</aside>',
          w3b.pick('stone-campbell.micahredding.com'), flags=re.S).replace('<h2 class=url>stone-campbell.micahredding.com</h2>',
          '<h2 class=url style="letter-spacing:.02em"><span style="color:var(--gold)">stone-campbell</span><span style="color:#ede4d3;opacity:.75">.micahredding.com</span></h2>', 1))
A(BLACK)

# ---------- ADDED 2026-12-03 (Micah: "the practical use"; "assurance is agency") ----------
A(QK('&ldquo;Now all christians being made priests to God, and made to worship in the place where the Jewish priests stood&rdquo;',
     CB28, 'The priest&rsquo;s washing', 'cb5',
     'Campbell reads baptism as the laver: the basin between the altar and the holy place, where the priests washed before going in. Immersion &ldquo;stands in the same place in the christian temple&rdquo; (Hebrews 10:22, &ldquo;our bodies washed with pure water&rdquo;). The water is a priest&rsquo;s washing.'))
A(QK('&ldquo;Nearly every convert became a preacher either in public or private&rdquo;',
     BAX + ', p. 183', 'The Western Reserve, 1828', 'bax',
     'The feeble step became a priest&rsquo;s step. Ordinary people, waiting a year before, now teaching, exhorting, baptizing.', size='clamp(40px,8vmin,100px)'))

def SECT(n, title, sub, note):
    return ('<section class="slide breath sect"><div class=eyebrow>%s</div><h1>%s</h1><div class=table-line></div>'
            '<h2 style="max-width:none;color:var(--gold);font-style:italic;font-size:clamp(32px,6.2vmin,78px);margin-top:3vmin">%s</h2><aside class=notes>%s</aside></section>' % (n, title, sub, note)).replace('<h2 style="max-width:none;color:var(--gold);font-style:italic;font-size:clamp(32px,6.2vmin,78px);margin-top:3vmin"></h2>', '')


# ---------- ADDED 2026-12-03 (Micah: "Agency -> Priesthood"; lean on Campbell's baptism as priesthood; personal implications at the end) ----------
# ---------- ADDED 2026-12-05 (Micah: seven sections; Scott at the bench; the waiting) ----------
A(QK('&ldquo;O Lord! here are sinners desiring to be converted; Lord, they can not convert themselves; O Lord, we can not convert them. No one, O Lord, can convert them but thyself;&rdquo; &hellip; <span style="color:var(--gold)">&ldquo;and now, Lord, why don&rsquo;t you do it?&rdquo;</span>',
     'A minister praying over the mourners, as Baxter heard him &middot; ' + BAX + ', p. 19', 'A prayer at the altar', 'bax',
     'Baxter saw it himself at a revival: &ldquo;the penitents were evidently willing to be saved, but the blessing they were seeking, and which their spiritual guides taught them to expect, was denied.&rdquo; Between the two parts: &ldquo;and then, changing his tone of voice, added.&rdquo; Baxter: such endings were uncommon, but the feeling behind them &ldquo;was almost universal.&rdquo;'))
A(QK('&ldquo;Yet who in those days, having discovered this &hellip; had ventured to apply this truth to the relief of mourning sinners?&rdquo;',
     HAY + ', p. 69', 'Who had ventured?', 'hay',
     'Hayden&rsquo;s question, before the meeting at Braceville, Ohio, in 1827: after the services Scott, Adamson Bentley, William Osborne and Atwater walked out together, and Osborne asked Scott &ldquo;if he had ever thought that baptism in the name of the Lord was for the remission of sins?&rdquo; &ldquo;Theory before practice: yet practice is often tardy and tremulous.&rdquo;'))

# ---------- ADDED 2026-12-05 (Micah: tighten Waiting and the Mourners' Bench; Applegate and Coleman) ----------
A(QK('&ldquo;I can do nothing but wait; if I am to be lost, I can but fulfill my destined doom.&rdquo;',
     'John Applegate, as Hayden gives it &middot; ' + HAY + ', p. 276', 'Applegate', 'hay',
     'Hayden&rsquo;s rendering of his answer when someone spoke to him of Jesus&rsquo; invitation: &ldquo;Yes, but I know not the way&mdash;&hellip;&rdquo; He believed the invitation was &ldquo;for the elect alone; I may not be one; I dare not stir to go.&rdquo; At last, in March 1818, &ldquo;He gave in his experience, was received by the vote of the church,&rdquo; and was baptized. Hayden: &ldquo;Yet how much of needless torture might have been saved him.&rdquo; (pp. 276&ndash;277)'))
A(SIDEBG(QK('&ldquo;to take my little children on my knee, and to look upon them as they played in harmless innocence about me, and wonder which of them was to be finally and forever lost!&rdquo;',
     'Adamson Bentley, as Baxter gives it &middot; ' + BAX + ', p. 137', 'Bentley, remembering', 'bax',
     'Again, from Part I: the same father. His release is next, in the same speech.'), 'wilcox-adamson-bentley-nocap.jpg', left='-2vw', h=74))

def QLIST(eyebrow, items, cite, note, size='clamp(28px,5vmin,62px)', title=''):
    # quoted items, one per click: (label, words, key)
    rows = ''.join('<div class="frag" style="text-align:left;margin:0 0 2.4vmin"><span style="color:var(--gold);font-size:%s;display:inline-block;min-width:5.2em">%s</span>'
                   '<p class=bigquote style="display:inline;font-size:%s;line-height:1.3"><span class=q data-chk="%s">%s</span></p></div>' % (size, l, size, k, w) for l, w, k in items)
    t = '<h2 style="max-width:none;margin-bottom:3vmin">%s</h2>' % title if title else ''
    return ('<section class="slide"><div class=eyebrow>%s</div>%s<div style="max-width:88vw">%s</div><div class=cite style="margin-top:2vmin">%s</div>'
            '<aside class=notes>%s</aside></section>' % (eyebrow, t, rows, cite, note))
A(QLIST('Side path &middot; the tabernacle, as Campbell read it', [
    ('Altar', '&ldquo;Faith in the sacrifice of Christ, the antitype of the altar&rdquo;', 'cb5'),
    ('Laver', '&ldquo;Immersion, or the bath of regeneration, the antitype of the loutron, or the bath of purification&rdquo;', 'cb5'),
    ('Holy place', '&ldquo;Prayer, praise, and vocal worship, the antitype of the priests approaching the holiest of all&rdquo;', 'cb5')],
  CB28, 'Three clicks. In the tabernacle the priests passed the altar, washed at the laver (a basin of water), and went into the holy place. Campbell: Christian immersion &ldquo;stands in the same place in the christian temple&rdquo; that the laver stood in the Jewish one. Baptism is the priest&rsquo;s washing before going in.'))
A(QK('&ldquo;The people worshipped in the outer court, the priests officiated, at the same time, in the holy place&mdash;but we christians stand not in the outer court, but in the sanctuary.&rdquo;',
     CB28 + ' (his paraphrase of Hebrews 10)', 'Not in the outer court', 'cb5',
     'Campbell&rsquo;s paraphrase of Paul: the baptized, &ldquo;having had our bodies washed in clean water, in the bath of regeneration, we are now to draw near, with a true heart, in the full assurance of faith.&rdquo; Priesthood and assurance in one sentence (Hebrews 10:22).'))
A(QK('&ldquo;they have a right to meet in his name to break the loaf of blessing, to drink the cup of blessing, without the intervention of a mediator, priest, or prophet, consecrated by human hands.&rdquo;',
     'Alexander Campbell, <i>Millennial Harbinger</i> (1830), p. 368', 'What the priests may do', 'mh30',
     'Just before, the same sentence: &ldquo;so soon as they have believingly been immersed into the name of the Lord Jesus for the remission of their sins, they are all made sons and daughters, kings and priests to God,&rdquo; and so they have a right to meet&hellip; Sons and daughters: the ideal voiced, not yet extended to women at the table. Back to Chapter 6: who keeps the table. The baptized need no one consecrated between them and the loaf.'))
A(QK('&ldquo;By Baptism they share in the priesthood of Christ, in his prophetic and royal mission.&rdquo;',
     '<i>Catechism of the Catholic Church</i>, &sect;1268', 'The whole church says it too', 'none',
     'Also: &ldquo;Baptism gives a share in the common priesthood of all believers.&rdquo; Luther, 1520: whatever issues from baptism may boast that it is consecrated priest. Checked at vatican.va (database, One Baptism note 03). The difference: Rome keeps the altar for the ordained; we opened it.'))
A(LIST('The through-line', 'The movement would not&hellip;', [
    '&hellip;fence the table.', '&hellip;fence baptism.', '&hellip;believe in a God who ' + G('fenced his mercies.')],
  'Three clicks. The summation, before the ideas. The table: Cane Ridge, Glasgow, Brush Run. Baptism: Slate Creek and New Lisbon. And the third holds both of this morning&rsquo;s cannots: a decree that might damn a child, a door that kept the willing waiting. Next: the three ideas.',
  'clamp(38px,7vmin,90px)', '3vmin'))
A(WITHBG(CARD('First the table.<br>' + G('Now the water.'),
  'The same fence. At Cane Ridge (Chapter 1) the elders examined you and handed you a token before you could come to the table; Alexander gave his token back in Glasgow (Chapter 5). The mourners&rsquo; bench churches put the same examination at the water: no approved experience, no baptism; no baptism, no table, no membership. They fenced baptism, and with it the whole church. Stone had taken the fence down at the table by calling sinners simply to come; Smith and Scott took it down at the water. A Scottish communion token, 1750.', 'The same fence'),
  'recap-communion-token-1750.jpg', .3))
A(BIGQ(K(Q('&ldquo;to open the gates of admission into the Church as wide as the gates of heaven&rdquo;',
     'Alexander Campbell, November 1810 &middot; in Richardson, <i>Memoirs of Alexander Campbell</i>, vol. 1', 'The gates of admission'), 'rich2'), 'clamp(38px,8.4vmin,106px)', '26ch') +
  N('Chapter 5: his own line, eighteen years before Slate Creek, said against making infant baptism a term of communion. The movement had already said it of the table. Now it would be true at the water: Campbell, 1827, &ldquo;no right, no law, nor precedent for putting off an applicant for one single day.&rdquo;'))

_ALL = S[:]
def P(anchor):
    hits = [x for x in _ALL if anchor in x]
    if len(hits) > 1:   # prefer the slide that shows the phrase, not one that only mentions it in its notes
        hits = [x for x in hits if anchor in re.sub(r'<aside.*?</aside>', '', x, flags=re.S)]
    assert len(hits) == 1, (anchor, len(hits))
    return hits[0]
def ST(html, note, eyebrow=''):
    # a story card (Micah, 2026-12-04): the narrative in plain words between the quotations
    return CARD(html, note, eyebrow)
def CAN(k):
    return [x for x in _ALL if ('This cannot be.' if k == 1 else 'This cannot be:') in x][0]

S = [_ALL[0],
     P('Which image depicts baptism?'), P('Story does the work.'), P('NoCreedButChrist.org'), P('<h1>A Church Called Liberty</h1>'),
     P('Our first story'), ST('One evening, his wife Anna went out<br>' + G('to sing to a dying neighbor.'), 'Smith was away, riding out to preach. A dying neighbor sent for Anna, &ldquo;for Mrs. Smith had a sweet voice, and sang, with pathos, all the melodies of the Church&rdquo; (Williams p. 100). She took the baby; the older children stayed home with her brother and a younger sister.', 'January 7, 1815'), P('fallen asleep in each other'), P('Was it Eli?'), P('A father rides home'), P('our babies are glorified'), ST('He had preached it himself.', 'Smith had been a Baptist preacher for years, a Calvinist of the Philadelphia Confession. Next: what he preached about children who die.', 'A Baptist preacher'), P('What he had preached'),
     P('reprobation choked him'), P('A father in Ohio'), P('Adamson Bentley, before'), P('everlasting burnings'), P('could not accept the doctrine of <i>Infant Damnation'), P('raccoons make their homes'), CAN(1),
  SECT('Part II', 'Waiting', 'Willing to come, and told to wait', 'Smith&rsquo;s own ten months, then the others who waited, some for years.'),
     SIDEBG(ST('At nineteen, Smith wanted to come to Christ.<br>' + G('He prayed alone in a thicket, waiting for a sign.'), 'Williams pp. 58&ndash;59: &ldquo;he fled like a stricken deer to a dense thicket of spice-wood that grew near the house; there, with his face in the dust&hellip; he besought his father&rsquo;s God to save him.&rdquo; No bench here: a Baptist boy alone in the woods. The same waiting.', 'Stockton&rsquo;s Valley &middot; 1804'), 'smith-sartain-bg.jpg', .5), P('What he waited for'), SIDEBG(ST('One morning he felt it.<br>' + G('The next morning it was gone.'), 'One dawn in the thicket, exhausted, he felt peace: &ldquo;he seemed to pass in a moment from &lsquo;death unto life.&rsquo;&rdquo; His brother William: &ldquo;You are converted, John&hellip; you are converted at last!&rdquo; But after he had slept, the feeling was gone: &ldquo;His doubts returned, his conscience took up its burden again, and his dream of heaven was over.&rdquo; He begged his brother to tell no one: &ldquo;it was all a delusion, a lie.&rdquo; (Williams pp. 60&ndash;62)', 'In the thicket'), 'smith-sartain-bg.jpg', .5), P('I shall die and be lost forever'), P('one of the reprobate'), ST('To learn what the church wanted to hear,<br>' + G('he listened to others tell their experiences.'), 'Side path. Clear Fork church, a Saturday meeting.', 'Side path &middot; Clear Fork'), P('Clear Fork church'), P('Outside, at the crack in the logs'),
     ST('Some waited for years.', 'Two of them; then the list.', 'How long'), ST('R. L. Coleman went to the mourners&rsquo; bench day after day.<br>' + G('No assurance came.'), 'Albemarle County, Virginia, from age sixteen (about 1823). He sat at the Methodists&rsquo; bench &ldquo;in hopes of receiving that assurance of salvation he had been taught to expect.&rdquo; After a year or two he stopped going, &ldquo;still uncomforted and unhappy&rdquo; (Richardson II pp. 314&ndash;315). Under a tree he asked himself, &ldquo;Why am I not saved?&rdquo; He believed, and was willing; but &ldquo;he had no assurance that he was saved, and remained unable to give any reason why.&rdquo; When he was finally baptized, &ldquo;he was no sooner buried in baptism than he arose from the water with entirely new views and feelings&rdquo; (pp. 315&ndash;316).', 'Virginia'), ST('John Applegate was fifteen when the terror began.<br>' + G('He waited six years.'), 'Hubbard, Ohio, about 1812&ndash;1818. A Baptist boy under &ldquo;the most rigid school of Calvinism&rdquo; (Hayden p. 276).', 'Hubbard, Ohio'), P('I can but fulfill my destined doom'), P('twenty-six years; but'), P('How long?'), P('Side path &middot; three doors'),
     SIDEBG(ST('A young man at Cane Ridge<br>' + G('went looking for comfort in a book.'), 'Troubled by election, he asked a friend for help, and the friend handed him a book.', 'Cane Ridge, 1792'), 'david-purviance-engraved-nocap.jpg', .5), P('David Purviance</h2>'), P('What he read'), P('I dashed the book'), P('James B. Finley</h2>'), P('If I am one of the elect'), CANNOT(1, 'The second time. Waiting for a decree no one could read: this cannot be.'),
  SECT('Part III', 'The Mourners&rsquo; Bench', 'Kept at the door', 'The practice that kept them waiting, and the church that turned them away.'),
     P('Many people wanted to come'), P('How the mourners&rsquo; bench worked'), P('criminal at the bar'), P('The young, the poor, the ignorant'), SECT('The Mourners&rsquo; Bench', 'Something is wrong', '', 'A turn within Part III: the preachers themselves began to feel it. A minister who prays, then asks God why he doesn&rsquo;t act; Stone, late at night, &ldquo;Brethren, something must be wrong&rdquo;; Smith, mid-sermon, &ldquo;we are all in the dark.&rdquo; (Title from Smith&rsquo;s words, &ldquo;Brethren, something is wrong,&rdquo; Williams p. 146; Stone&rsquo;s were &ldquo;something must be wrong.&rdquo;)'), P('A prayer at the altar'),
     P('the Anxious Seat of the Presbyterians'), P('the anxious seat does now'), P('Stone, at the mourners&rsquo; bench'),
     ST('When Scott&rsquo;s converts asked to join,<br>' + G('the Baptists said no.'), 'Side path. Sharon, Ohio, 1828. They had believed and been baptized, but had told the church no experience.', 'Side path &middot; Sharon, Ohio, 1828'), P('why should the church reject'), ST('The church refused the new converts,<br>and moved to expel the men who stood with them.<br>' + G('One old man they wanted to keep.'), 'Sharon, Ohio, the June meeting, 1828. Thomas Campbell had pleaded with the church for three weeks. The case of the converts was decided &ldquo;not to receive them&rdquo;; then the men who favored the new teaching (George Bentley, the younger McCleary). They spared the elder McCleary &ldquo;on account of his age and the influence he possessed&rdquo;: &ldquo;we want you to stay with us: we have confidence in you yet&rdquo; (Baxter pp. 163&ndash;164). His answer is next.', 'Sharon, Ohio &middot; June 1828'), P('better men than I am'), ST('One Sunday in 1822,<br>' + G('Smith stopped in the middle of his sermon.'), 'Spencer&rsquo;s Creek, Kentucky, March 1822. Seven years after the fire.', 'Kentucky'), P('are all in the dark'), 
     CAN(2),
  SECT('Part IV', 'The Discovery of Baptism', 'Theory, then practice', 'Scott&rsquo;s search, from Pittsburgh to New York to New Lisbon.'),
     P('Our second story'), ST('He came to America at twenty-one,<br>' + G('and walked west over the mountains to Pittsburgh.'), 'Baxter pp. 35&ndash;36: a city boy from Edinburgh who &ldquo;had never seen a forest&rdquo;; he and a young companion sang psalms on the road at nightfall. He reached Pittsburgh on May 7, 1819.', 'May 1819'), ST('He taught in George Forrester&rsquo;s school.<br>' + G('Forrester immersed him.'), 'Forrester, a fellow Scot, made &ldquo;the Bible his only authority and guide in matters of religion&rdquo; (Baxter p. 37). Studying the New Testament together, Scott decided his infant sprinkling had been done to him, not obeyed by him. Forrester immersed him, and he joined Forrester&rsquo;s little church, which met in the courthouse (pp. 37&ndash;39, 45).', 'Pittsburgh'), ST('Then Forrester drowned in the Allegheny,<br>' + G('and the little church was Scott&rsquo;s to care for.'), 'Baxter pp. 45&ndash;46: he took on Forrester&rsquo;s widow and children, the school, and &ldquo;the stricken and bereaved church,&rdquo; and its needs &ldquo;called into activity those gifts for teaching and preaching for which he afterwards became so distinguished.&rdquo; He began to feel for the thousands still &ldquo;under the bondage of the system from which he had been emancipated&rdquo; (p. 46). Then a pamphlet arrived from New York.', 'Pittsburgh'),  ST('A small church in New York published a pamphlet:<br>' + G('baptism for the remission of sins.'), 'New York, 1820. A small congregation of Scotch Baptists, holding many of the Haldanes&rsquo; views (Chapter 5), &ldquo;in many respects, far in advance&rdquo; of the other churches (Baxter p. 46). The pamphlet reached Scott while he was teaching school in Pittsburgh.', 'New York &middot; 1820'), ST('Scott closed his school<br>' + G('and went to New York to learn from them.'), 'He had come to believe it from the New Testament himself. Here was a church that had said it in print.', 'Pittsburgh to New York'), ST('For them, it was ' + G('only a theory.'), 'He stayed three months: &ldquo;he found the practice of the church far in the rear of what he had been led to expect from the publication&rdquo; (Baxter p. 54), &ldquo;a sad disappointment.&rdquo; Baxter: &ldquo;We know of no more strongly marked instance of theory outrunning practice&rdquo; (p. 53). They believed baptism was for the remission of sins, and still made seekers wait; they could not see it as practical &ldquo;in the face of almost universal custom to the contrary.&rdquo; The author: the <i>Encyclopedia of the Stone-Campbell Movement</i> and <i>The Stone-Campbell Movement: A Global History</i> name Henry Errett (1788&ndash;1825), an Irish immigrant baptized into the little New York congregation in 1810 (Baxter says only that the congregation published it). J. S. Lamar, <i>Memoirs of Isaac Errett</i> (1893), calls him &ldquo;one of the forerunners&rdquo; who &ldquo;deserves to be better known.&rdquo; He died in 1825, two years before New Lisbon; his son Isaac, born in 1820, the pamphlet&rsquo;s year, became editor of the <i>Christian Standard</i>. How long the idea waited: Scott went to New York in 1821 (<i>Encyclopedia</i>, &ldquo;Scott, Walter&rdquo;; Baxter gives no year) and offered baptism at New Lisbon in November 1827, six years later; seven from the pamphlet.', 'What he found'), 
     P('Who had ventured?'), ST('In 1827 the Baptist churches of eastern Ohio<br>' + G('sent Scott out to travel among them.'), 'The Mahoning Baptist Association, on the Western Reserve, August 1827. A committee met &ldquo;to choose an evangelist to travel among the churches,&rdquo; and chose Scott, who was not even a member (Baxter p. 87). He left home &ldquo;dropping the bitterest tears he ever shed over his infant household&rdquo; (p. 102). His round of the Association&rsquo;s churches is the next part: New Lisbon in November, Warren that winter, Austintown in March 1828.', 'The Mahoning Association &middot; 1827'), ST('At New Lisbon, Scott preached it,<br>' + G('and offered it on the spot.'), 'New Lisbon, Ohio, November 18, 1827.', 'New Lisbon &middot; 1827'), P('Side path &middot; the five fingers'), ST('What New York had missed:<br>' + G('the practical use.'), 'The pamphlet described what baptism meant. Scott offered it, that same hour, to the person asking what to do. Baxter: the pamphlet set forth the design of baptism, &ldquo;the practical value of which even its authors did not seem to realize&rdquo; (p. 47). Scott&rsquo;s own phrase: &ldquo;a new advocacy, namely, immediate obedience.&rdquo;', 'The practical use'),
  SECT('Part V', 'Liberty', 'Set free', 'The people who had waited, and what it was like to be set free. Just the stories; what it meant comes after.'),
     WITHBG(ST('William Amend read Acts 2<br>' + G('late into the night.'), 'Hayden pp. 74&ndash;75: Amend, near New Lisbon, &ldquo;a worthy member of the Presbyterian Church,&rdquo; had &ldquo;long been convinced&rdquo; that the gospel &ldquo;was not now obeyed as it was preached by the apostles.&rdquo; He &ldquo;sometimes read and conversed to a late hour at night.&rdquo; His wife: &ldquo;William, you will never find any one that will agree with you on that subject.&rdquo; He: &ldquo;When I find any person preaching, as did the apostle Peter in the second chapter of Acts, I shall offer myself for obedience and go with him.&rdquo; Hayden: he &ldquo;was &lsquo;waiting for the consolation of Israel.&rsquo;&rdquo; Then, November 18, 1827, he walked in from the Presbyterian prayer meeting as Scott was finishing. Behind: the public square of New Lisbon, Henry Howe&rsquo;s engraving in <i>Historical Collections of Ohio</i> (1847), drawn about twenty years later.', 'Near New Lisbon &middot; 1827'), 'new-lisbon-howe-1847.jpg', .3, 'center 60%'), P('At home, near New Lisbon'), P('take God at his word'), P('Why have I been waiting so long'),
     ST('At Warren, Scott preached in the courthouse.<br>' + G('The next night, Bentley opened the church.'), 'Warren, Ohio, winter 1827&ndash;28. The pastor was Adamson Bentley, the father from Part I, who had talked through baptism for remission with Scott at Braceville. Scott expected &ldquo;a warm welcome&rdquo; and &ldquo;the earnest co-operation of its pastor&rdquo; (Baxter p. 129). When Scott had the preaching announced anyway, Bentley &ldquo;gave orders that the meeting-house should not be opened that night&rdquo; (p. 130). Scott, arriving: &ldquo;&lsquo;I have,&rsquo; said he, &lsquo;got the saw by the handle, and I expect to saw you all asunder&rsquo;&rdquo; (p. 130); Baxter: meaning that &ldquo;their creed and church articles must give way before the truth of God.&rdquo; Baxter pp. 130&ndash;131: an audience &ldquo;mainly of young people&rdquo; at the courthouse; Scott promised to tell them the next night &ldquo;something they had never heard before.&rdquo; The next day Bentley &ldquo;withdrew his opposition,&rdquo; and the meeting moved to the church. &ldquo;The prejudices of Bentley gave way&hellip; and he soon embraced heartily the truth which Scott presented.&rdquo; In five months the church at Warren doubled (p. 135).', 'Warren'), P('kept shut against Scott'), P('Bentley, remembering'), P('Release. The same father'),
     P('Thirty-four baptisms'), P('one thousand new converts'),
     ST('Back in Kentucky,<br>' + G('Smith stopped making people wait.'), 'From 1828 he baptized people the night they believed.', 'Kentucky &middot; 1828'), P('The brother who waited twenty-six years'), P('R. L. Coleman, at last'), P('ghostly sycamores'), ST('The old churches would not receive<br>the people he baptized.<br>' + G('So he gathered them into churches of their own.'), 'Williams p. 219: Smith now baptized &ldquo;without the consent of any church, and without even assuring himself, by the usual examination, that they had been born of the Holy Spirit.&rdquo; &ldquo;Disciples thus baptized without the usual evidence of conversion, not being received into some of the congregations, he encouraged them to meet together in their own houses&hellip;&rdquo; He organized churches at Sharpsburg (thirty-six members) and Owingsville (fifty), &ldquo;constituting them on the Scriptures alone,&rdquo; and the largest on Slate Creek. Next: its name.', 'Kentucky &middot; 1828'), P('called it Liberty'),
     P('Now the water.'), P('The gates of admission'), P('fenced his mercies.'),
  SECT('Part VI', 'What It Meant', 'Welcome &middot; Assurance &middot; Priesthood', 'Three things the water meant, one at a time; each ends in one of today&rsquo;s ideas.'),
     P('<div class=eyebrow>Three ideas</div>'),
  SECT('What It Meant', 'Welcome', '', 'First: God receives the sinner the moment he comes.'),
     P('that same hour will the Lord receive him'), P('Side path &middot; no waiting'), P('a great way off'), IDEA(1),
  SECT('What It Meant', 'Assurance', '', 'Second: a promise, not a feeling. Not a new doctrine: a lost one found. Luther had it; the Creed confesses it.'),
     P('Nevertheless I am baptized'), P('all my former sins were remitted'), P('Side path &middot; Campbell, on assurance'), P('one Baptism for the remission'), IDEA(2),
  SECT('What It Meant', 'Priesthood', '', 'Third: Campbell&rsquo;s explanation of baptism: it makes the believer a priest.'),
     P('The priest&rsquo;s washing'), P('Side path &middot; the tabernacle'), P('Not in the outer court'), P('What the priests may do'),
     ST('And the new converts<br>' + G('acted like priests.'), 'The Western Reserve, 1828.', 'What happened'), P('Nearly every convert became a preacher'), P('Side path &middot; Nancy'),
     P('The whole church says it too'), P('the right to call me Father'), IDEA(3), 
     P('Side path &middot; Lunenburg'), P('Her question'), P('His answer'), P('Not even immersion'), P('Him that loveth most'), P('The image of Christ'), P('innocent when it is involuntary'),
     P('Today&rsquo;s ideas'), P('for discussion &middot; Chapter 10'), P('stone-campbell</span>'), BLACK]
_d = [re.sub(r'<[^>]+>', ' ', x)[:70] for i, x in enumerate(S) if any(x is y for y in S[:i])]
assert not _d, _d
_left = [x for x in _ALL if all(x is not y for y in S)]
assert not _left, ['unplaced: ' + re.sub(r'<[^>]+>', ' ', x)[:80] for x in _left]
