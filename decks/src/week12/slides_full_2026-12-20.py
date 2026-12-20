# FROZEN COPY (Micah, 2026-12-20: "Keep this fuller one, as we worked on it, for the future."): the Chapter 12 source as of commit 2ce1da8. Not built; reference only.
# -*- coding: utf-8 -*-
# Chapter 12: All Those in Every Place (Sunday, December 20, 2026; probably the last session; we end by singing).
# Rebuilt 2026-12-14 to the fourth-pass outline (research/week12-outline-v4-priesthood-to-unity.md; Micah, 2026-12-13):
# the final session closes the class's open loops with a vision of what the Church of Christ is and could be.
# Singing is the lead-in; priesthood is the center and the future the angle; the arc is priesthood -> unity; the thesis:
# the Church of Christ is "all those in every place" (Proposition 1), and ours embodies that church's deepest values.
# Defaults taken where Micah had not chosen (2026-12-14): this title; a lead-in of about a dozen slides; the instrument split
# in the notes; Burlington in Part II; the room sings stanza 1 in the lead-in and the rest at the close.
# The deck as built before ("The People's Song", 2026-12-07/08) is kept in slides_peoples_song.py; the first draft in slides_draft1.py.
# Research: stone-campbell-database, 10 Research Projects/The Whole Church Sings/ (08-19).
# Build:  python3 decks/src/week12/build_sources.py && python3 decks/src/week12map/build.py  ->  decks/chapter12.html
# Quotations: every quote slide carries data-chk=<source key>; python3 decks/src/week12/check_quotes.py.
import importlib.util, os, re

_H = os.path.dirname(os.path.abspath(__file__))
def _load(name, rel):
    spec = importlib.util.spec_from_file_location(name, os.path.join(_H, '..', rel))
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
w10 = _load('w10slides', 'week10/slides.py')
w9, w8, w4, w3b = w10.w9, w10.w8, w10.w4, w10.w3b
C, CARD, G, BLACK, Q, N = w4.C, w4.CARD, w4.G, w4.BLACK, w8.Q, w8.N
PATDEFS, CHRISTENDOM_CSS = w8.PATDEFS, w8.CHRISTENDOM_CSS
QK, LIST, BIGQ, K = w8.QK, w8.LIST, w8.BIGQ, w8.K
PORTRAIT, WITHBG, SIDEBG, SECT = w9.PORTRAIT, w9.WITHBG, w10.SIDEBG, w10.SECT
have = w9.have

PUBLIC = os.environ.get('CH12_PUBLIC') == '1'

HAY = 'A. S. Hayden, <i>Early History of the Disciples in the Western Reserve</i> (1875)'
LAM2 = 'J. S. Lamar, <i>Memoirs of Isaac Errett</i>, vol. 2 (1893)'
DAV = 'Robert Davidson, <i>History of the Presbyterian Church in Kentucky</i> (1847)'
KEACH = 'Benjamin Keach, <i>The Breach Repaired in God&rsquo;s Worship</i> (1691)'
WIL = 'J. A. Williams, <i>Life of Elder John Smith</i> (1870)'
E70 = 'Isaac Errett, <i>Christian Standard</i>, April 30, 1870 &middot; in ' + LAM2
OURS = ' &middot; our translation'

def ST(html, note, eyebrow=''):
    return CARD(html, note, eyebrow)
def PERSON(img, name, line, note, eyebrow='', h='66vh'):
    if have(img):
        return PORTRAIT(img, name, line, note, eyebrow=eyebrow, h=h, frame=False)
    return CARD(name + '<div class=sub style="margin-top:2vmin">' + line + '</div>', note, eyebrow)
def SIDE(slide, img, dim=.5, h=100):
    return SIDEBG(slide, img, dim, h=h) if have(img) else slide
def BG(slide, img, dim=.3, pos='center'):
    return WITHBG(slide, img, dim, pos) if have(img) else slide
def GOLDQ(t):
    return '<span style="color:var(--gold)">%s</span>' % t
def THREE(lit, note, eyebrow='Three gifts'):
    # the three democratizations, the current one lit (Micah, 2026-12-07)
    words = ['The Book', 'The Prayer', 'The Song']
    rows = ''.join('<div class=no style="font-size:clamp(44px,9vmin,118px);line-height:1.15;%s">%s</div>'
                   % ('color:var(--gold)' if i == lit else ('opacity:.35' if lit is not None else ''), w) for i, w in enumerate(words))
    return ('<section class="slide room"><div class=eyebrow>%s</div><div class=litany style="text-align:left;gap:1vmin">%s</div>'
            '<aside class=notes>%s</aside></section>' % (eyebrow, rows, note))

S = []
A = S.append
def HIDE(slide): pass
w11 = _load('w11slides', 'week11/slides.py')
def BORROW(mod, text, note_add=''):
    # an earlier chapter's slide as taught (its quotation checked there); edit mode will not change it here
    for s in mod.S:
        if text in s:
            return s.replace('<aside class=notes>', '<aside class=notes>' + note_add + ' ', 1) if note_add else s
    raise KeyError(text)
def MARK(tag, slide):   # an invisible anchor for the map build (data-a=tag on the section)
    return slide.replace('<section ', '<section data-a=%s ' % tag, 1)
def BULLETS(eyebrow, items, note, size='clamp(30px,7.2vmin,96px)'):   # Chapter 11's helper: gold bullets, one item per click
    bul = '<span style="display:inline-block;width:1.1em;text-indent:0;color:var(--gold)">&bull;</span>'
    return LIST(eyebrow, '', [bul + it for it in items], note,
                size=size + ';padding-left:1.1em;text-indent:-1.1em;line-height:1.2', gap='3.2vmin').replace('<h2 style="max-width:none"></h2>', '')
AC = 'acold-engraving-oval.jpg'; TC = 'tcampbell-oval.png'
DA = 'Thomas Campbell, <i>Declaration and Address</i> (1809)'
RICH = 'Robert Richardson, <i>Memoirs of Alexander Campbell</i>, vol. 1 (1868)'

# ---------- OPENING ----------
A(w3b.S[0])   # the class title

# ---------- THE OPENING (Micah, 2026-12-15): "this week I open by playing the recording of him in space, saying with love from the moon,
# it includes Christ's greatest commands. I then say the class started with Cane Ridge communion service, and last week I closed with
# Victor Glover taking communion in the space station. That will lead in to the rest of the discussion." ----------
A(w11.SIDE(CARD('Victor Glover,<br>' + G('from the moon.'),
  'Play the recording: &ldquo;Victor Glover&rsquo;s beautiful message from the other side of the moon | Artemis II,&rdquo; YouTube (All-Season channel), https://www.youtube.com/watch?v=p3QK4Q2219E (Micah, 2026-12-16). Artemis II, April 2026: Glover, a member of the Churches of Christ, piloted the first crewed flight around the moon in 53 years. His words on the slide are left out on purpose: the transcripts are secondhand. As quoted: &ldquo;To all of you down there on Earth and around Earth&hellip; we love you from the moon&rdquo; (<i>Christian Chronicle</i> editorial, Apr. 21, 2026). On Easter Sunday, to CBS News, as Bobby Ross Jr. quotes him (&ldquo;Love From The Moon: Artemis II Pilot Touts Jesus&rsquo; Greatest Command,&rdquo; <i>Religion Unplugged</i>, Apr. 10, 2026): &ldquo;love God with all that you are&rdquo;; &ldquo;you&rsquo;re on a spaceship called Earth that was created to give us a place to live&rdquo;; &ldquo;just trust me: You are special.&rdquo; Check the clip against these before class. Photo: NASA official portrait (Chapter 11).', 'Artemis II &middot; April 2026'), w11.GLOVER_OFFICIAL))
A(BG(CARD('This class began at Cane Ridge,<br>' + G('at the communion table.'),
  'Chapter 1: August 1801, the sacramental meeting at Cane Ridge, Kentucky, where Presbyterians, Methodists and Baptists came to one table, and where Stone heard &ldquo;men, women and children declaring the wonderful works of God.&rdquo;', 'Where we began'), 'camp-meeting.jpg', .25))
A(w11.FULLBG(CARD('Last week we ended with communion<br>' + G('on the space station.'),
  'Chapter 11&rsquo;s close: Glover on the International Space Station, 2020&ndash;21, with the communion cups he sent up: &ldquo;not because of where I am, but because of who I am&rdquo; (<i>Christian Chronicle</i>, June 14, 2023). Not on Artemis II: no source says he took it there. From Cane Ridge to orbit: the same table, served by the people. That leads into this morning.', 'Last week'), w11.GLOVER, .24))

def _quiz_img():
    for n in ('shape-notes-rudiments.jpg', 'shape-notes.jpg'):
        if have(n):
            return '<img src="%s" alt="" style="max-height:60vh;max-width:84vw;object-fit:contain;border:1px solid rgba(201,162,74,.55);filter:sepia(.15)">' % w9.b64(n)
    return ''
A('<section class="slide"><div class=eyebrow>Quiz</div>'
  '<h2 style="max-width:none;font-size:clamp(40px,7.4vmin,94px)">What are these?</h2>'
  '<div style="display:flex;justify-content:center;margin-top:2vmin">' + _quiz_img() + '</div>'
  '<div class=sub style="margin-top:2vmin">Extra points if you can sing this.</div>'
  '<aside class=notes>From <code>quizzes.md</code>. Shape notes: the rudiments page of <i>The Southern Harmony</i> (1847): &ldquo;the me is a diamond, faw is triangle, sol is round, and law is square.&rdquo; Four shapes, so people who could not read music could sight-read four parts. Our churches&rsquo; gospel songbooks used seven shapes (do, re, mi&hellip;); same idea. Hold the answer: the singing schools taught everyone to sing their part.</aside></section>')

# hidden 2026-12-15: the opening now recaps with Cane Ridge and Glover (Micah)
HIDE(CARD('Last week: Science &amp; Reason<br>' + G('When the church stops giving reason its voice, reason finds a way.'),
  'Recap of Chapter 11 (December 13). Our movement as a child of the Enlightenment, and Benedict: &ldquo;the Enlightenment is of Christian origin.&rdquo; We pick that thread up again in Part II.', 'Recap'))

A('<section class="slide" data-a=title><div class=eyebrow>Our Wild Democracy &middot; Chapter 12</div>'
  '<h1>All Those in Every Place</h1><div class=table-line></div>'
  '<div class=sub>One priesthood, one church</div>'
  '<aside class=notes>Our last session. This morning we close the loops the class left open, with a vision of what the Church of Christ is and could be. Singing leads in; priesthood is the center; unity is where it goes. The title is Thomas Campbell&rsquo;s Proposition 1: the Church of Christ is &ldquo;all those in every place that profess their faith in Christ.&rdquo; We end by singing.</aside></section>')

# ---------- LEAD-IN: who may have the Word in their own mouth? ----------
# Micah, 2026-12-18: "I don't think we'll do the lead-in. It might become a side path." (side path 'Who may have the Word?' off the title)
A(CARD('Who may have the Word<br>' + G('in their own mouth?'),
  'Side path (Micah, 2026-12-18). The morning&rsquo;s first question. For most of Christian history, ordinary believers did not read the Bible for themselves, did not pray the service in their own tongue, and did not sing in church. Three short stories: a boy who wanted to read, a crowd that sang, a church that stood in a ring.', 'This morning'))
# hidden 2026-12-14: lead-in shortened to about six slides (side session's suggestion, forwarded by Micah); its context is in the next slide's notes
HIDE(ST('Chelmsford, England, about 1538.<br>' + G('Poor men read the New Testament aloud at the back of the church.'),
  'William Maldon&rsquo;s own account, written years later (Pollard, <i>Records of the English Bible</i>, 1911, pp. 268&ndash;271, from BL Harley MS 590): they &ldquo;dyd syt redyng in lower ende of chvrche, &amp; manye wolde floke abovte them to here theyr redyng.&rdquo; Maldon was a boy. His father dragged him away from the listeners to say the Latin matins with him.', 'The Book'))
A(QK('&ldquo;then thovghte I, I will learne to read engelyshe, &amp; then will I haue the newe testament &amp; ' + GOLDQ('read ther on myselfe') + '&rdquo;',
     'William Maldon, about 1538 &middot; Pollard, <i>Records of the English Bible</i> (1911)', 'Chelmsford, about 1538', 'mald',
     'Story first: poor men sat at the back of the church in Chelmsford reading the New Testament aloud (&ldquo;manye wolde floke abovte them to here theyr redyng&rdquo;); a boy, William Maldon, listened until his father dragged him off to the Latin matins. He and his father&rsquo;s apprentice &ldquo;layed our mony to gether, &amp; bought the newe testament in engelyshe, &amp; hydde it in our bedstrawe.&rdquo; Asked who his schoolmaster was: &ldquo;I have no scholmaster but god.&rdquo; His father beat him and put a halter round his neck; his mother pulled him off. Years later: &ldquo;I troste he hath forgeuen them.&rdquo; (OCR reads &ldquo;leame&rdquo; and &ldquo;1&rdquo; for &ldquo;learne&rdquo; and &ldquo;I&rdquo;.) The Bible in every hand: Chapter 3.', size='clamp(40px,8.4vmin,108px)', width='26ch'))
A(SIDE(QK('&ldquo;For who doubts that these were once ' + GOLDQ('the voices of the whole people,') + ' which now the choir alone sings?&rdquo;',
     'Martin Luther, <i>Formula Missae</i> (1523)' + OURS, 'The song taken away', 'none',
     'He meant the chants at the Gradual, the Sanctus and the Agnus Dei, and wanted German songs for the people there. The sentence ends &ldquo;or answers to the bishop&rsquo;s blessing.&rdquo; Latin (WA 12, p. 218): &ldquo;Quis enim dubitat, eas olim fuisse voces totius populi, quae nunc solus Chorus cantat vel respondet Episcopo benedicenti?&rdquo; Not a decree: a slow drift, as the Latin went unheard. Recovery, not invention. Checked by eye against the Latin.'), 'luther-cranach-1526.jpg'))
# hidden 2026-12-14: lead-in shortened to about six slides (side session's suggestion, forwarded by Micah); its context is in the next slide's notes
HIDE(BG(ST('London, 1559&ndash;60.<br>' + G('The exiles come home from Geneva, singing.'),
  'Elizabeth has been queen for a year. A diarist, Henry Machyn, September 1559: the new morning prayer began at St Antholin&rsquo;s &ldquo;after Geneve fassyon&rdquo;, the bell rung at five in the morning, &ldquo;men and women all do syng, and boys.&rdquo; Then it spread to Paul&rsquo;s Cross, the open-air pulpit in the churchyard of old St Paul&rsquo;s. Picture: a woodcut of a sermon at Paul&rsquo;s Cross, from Offor&rsquo;s 1836 edition of Tyndale&rsquo;s New Testament.', 'The Song'), 'pauls-cross-woodcut-1836.jpg', .3))
A(SIDE(QK('&ldquo;You may now sometimes see at Paul&rsquo;s cross, after the service, ' + GOLDQ('six thousand persons, old and young, of both sexes, all singing together') + ' and praising God.&rdquo;',
     'Bishop John Jewel to Peter Martyr, March 5, 1560 &middot; <i>Zurich Letters</i> (Parker Society), p. 71', 'London, 1560', 'jew',
     'Elizabeth a year on the throne; the exiles home from Geneva. Henry Machyn, September 1559: the new morning prayer at St Antholin&rsquo;s &ldquo;after Geneve fassyon&rdquo;, &ldquo;men and women all do syng, and boys.&rdquo; Paul&rsquo;s Cross: the open-air pulpit in the churchyard of old St Paul&rsquo;s. It began &ldquo;in only one little church in London.&rdquo; What did they sing? Metrical psalms in English, to tunes anyone could learn. Jewel again: &ldquo;This sadly annoys the mass-priests, and the devil&hellip; their kingdom is weakened and shaken at almost every note.&rdquo; Next: we sing the first stanza of the psalm they sang.'), 'jewel-portrait.jpg'))
PS100 = [
    ('All people that on earth do dwell,', 'Sing to the Lord with cheerful voice;', 'Him serve with fear, his praise forth tell,', 'Come ye before him and rejoice.'),
    ('The Lord, ye know, is God indeed;', 'Without our aid he did us make;', 'We are his flock, he doth us feed,', 'And for his sheep he doth us take.'),
    ('O enter then his gates with praise,', 'Approach with joy his courts unto;', 'Praise, laud, and bless his name always,', 'For it is seemly so to do.'),
    ('For why? the Lord our God is good,', 'His mercy is for ever sure;', 'His truth at all times firmly stood,', 'And shall from age to age endure.'),
]
def _verse(lines, eyebrow, note, key):
    return K('<section class="slide room"><div class=eyebrow>%s</div>'
             '<p class=bigquote style="font-size:clamp(40px,8vmin,104px);line-height:1.3;max-width:none;text-align:left"><span class=q>%s</span></p>'
             '<aside class=notes>%s</aside></section>' % (eyebrow, ' <br>'.join(lines), note), key)
# Micah, 2026-12-18: "I don't think we'll sing together in class."
HIDE(_verse(PS100[0], 'We sing &middot; Psalm 100 &middot; William Kethe, 1561 &middot; Old Hundredth',
  'Stand and sing stanza 1 (Micah&rsquo;s choice whether to stand). This is the kind of song the six thousand sang: Kethe&rsquo;s Psalm 100, first printed in 1560&ndash;61, to the Genevan tune we call Old Hundredth. We sing the rest at the end. &ldquo;All people&rdquo;: hold the phrase; it comes back as &ldquo;all those in every place.&rdquo;', 'ps100'))
# hidden 2026-12-14: lead-in shortened to about six slides (side session's suggestion, forwarded by Micah); its context is in the next slide's notes
HIDE(SIDE(QK('&ldquo;' + GOLDQ('the whole Church is that spiritual Priesthood') + '&rdquo;',
     KEACH, 'Why everyone sings', 'keach',
     'Benjamin Keach, Baptist pastor in Southwark, answering a man who said only some may sing (David&rsquo;s psalms were &ldquo;limited to the Levites&rdquo;). Keach: rather an argument for singing &ldquo;by the whole Church; for the whole Church is that spiritual Priesthood, to offer up spiritual Sacrifices acceptable to God by Jesus Christ&rdquo; (1 Peter 2:5). His church voted in 1691 to sing every Lord&rsquo;s Day: &ldquo;almost every ones Hand was up for it.&rdquo;', size='clamp(48px,10vmin,128px)', width='18ch'), 'keach-portrait.jpg'))
# hidden 2026-12-14: lead-in shortened to about six slides (side session's suggestion, forwarded by Micah); its context is in the next slide's notes
HIDE(ST('Austintown, Ohio, 1828.<br>' + G('A new church is formed on the green.'),
  'Walter Scott&rsquo;s preaching on the Western Reserve (Chapter 10). A. S. Hayden, who was there: &ldquo;After a discourse in the house, we were called out upon the green in front of it.&rdquo;', 'Our people'))
A(QK('&ldquo;each member, with his right hand clasping the left of the one next him, so stood, that he could ' + GOLDQ('see all the rest') + '&rdquo;',
     HAY + ', p. 132', 'Austintown, Ohio, 1828', 'hay',
     'A new church formed on the green after Walter Scott&rsquo;s preaching (Chapter 10); Hayden was there. &ldquo;Here all the disciples, one hundred and ten in number, were disposed in a large circle.&rdquo; Then &ldquo;Lo! he comes, with clouds descending,&rdquo; a Methodist hymn, &ldquo;was sung with raptures of joy. So began the church of Austintown.&rdquo; No one in front; everyone facing everyone. OCR: &ldquo;airthe.&rdquo;', size='clamp(40px,8.4vmin,108px)', width='26ch'))
A(SIDE(QK('&ldquo;Are they priests? Jesus is their High Priest; the church is their temple; the Saviour is their altar; ' + GOLDQ('their songs, their praises are incense ascending to heaven') + '&rdquo;',
     'Alexander Campbell, <i>Millennial Harbinger</i> Extra (1833), p. 350', 'Singing is what priests do', 'mh33',
     'Keach had said it in 1691: &ldquo;the whole Church is that spiritual Priesthood&rdquo; (<i>The Breach Repaired</i>; his church voted to sing every Lord&rsquo;s Day). From his essay on the kingdom of heaven, later in <i>The Christian System</i> (1839, where it is punctuated &ldquo;the church, their temple&rdquo;). The sentence goes on: &ldquo;and their oblations to the poor, their works of love, are sacrifices most acceptable to God.&rdquo; Back to the quiz: the singing schools and their shape notes taught everyone to sing their part. (OCR &ldquo;Jesusis&rdquo;, &ldquo;18&rdquo; for &ldquo;is&rdquo;.)'), AC))
A(CARD('Singing is what priests do.<br>' + G('How did we become a church of priests?'),
  'The turn from the lead-in. The answer begins with what we set out to be: a unity movement.', 'The turn'))

# ---------- PART I. A UNITY MOVEMENT (Micah's summation, 2026-12-14) ----------
# "We started out as a unity movement, and unity is defined by what you're willing to sacrifice for that unity. We were not,
# as it turned out, willing to sacrifice radical freedom of conscience, nor the priesthood of all believers."
# ---------- THE SHAPE OF ALL THE STORIES (Micah, 2026-12-18): "Another way of leading into the identity statement. Keep this and
# the other one, both, for now. This becomes its own section. 1 and 2 are a slide each." His words in full:
# research/week12-outline-v4-priesthood-to-unity.md, "A second way in (2026-12-18)". One slide per numbered point. ----------
_W = 'Micah (2026-12-18): '
A(MARK('sec-shape', SECT('A second way in', 'The Shape of All the Stories', 'From singing to who we are',
  'Micah (2026-12-18): another way of leading into the identity statement; both kept for now. Three parts: the story of singing, if I had told it; the shape of all the stories; what is the Church of Christ? The first way in (Parts I&ndash;III and the thesis) follows.')))
# The story of singing, if I had told it
A(CARD('A long historical movement<br>' + G('toward democratizing the means of worship.'),
  _W + '&ldquo;There&rsquo;s a long historical movement towards democratization of the means of worship.&rdquo; The story of singing, if I had told it.', 'The story of singing'))
A(LIST('The story of singing', 'Three moves', [
    '<span style="color:var(--gold)">1.</span> ' + G('Bibles in every language:') + ' the Reformation; Campbell&rsquo;s own modern-language translation; ours today.',
    '<span style="color:var(--gold)">2.</span> ' + G('The liturgy opened to the people:') + ' open-sourced, as in the Book of Common Prayer, or made simple enough for all to take part.',
    '<span style="color:var(--gold)">3.</span> ' + G('Singing back in the people&rsquo;s voice:') + ' new hymns, harmony, songs the people could sing and understand.'],
  'Three clicks. ' + _W + 'Bibles in every language, &ldquo;very significant in the Protestant Reformation, carried forward by Alexander Campbell&rsquo;s own modern language translation&rdquo; (<i>The Living Oracles</i>, 1826), &ldquo;and our modern language translations today.&rdquo; The liturgy, &ldquo;sometimes by open sourcing it, as with the Book of Common Prayer, sometimes by simplifying it so the people could easily understand and participate.&rdquo; Singing: Luther pointed out that the people had once sung the music, which had become more and more the property of professional musicians (paraphrase; say it in your own words). In England the order was the Bible (1538), the Prayer Book (1549), the people&rsquo;s psalm at Paul&rsquo;s Cross (1560). More in the side path off the title, &ldquo;Who may have the Word?&rdquo;',
  size='clamp(24px,5vmin,64px)', gap='3vmin'))
A(LIST('The story of singing', 'We carried it forward, insisting, to a fault,<br>' + G('on the voice of everyone.'), [
    'First: no music printed in the books (and today, words on a screen).',
    'Then: equipping everyone to sing, with singing schools and ' + G('shape notes.')],
  'Two clicks. ' + _W + '&ldquo;How our movement carried that forward with an insistence to a fault, on the voice of everyone. First opposing even carrying music in the books (which we&rsquo;ve perhaps returned to with words on a screen), then turning to equipping people so that everyone could participate. With singing schools, and shape notes.&rdquo; The shape notes are this morning&rsquo;s quiz.',
  size='clamp(26px,5.4vmin,70px)', gap='3vmin'))
A(CARD('Worship is not something we watch.<br>' + G('We take part, with our own voice.'),
  _W + '&ldquo;How this move to ensure that worship is not just something we observe, but something we participate in, with our own voice, how that continues, and will continue.&rdquo;', 'It continues'))
# The shape of all the stories
A(LIST('The shape of all the stories', 'The church&rsquo;s universal values<br>' + G('have always been hard to live out.'), [
    'Freedom of conscience', 'The priesthood of all', 'Science and reason', 'Unity in Christ', 'The future'],   # 'The future': Micah, 2026-12-20, "add future to 44 as well"
  'Five clicks. ' + _W + '&ldquo;There are universal values of the church, such as freedom of conscience, the priesthood of all, science and reason, the unity in Christ, that have always been difficult to live out in practice.&rdquo; The fifth, the future, added at Micah&rsquo;s word (2026-12-20), as on &ldquo;What is our Church of Christ?&rdquo;',
  size='clamp(28px,5.6vmin,74px)', gap='2vmin'))
A(LIST('The shape of all the stories', 'Reformers in every era<br>' + G('pushed them forward.'), [
    'Church fathers and mothers.',   # Micah, 2026-12-20
    'Protestants, like ' + G('Luther.'),   # "Often" cut (Micah, 2026-12-20)
    'Sometimes, as Benedict told us last week, in what we think of as secular: ' + G('the scientific revolution, the Enlightenment.')],
  'Three clicks (the first, church fathers and mothers, added by Micah, 2026-12-20). ' + _W + '&ldquo;Reformers in every era have pushed these forward. Often Protestants like Luther. Sometimes as we saw last week, as pope Benedict told us, in what we think of as secular entities, such as the scientific revolution and the enlightenment.&rdquo; Chapter 11: Benedict, &ldquo;the Enlightenment is of Christian origin.&rdquo;',
  size='clamp(28px,5.8vmin,76px)', gap='3vmin'))
A(LIST('The shape of all the stories', 'Our movement carried them forward,<br>' + G('often radically.'), [
    '<span style="color:var(--gold)">1.</span> Recovering what a region had lost: ' + G('baptism as an assurance of welcome.'),
    '<span style="color:var(--gold)">2.</span> Taking ' + G('incredibly seriously') + ' what everyone claimed.',
    '<span style="color:var(--gold)">3.</span> Anticipating by centuries ' + G('where the whole church is going:') + ' non-denominational, ecumenical, modern-language Bibles, what we say about infants who have died.',
    '<span style="color:var(--gold)">4.</span> Embodying these values ' + G('in simple, ecumenical practices.')],   # Micah, 2026-12-20
  'Four clicks (the fourth, embodying these values in simple, ecumenical practices, added by Micah, 2026-12-20). ' + _W + '&ldquo;Our movement picked up these values and carried them forward, in often radical ways. Sometimes by recovering something that had been lost in a particular region, such as baptism as an assurance of welcome; sometimes by grabbing something everyone claimed, and taking it incredibly seriously; sometimes by anticipating by centuries where the universal church is going&mdash;like the non-denominational movement, the ecumenical movement, modern language translations, or, I think, what we say about infants who have died.&rdquo; Baptism and infants: Chapter 10.',
  size='clamp(22px,4.6vmin,58px)', gap='2.4vmin'))
# What is the Church of Christ?
A(LIST('What is the Church of Christ?', 'Thomas Campbell: ' + G('&ldquo;all those in every place.&rdquo;'), [   # "And so I am in communion with" cut from the slide (Micah, 2026-12-20); still said aloud, in the notes
    'Irenaeus', 'Gregory of Nyssa', 'Augustine', 'Aquinas', 'Luther', 'Pope Benedict', 'Pope Leo'],
  'Seven clicks. ' + _W + '&ldquo;Thomas Campbell&rsquo;s all those in every place. And so I am in communion with Irenaeus, and Gregory of Nyssa, and Augustine, and Aquinas, and Luther, and Pope Benedict and Pope Leo.&rdquo; Proposition 1: &ldquo;That the Church of Christ upon earth is essentially, intentionally, and constitutionally one; consisting of all those in every place that profess their faith in Christ&hellip;&rdquo; (the full sentence is on the thesis slide later).',
  size='clamp(26px,5.2vmin,66px)', gap='1.2vmin').replace('class=litany style="text-align:left;', 'class=litany style="text-align:center;', 1))
A('<section class="slide breath"><div class=eyebrow>What is our Church of Christ?</div>'
  '<h2 style="max-width:none">An embodiment of the deepest values of that universal church:<br>'   # Micah, 2026-12-20
  '<span style="color:var(--gold)">the priesthood of all believers, taken to a radical extent.</span></h2>'
  '<div style="display:flex;justify-content:center;gap:4vw;flex-wrap:wrap;margin-top:4vmin;font-size:clamp(26px,5.4vmin,70px)">'
  '<span class=frag>Freedom.</span><span class=frag>Reason.</span><span class=frag>Future.</span><span class=frag>Unity on Christ alone.</span></div>'   # Micah, 2026-12-20: "simplify: Freedom, Reason, Future, Unity on Christ alone"   # future: Micah, 2026-12-20, "add future"
  '<aside class=notes>Four clicks; the fourth, the future, added at Micah&rsquo;s word (2026-12-20: &ldquo;add future&rdquo;), from the class&rsquo;s values board (Chapters 1&ndash;2: Unity, Priesthood, Future). (Micah, 2026-12-20: &ldquo;like 10. With freedom, science and reason, and unity on christ alone as add-ons&rdquo;; 10 = the side-path card &ldquo;An embodiment&hellip; taken to a radical extent&rdquo;). ' + _W + '&ldquo;What is our Church of Christ? A movement of reform, moving forward the universal values of the church, particularly focused on priesthood, and freedom, and science and reason, and unity on Christ alone. And which still has the power to advance those things today. And so that&rsquo;s a movement that I not only want to share the story of, but invite people into, so that we can continue to advance those things together.&rdquo; Say the last part aloud: still the power to advance them today; not only a story to share, but an invitation.' + '</aside></section>')

A(SECT('Part I', 'A Unity Movement', 'What would we give up for it?', 'Micah&rsquo;s summation (2026-12-14): we started out as a unity movement; unity is defined by what you are willing to sacrifice for it; we would not sacrifice radical freedom of conscience, nor the priesthood of all believers; so that became our defining character.'))
A(CARD('We started out as<br>' + G('a unity movement.'),
  'Cane Ridge, 1801: Presbyterians, Methodists and Baptists at one table (Chapter 1). The Last Will, 1804 (Chapter 4). The <i>Declaration and Address</i>, 1809: the church is &ldquo;essentially, intentionally, and constitutionally one&rdquo; (Chapter 3b). The union of Stone&rsquo;s and Campbell&rsquo;s people, 1832.', 'Where we began'))
A(CARD('Unity is defined by<br>' + G('what you are willing to sacrifice for it.'), 'Micah (2026-12-14). Every unity movement gives something up. What did ours give up, and what would it not?', 'The test'))
A(QK('&ldquo;We will, that this body die, be dissolved, and ' + GOLDQ('sink into union with the Body of Christ at large') + '&rdquo;',
     'The Last Will and Testament of the Springfield Presbytery, 1804', '1804: they gave up their own body', 'lw',
     'Chapter 4. The Springfield Presbytery, a year old, dissolved itself for the sake of unity: what they were willing to sacrifice was their own authority. The sentence goes on: &ldquo;for there is but one body, and one Spirit, even as we are called in one hope of our calling.&rdquo;', size='clamp(44px,9vmin,116px)', width='22ch'))
A(BULLETS('What we would not sacrifice', ['Radical ' + G('freedom of conscience.'), 'The ' + G('priesthood of all believers.')],
  'Two clicks. Micah (2026-12-14): &ldquo;We were not, as it turned out, willing to sacrifice radical freedom of conscience, nor the priesthood of all believers.&rdquo; They kept seeking union with the Seceders, the Presbyterians and the Baptists, and each time parted rather than give these up. Next, one witness for each.'))
A(SIDE(QK('&ldquo;inferences and deductions from Scripture premises, when fairly inferred, may be truly called the doctrine of God&rsquo;s holy word, yet are they ' + GOLDQ('not formally binding upon the consciences of Christians farther than they perceive the connection') + '&rdquo;',
     DA + ', Proposition 6', 'We would not sacrifice: conscience', 'da',
     'The proposition goes on: &ldquo;Therefore, no such deductions can be made terms of communion.&rdquo; No one stands between a priest and God, so no one may bind a priest&rsquo;s conscience. Chapter 9: Raines kept his opinion and his place at the table. Check against the class site&rsquo;s full text before class (the checker uses the database copy).'), TC))
A(CARD('The people<br>' + G('ordained their own minister.'),
  'Brush Run, 1811: Alexander Campbell ordained by the choice of the congregation (Chapter 6). The Last Will gives the presbytery&rsquo;s authority back to the people (Chapter 4). Governance flows from the priesthood. (The governance session that came off the schedule; the resource deck &ldquo;The Assembly Governs&rdquo;.)', 'We would not sacrifice: the priesthood'))
A(CARD('So this became<br>' + G('our defining character.'), 'What we would not give up for unity is what we became.', 'The turn'))

# ---------- PART II. PRIESTHOOD: OUR DEFINING CHARACTER ----------
A(SECT('Part II', 'Priesthood', 'Our defining character', 'Priesthood at the center (Micah, 2026-12-14): the practices, in the order of his summation.'))
A(CARD('Every believer<br>' + G('a priest.'), 'The center. The class&rsquo;s third theme, and the one under all the others.', 'The center'))
A(SIDE(QK('&ldquo;whoever comes out of the water of baptism can boast that he is already ' + GOLDQ('a consecrated priest, bishop, and pope') + '&rdquo;',
     'Martin Luther, <i>To the Christian Nobility of the German Nation</i>, 1520 &middot; <i>Luther&rsquo;s Works</i> 44', 'The tradition behind it', 'none',
     'As shown in Chapter 3. A year before Worms: &ldquo;we are all consecrated priests through baptism, as St. Peter says in I Peter 2[:9].&rdquo; No one stands between a priest and God. The sentence goes on: &ldquo;although of course it is not seemly that just anybody should exercise such office&rdquo;: the radical stance, the limited practice.'), 'luther-cranach-1526.jpg'))
A(BULLETS('Our defining character', ['Anyone may be ' + G('invited to the table.'), 'Anyone may ' + G('serve at the table.'),
  'The Bible: ' + G('common ground, a narrative, a shared history,') + ' not a rulebook.', 'The future: ' + G('renewal, practiced today.')],
  'Four clicks. Micah&rsquo;s list (2026-12-14). One slide on each follows.', size='clamp(28px,6.2vmin,82px)'))
A(CARD('Anyone may be invited<br>' + G('to the table.'),
  'Cane Ridge, 1801: the sacrament open across denominational lines (Chapter 1). Lunenburg: &ldquo;the image of Christ.&rdquo; The table is the Lord&rsquo;s, not ours to fence.', 'The table'))
A(SIDE(QK('&ldquo;Being a royal priesthood, all children of a King, they have a right to meet in his name to break the loaf of blessing, to drink the cup of blessing, ' + GOLDQ('without the intervention of a mediator, priest, or prophet, consecrated by human hands.') + '&rdquo;',
     'Alexander Campbell, <i>Millennial Harbinger</i> (1830), p. 368', 'Anyone may serve at the table', 'mh30',
     'The same passage continues. Cane Ridge&rsquo;s open table (Chapter 1); at Brush Run any member may serve it (Chapter 6). OCR &ldquo;havea&rdquo;.'), AC))
A(CARD('The Bible: common ground,<br>' + G('a narrative and a shared history, not a rulebook.'),
  'Chapter 3: the Bible in every hand. Chapter 9: the Bible read as a story, the story doing the work. Shared ground to stand on together, not rules to divide over. (The practice of studying Scripture together that came off the schedule.)', 'Scripture'))
A(QK('&ldquo;And hast made us unto our God ' + GOLDQ('kings and priests:') + ' and we shall reign on the earth.&rdquo;',
     'Revelation 5:10 (KJV)', 'The future', 'none',
     'Elias Smith put it on the title page of his 1804 hymn book. A song in heaven about a priesthood on earth: given now, finished in God&rsquo;s future. KJV text checked by eye (as in the resource &ldquo;The Priesthood of All Believers&rdquo;).', size='clamp(48px,10vmin,128px)', width='20ch'))
A(CARD('The future: renewal,<br>' + G('practiced today as a microcosm.'),
  'This answers Chapter 7&rsquo;s open question, whether unity, freedom and priesthood all belong under the future. Brush Run&rsquo;s first Supper, in Richardson&rsquo;s words: &ldquo;an emblem of the millennial state of the Church.&rdquo; The <i>Millennial Harbinger</i>. Our gatherings are a small picture of what God is bringing.', 'The future'))
A(SIDE(QK('&ldquo;so soon as they have believingly been immersed into the name of the Lord Jesus for the remission of their sins, they are all made ' + GOLDQ('sons and daughters, kings and priests to God') + '&rdquo;',
     'Alexander Campbell, <i>Millennial Harbinger</i> (1830), p. 368', 'Baptism', 'mh30',
     'Baptism as ordination (Chapter 10). Sons and daughters: the ideal voiced, not yet extended. OCR &ldquo;sre&rdquo; for &ldquo;are&rdquo;.'), AC))
A(CARD('No one sings<br>' + G('for you.'),
  'The lead-in. Campbell (1846&ndash;55): worship &ldquo;not by proxy, but in person.&rdquo; Our a cappella singing, whatever else is said for it, keeps the oldest form of the people&rsquo;s song: everyone singing, anyone may lead, no one standing in.', 'Singing'))
A(BULLETS('Our practices', ['Singing.', 'Baptism.', 'Scripture.', 'Communion.'],
  'Four clicks. Every practice we have looked at this semester is the priesthood of all believers, embodied.', size='clamp(34px,8vmin,104px)'))
A(CARD('An openness to the future,<br>' + G('to discovery, to science.'),
  'Chapter 11. Thomas Sprat on the early Royal Society (1667): they escaped &ldquo;the prejudices that use to arise from Authority, from unequality of Persons&rdquo; (p. 92). No creed: open to discovery. Benedict: open &ldquo;to all that is truly rational.&rdquo;', 'Openness'))
A(CARD('But mostly,<br>' + G('the priesthood of all believers.'), 'Micah&rsquo;s summation ends here. Next: none of it was ours alone.', ''))

# ---------- PART III. UNITY ----------
A(SECT('Part III', 'Unity', 'With the whole church', 'The arc goes from priesthood to unity: the embrace of that priesthood in the widest possible way.'))
A(CARD('None of this<br>' + G('was ours alone.'), 'The hinge. Every value we have named, we received.', 'The hinge'))
A(BULLETS('Three streams', ['The Reformation: ' + G('every believer a priest.'), 'The Enlightenment: ' + G('reason, and equal dignity.'), 'The whole church: ' + G('one body.')],
  'Three clicks. Chapter 3b (Luther); Chapter 11 (Bacon, Sprat, the Enlightenment); Chapters 10&ndash;11 (Williams, Benedict). Micah (2026-12-13): &ldquo;Our movement is an expression of the enlightenment, of Protestant Reformation, and through Benedict, the values of Christianity as a whole.&rdquo;'))
# cut 2026-12-18 (Micah approved the proposed cuts): Benedict returns under 'openness'
HIDE(BORROW(w11, 'the religion according to reason.', 'Borrowed from Chapter 11 as taught.'))
HIDE(BORROW(w11, 'the Enlightenment is of Christian origin,', 'Borrowed from Chapter 11 as taught.'))
A(QK('&ldquo;Such participation by the Christian people as &lsquo;a chosen race, ' + GOLDQ('a royal priesthood,') + ' a holy nation, a redeemed people&rsquo;&hellip; ' + GOLDQ('is their right and duty by reason of their baptism.') + '&rdquo;',
     'Second Vatican Council, <i>Sacrosanctum Concilium</i> (1963), &sect;14', 'Who wrote this?', 'sc',
     'Ask the room who wrote it before you name it (the citation is on the slide; cover it if you like). Rome, 1963, says what Otter Creek says: participation in worship is the exercise of the priesthood given in baptism. Omitted: &ldquo;(1 Pet. 2:9; cf. 2:4-5),&rdquo;. Next: &ldquo;this full and active participation by all the people is the aim to be considered before all else.&rdquo; Benedict would not call us catholic; that claim is ours.'))
A(CARD('Unity is recognizing that priesthood<br>' + G('in the whole Body of Christ.'),
  'Micah (2026-12-13): unity is not on the basis of opinions or ideas, but &ldquo;the ordering of our community towards one another with equal dignity, with this recognition of our standing as priests.&rdquo; Campbell said the same of the two great Reformers, next.', 'Unity'))
A(BORROW(w11, 'attacked the <i>practices,</i>', 'Borrowed from Chapter 11 as taught. Here: unity of practice and of persons, not of opinions.'))
A(SIDE(QK('&ldquo;It is ' + GOLDQ('the image of Christ the Christian looks for and loves;') + ' and this does not consist in being exact in a few items, but in general devotion to the whole truth as far as known.&rdquo;',
     'Alexander Campbell, the Lunenburg letter &middot; <i>Millennial Harbinger</i> (1837), p. 412', 'Who is a Christian?', 'mh37',
     'The sentence the class has heard all semester. It answers Chapter 5&rsquo;s &ldquo;Your questions&rdquo; (did they mean to include Catholics? unity or uniformity?) and the hard edge of Chapter 10: he would not regard the unimmersed as &ldquo;aliens from Christ.&rdquo;'), AC))
A(CARD('Where we narrowed it,<br>' + G('we failed to recognize fellow priests.'),
  'The hardest part of the story, which the Prologue promised we would not skip. Here, race; women and our divisions come back among the open questions.', 'Where we narrowed it'))
A(SIDE(ST('Burlington, Kentucky, 1819.<br>' + G('Thomas Campbell invites the enslaved people from a nearby grove into his schoolroom.'),
  'He was running a flourishing school there, his daughter Jane teaching with him; the family &ldquo;had never before been placed in circumstances so agreeable&rdquo; (Richardson 1:494). One Sunday afternoon he saw them in a grove nearby, walked out, and invited them in. He read them Scripture and &ldquo;occupied some time in giving out hymns&rdquo;: he lined them out.', 'Race'), TC))
A(SIDE(QK('&ldquo;as they sung these with their sweet melodious voices, and seemed greatly to enjoy this exercise&hellip; ' + GOLDQ('his own heart was filled with inexpressible delight') + '&rdquo;',
     RICH + ', p. 495', 'They sang', 'rich',
     'Omitted: &ldquo;and the instructions he had given them,&rdquo;. Richardson is a white biographer writing fifty years later; the singers are unnamed and have no voice of their own in the source. What they sang is not recorded.'), TC))
A(SIDE(ST('The next day a friend warned him:<br>' + G('this was against the law.'),
  'Richardson 1:495: the laws of the State &ldquo;forbade any address to negroes except in the presence of one or more white witnesses&rdquo; (the friend&rsquo;s warning as Richardson reports it; the 1798 Kentucky code punished &ldquo;unlawful meeting&rdquo; of slaves; the white-witness wording is closer to Virginia&rsquo;s 1805 act). Richardson gives Thomas&rsquo;s thoughts: &ldquo;is it possible that I live in a land where reading the Scriptures and giving religious instruction to the ignorant is a penal offence?&rdquo; He left Kentucky, &ldquo;inflexible&rdquo; against the town&rsquo;s entreaties (pp. 495&ndash;496). Alexander&rsquo;s 1861 memoir gives another reason; say so.', 'Race'), TC))
A(ST('His daughter Jane had taught beside him<br>' + G('in that schoolroom.'),
  'Jane Campbell McKeever, West Middletown, Pennsylvania. The church met in her house from 1830, with &ldquo;George Webster and wife (colored)&rdquo; among its first members (Crumrine, 1882). The McKeever men sheltered fugitives on the Underground Railroad. In 1854 she wrote to a church paper.', 'Race'))
A(QK('&ldquo;those who profess to take ' + GOLDQ('the Bible alone') + ' for their rule of faith and practice&hellip; should be riveting the fetters of ignorance, oppression, and degradation upon ' + GOLDQ('those for whom Christ died.') + '&rdquo;',
     'Jane Campbell McKeever, <i>North-Western Christian Magazine</i>, November 1854, pp. 153&ndash;154', 'Aimed at her own people', 'jane',
     'Omitted: &ldquo;and knowing that the Saviour has commanded them &lsquo;to do to others as they would have others to do to them,&rsquo;&rdquo;. Just before: &ldquo;denying them the unspeakable privilege of being permitted to learn to read the word of God.&rdquo; Let it land; hold the silence. Lipscomb (1878): &ldquo;We believe it sinful to have two congregations in the same community for persons of separate and distinct races now.&rdquo; Honest limit: her father in 1845 defended &ldquo;Bible slavery&rdquo; while calling for its end. The widest embrace is still ahead of us. Read her letter against the page scan before class.', size='clamp(36px,7.4vmin,96px)', width='30ch'))
A(CARD(G('It is catholic.'),
  'Lowercase, in the Creed&rsquo;s sense: &ldquo;one holy catholic and apostolic church&rdquo; (Chapter 10, from the Orthodox baptismal service). Belonging to the whole. The Last Will (Part I) pointed here: &ldquo;sink into union with the Body of Christ at large.&rdquo; Say so aloud: not &ldquo;Roman Catholic.&rdquo; Micah (2026-12-13): &ldquo;It is Catholic.&rdquo;', ''))

# ---------- THE THESIS ----------
A(CARD('What is<br>' + G('the Church of Christ?'), 'The question the class began with, in our name.', 'The thesis', ';font-size:clamp(64px,15vmin,190px);line-height:1.05').replace('<section class="slide', '<section data-a=sec-thesis class="slide', 1))   # larger: Micah, 2026-12-20
A(SIDE(QK('&ldquo;That the Church of Christ upon earth is essentially, intentionally, and constitutionally one; consisting of ' + GOLDQ('all those in every place that profess their faith in Christ') + '&hellip;&rdquo;',
     DA + ', Proposition 1', 'Thomas Campbell&rsquo;s answer', 'da',
     'The sentence continues: &ldquo;and obedience to him in all things according to the Scriptures, and that manifest the same by their tempers and conduct, and of none else.&rdquo; The Prologue: our name is &ldquo;not a founder&rsquo;s name, not a doctrine&rsquo;s name, just whose church it is.&rdquo; Check against the class site&rsquo;s full text before class.'), TC))
A(CARD('And what is<br>' + G('<i>our</i> Church of Christ?'), 'The tradition we have spent the semester exploring.', 'The thesis'))
A(CARD('An embodiment of the deepest values of that universal church:<br>' + G('the priesthood of all believers, taken to a radical extent.'),
  'Micah&rsquo;s thesis (2026-12-13): &ldquo;an attempt to express the true values of the Christian tradition, rooted in the priesthood of all believers, taken to a radical extent.&rdquo;', 'The thesis'))
A(BULLETS('A church', ['Open to ' + G('all that is truly rational.'), 'Open to ' + G('the whole Body of Christ.'),
  'Embodying ' + G('God&rsquo;s future:') + ' an open table, baptism as welcome, Scripture as shared ground and story, every voice raised in song.'],   # "baptism as welcome": Micah, 2026-12-20
  'Three clicks. &ldquo;Open to all that is truly rational&rdquo; is Benedict&rsquo;s phrase for Christianity (Subiaco; Chapter 11&rsquo;s mirror): what he says of the whole church, we set out to be.', size='clamp(28px,6vmin,80px)'))

# ---------- OPEN QUESTIONS (Micah, 2026-12-15) ----------
# "Open questions we'd like to address": women; what went wrong; the generation after Stone and Campbell;
# what's beautiful here; what's worth carrying forward. His words verbatim: research/week12-outline-v4-priesthood-to-unity.md.
A(SECT('Open Questions', 'Open Questions', 'The threads we left hanging', 'Two questions (Micah, 2026-12-18: &ldquo;Two primary questions: Women, Our Divorce&rdquo;): What about women? How did we divorce? Then: what went wrong, and toward each other again. (His five of 2026-12-15 are all still here: the generation after is spread through these sections; what&rsquo;s beautiful and what&rsquo;s worth carrying forward are the close.)'))

# What about women?
A(CARD('What about<br>' + G('women?'), 'The first open question. Three things to point out, then a timeline.', 'Open question'))
A(BG(QK('&ldquo;Women, small children, slaves, shy people, illiterate people, ' + GOLDQ('all exhorted with great effect.') + '&rdquo;',
     'Paul K. Conkin, <i>Cane Ridge: America&rsquo;s Pentecost</i> (1990), on the exhortations at the great revivals, pp. 94&ndash;95', 'Cane Ridge, 1801', 'conk',
     'A historian&rsquo;s summary of the eyewitnesses. Stone himself, of the meetings that summer: &ldquo;With astonishment did I hear men, women and children declaring the wonderful works of God&rdquo; (<i>Biography</i>, p. 35). Conkin: traditional Presbyterians &ldquo;were horrified when slaves or women began exhorting as equals.&rdquo; (Page from the extract&rsquo;s markers; check in print.)', size='clamp(40px,8vmin,104px)', width='26ch'), 'camp-meeting.jpg', .25))
A(SIDE(QK('&ldquo;' + GOLDQ('female deacons, or deaconesses,') + ' were appointed&hellip; Of this sort was Phebe of Cenchrea&rdquo;',
     'Alexander Campbell, &ldquo;A Restoration of the Ancient Order of Things, No. XIX,&rdquo; <i>Christian Baptist</i> 4 (1827), p. 212', 'Part of the Ancient Order', 'cb4',
     'Omitted (Micah, 2026-12-18): &ldquo;to visit and wait upon the sisters.&rdquo; Campbell put deaconesses in his restoration of the ancient order. Before: &ldquo;Amongst the Greeks who paid so much regard to differences of sex,&rdquo;. After: &ldquo;and other persons mentioned in the New Testament, who labored in the gospel.&rdquo; Elsewhere he says the word minister &ldquo;belongs to sister Phoebe, as well as to any apostle or bishop&rdquo; (<i>CB</i> 2, p. 193). The Encyclopedia: &ldquo;Virtually all Stone-Campbell writers of the nineteenth century advocated female deacons.&rdquo; Wellsburg named five deaconesses in 1853; Illinois churches resolved in 1835 to &ldquo;choose Bishops, Deacons, and deaconesses.&rdquo; The limit: their work was among women.'), AC))
A(CARD('Sons and daughters, kings and priests:<br>' + G('voiced, not yet extended.'),
  'Campbell 1830 (the baptism slide): &ldquo;all made sons and daughters, kings and priests to God.&rdquo; Campbell 1835: &ldquo;the prayers, thanksgivings, and spiritual sacrifices of sister Phebe, are as acceptable to God as those of &lsquo;His Grace&rsquo; the Archbishop of Canterbury.&rdquo; But in print he held women back from speaking in the assembly (&ldquo;[I] submit to Paul,&rdquo; 1840). In one practice it was always extended: Lipscomb (1907), &ldquo;Women have been singing in the service of God ever since Moses led them through the Red Sea.&rdquo; Then the churches began, one by one, to extend it.', 'Women'))
_TL = [
    ('2023', 'Highland Church of Christ, Abilene: six women among its new elders'),
    ('2019', 'Minter Lane Church of Christ, Abilene: two women elders'),
    ('2017', 'Teresa Hord Owens leads the Disciples'),
    ('2005', 'Sharon Watkins leads the Disciples'),
    ('1998', 'Culver Palms Church of Christ: women serve communion, lead singing, baptize'),
    ('1987', 'Brookline Church of Christ: a woman pulpit minister'),
    ('1980', 'Churches of Christ in Britain ordain women'),
    ('1968', 'The Disciples&rsquo; <i>Design</i>: ministry of &ldquo;men and women&rdquo;'),
    ('1923', 'Ellen Moore Warren, ordained with a divinity degree'),
    ('1889', 'Clara Babcock ordained, Erie, Illinois'),
]
# hidden 2026-12-15 (Micah: "I meant compare this to when women were first ordained in mainline American denominations"); replaced by the comparison below
HIDE('<section class="slide"><div class=eyebrow>Working backwards</div>'
  '<div class=litany style="text-align:left;gap:1.1vmin;max-width:92vw">'
  + ''.join('<div class="no frag" style="font-size:clamp(22px,4.7vmin,60px);line-height:1.15;padding-left:3.2em;text-indent:-3.2em"><span style="color:var(--gold);display:inline-block;width:3.2em;text-indent:0">%s</span>%s</div>' % y for y in _TL)
  + '</div><aside class=notes>Ten clicks, newest first, back to Clara Babcock. Sources: Highland, <i>Abilene Reporter-News</i>, March 4, 2023 (elders ordained Feb. 19, 2023). Minter Lane, ordained Dec. 8, 2019 (<i>Christian Chronicle</i>, Feb. 24, 2020); not the first Church of Christ with women elders, by its own account. Owens, General Minister and President, 2017, the first African American and second woman. Watkins, 2005, &ldquo;the first woman to serve as head of a major American denomination&rdquo; (<i>Global History</i>, p. 216). Culver Palms, Los Angeles, 1998 service (<i>Christian Chronicle</i>, Feb. 24, 2020); women elders there by 2018. Brookline, Massachusetts, 1987, &ldquo;probably the first Church of Christ to do so&rdquo; (Encyclopedia, p. 779). Britain: Daphne Jones and Nellie Smith, 1980 (<i>Global History</i>, p. 250). The 1968 <i>Design</i> (Encyclopedia, &ldquo;Ministry&rdquo;). Warren: College of the Bible 1916, ordained 1923 (Encyclopedia, pp. 778&ndash;779). Babcock: preached at Erie from November 1888, ordained Aug. 2, 1889 (Encyclopedia, p. 54; Haynes, 1915, says 1888). Also: 1891&ndash;97 Monser, Crank, Bostick, Fuller, Hazelrigg; earlier, Melissa Terrell (Ohio, 1867) and Ellen Gustin (1873) in Christian Connection conferences, so &ldquo;first&rdquo; is hard to fix. Research: database, <i>Women in the Early Movement</i>.</aside></section>')
_CMP = [   # (year, church, first woman ordained, ours?)
    ('1977', 'Episcopal', 'Jacqueline Means (the Philadelphia Eleven, 1974, irregular)', False),
    ('1970', 'Lutheran', 'Elizabeth Platz; Barbara Andrews', False),
    ('1965', 'Presbyterian (southern)', 'Rachel Henderlite', False),
    ('1964', 'Southern Baptist', 'Addie Davis', False),
    ('1956', 'Presbyterian (northern)', 'Margaret Towner', False),
    ('1956', 'Methodist', 'Maud Keister Jensen', False),
    ('', '&hellip;', '', False),   # Micah, 2026-12-18: an ellipsis between 1956 and 1889
    ('1889', 'Stone-Campbell Movement', 'Clara Babcock', True),   # Micah, 2026-12-18; the rows before 1889 dropped from the slide (in the notes)
]
A('<section class="slide"><div class=eyebrow>When each church first ordained a woman</div>'
  '<div class=litany style="text-align:left;gap:.9vmin;max-width:94vw">'
  + ''.join('<div class="no frag" style="font-size:clamp(22px,4.9vmin,64px);line-height:1.2;padding-left:3em;text-indent:-3em%s"><span style="color:var(--gold);display:inline-block;width:3em;text-indent:0">%s</span>%s</div>'
            % (';color:var(--gold)' if ours else '', y, ('<b style="font-weight:600;color:inherit">%s:</b> %s' % (c, w)) if w else c) for y, c, w, ours in _CMP)
  + '</div><aside class=notes>Nine clicks, newest first; ours in gold. Why &ldquo;first&rdquo; is disputed (Encyclopedia, &ldquo;Women in Ministry&rdquo;): &ldquo;Because pastors or ministers were ordained by congregations or conferences when there was a formal ordination, it is difficult to determine with certainty who was the first woman ordained.&rdquo; No central register, because the people ordained: the priesthood at work. Earlier ordinations: Melissa Garrett Terrell, Ohio, 1867; Ellen Grant Gustin, Miami Christian Conference, 1873 (the wider &lsquo;Christian&rsquo; connection); Laura Garst, Mary Adams and Josephine Smith, 1883, for missionary service. Babcock is &ldquo;commonly credited with being the first woman ordained for preaching&hellip; in 1888 or 1889.&rdquo; Also honest: &ldquo;Alexander Campbell, on the other hand, did not favor ordaining women.&rdquo; (Micah, 2026-12-18: an ellipsis between 1956 and 1889; 1889 labelled &ldquo;Stone-Campbell Movement&rdquo;; the earlier rows dropped from the slide: Congregationalist, Antoinette Brown, 1853; Universalist, Olympia Brown, 1863; Unitarian, Celia Burleigh, 1871; Methodist Protestant, Anna Howard Shaw, 1880; Northern Baptist, May C. Jones, 1882. Also in 1889: Cumberland Presbyterian, Louisa Woosley; United Brethren, Ella Niswonger.) (Micah, 2026-12-18: 1987 dropped from the slide; 1956 split into its two churches: The Methodist Church voted full clergy rights for women in May 1956, Jensen admitted that month; the Presbyterian Church in the U.S.A. ordained Towner on Oct. 24, 1956.) The Disciples were early: after the Congregationalists, Universalists, Unitarians, Methodist Protestants and Northern Baptists, and two generations before the Methodists and Presbyterians (1956), the Southern Baptists (1964), the Lutherans (1970) and the Episcopalians (1974/1977). The a cappella Churches of Christ came last: Brookline, 1987, &ldquo;probably the first Church of Christ to do so&rdquo; (Encyclopedia, p. 779); women elders at Culver Palms (2018), Minter Lane (2019), Highland (2023). Ambiguities: Antoinette Brown was ordained by her local church, never recognized by the denomination; Olympia Brown is usually called the first with denominational authority; Jensen 1956 was the first with full clergy rights in The Methodist Church (women local elders from 1924); Addie Davis was ordained by one congregation; the Episcopal Philadelphia Eleven (1974) were irregular until 1976&ndash;77. Babcock: Aug. 2, 1889 (some say 1888); some count Melissa Garrett Terrell (Ohio, 1867), but that may belong to the Christian Connection. Since then: Sharon Watkins led the Disciples from 2005, &ldquo;the first woman to serve as head of a major American denomination&rdquo;; Teresa Hord Owens from 2017. Sources: database, <i>The Whole Church Sings</i>/20.</aside></section>')
# Micah, 2026-12-18: "After 53, give me a slide depicting Clara Babcock with a bit of info on her. Then another slide with information about
# the mission org the women organized. Then continue as we have it"
def INFO(img, eyebrow, name, lines, note, img_style='max-height:78vh;max-width:34vw'):
    return ('<section class="slide"><div style="display:flex;align-items:center;justify-content:center;gap:5vw;height:100%%;padding:0 4vw">'
            '<img src="%s" alt="" style="%s;object-fit:contain">'
            '<div style="text-align:left;max-width:52vw"><div class=eyebrow style="text-align:left">%s</div>'
            '<h2 style="max-width:none;text-align:left;font-size:clamp(34px,7vmin,90px);margin:1vmin 0 3vmin">%s</h2>'
            '%s</div></div><aside class=notes>%s</aside></section>') % (
        w9.b64(img), img_style, eyebrow, name,
        ''.join('<div style="font-size:clamp(20px,4.1vmin,54px);line-height:1.25;margin:0 0 1.6vmin;padding-left:1em;text-indent:-1em"><span style="color:var(--gold)">&bull;</span> %s</div>' % l for l in lines),
        note)
A(INFO('babcock-oval.png', 'Clara Celestia Hale Babcock &middot; 1850&ndash;1924', 'Clara Babcock', [
    'A Methodist preacher&rsquo;s daughter, raised on the ' + G('mourners&rsquo; bench'),
    'Searched the Bible for it, ' + G('found it was not there,') + ' and was immersed',
    'Called to preach at Erie, Illinois; ' + G('ordained 1889'),
    G('About 1,400 converts,') + ' 1,000 baptized with her own hands',
  ], 'Haynes, <i>History of the Disciples of Christ in Illinois</i> (1915), pp. 465&ndash;466 (Haynes&rsquo;s account): born Fitchville, Ohio, 1850; &ldquo;Her father was a Methodist preacher of the most rigid type.&rdquo; At Sterling, Illinois, she challenged the evangelist George F. Adams (&ldquo;Dare you make it so easy to get into Christ?&rdquo;); he dared her to find the mourners&rsquo; bench in Scripture, &ldquo;chapter and verse.&rdquo; She read Acts all night, asked her pastor, and found it was not there: &ldquo;How much does the church teach that is not in the Bible?&rdquo; Baptized by Adams with her husband a week later. Working for the WCTU, she was asked to speak one Sunday at Erie, and stayed: preacher there from November 1888, ordained Aug. 2, 1889 (Encyclopedia, p. 54; Haynes says 1888). Haynes: &ldquo;about fourteen hundred converts, one thousand of whom she baptized with her own hand&rdquo;; 172 funeral sermons; &ldquo;She was the first woman in Illinois to enter the Christian ministry.&rdquo; The Encyclopedia gives 1,502 baptized in thirty-six years. Her husband gave her &ldquo;cordial moral support.&rdquo; Chapter 10&rsquo;s story, in a woman&rsquo;s life: the mourners&rsquo; bench gave way to baptism, and baptism to ministry. Portrait: Haynes (1915), plate facing p. 464 (archive.org historyofdiscipl00hayn, n496), public domain.'))
CWBM = (INFO('cwbm-sketch-1897-cover.jpg', 'The women organize &middot; 1874', 'The Christian Woman&rsquo;s Board of Missions', [
    'Begun by ' + G('Caroline Neville Pearre') + ' after prayer, April 10, 1874',
    'Founded at Cincinnati, October 1874: ' + G('managed entirely by women'),
    'The first such board to serve missions at home and abroad, and to employ men and women',
    'Jamaica, 1876; India, 1881. From ' + G('$430 in 1874 to $62,600 in 1897'),
  ], 'Pearre, in a letter of Feb. 10, 1896: &ldquo;On the 10th of April, 1874, about ten o&rsquo;clock in the morning, at the close of my private devotions, the thought came to me. I promptly conferred with Brother Munnell&hellip; He responded at once, &lsquo;This is a flame of the Lord&rsquo;s kindling, and no man can extinguish it.&rsquo;&rdquo; She began with a society in her own church at Iowa City; Isaac Errett wrote &ldquo;Help Those Women&rdquo; in the <i>Christian Standard</i> and proposed a women&rsquo;s convention; J. H. Garrison printed her letter. Founded Oct. 21&ndash;22, 1874, at Richmond Street Christian Church, Cincinnati, during the general convention. The 1897 sketch: women &ldquo;yearning for some active, responsible, yet womanly work for the Master, in place of the passive church life they were living.&rdquo; Receipts: $430 at the first convention; $62,600.81 in 1897; $603,822.40 in all. Encyclopedia (pp. 200&ndash;201): the first of the denominational boards &ldquo;to serve both foreign and domestic missions, to employ both men and women, and to be managed entirely by women.&rdquo; Lipscomb, in 1892, was most angered by its women speaking on the convention platform (Global History, p. 81). Picture: the cover of Elmira J. Dickinson, <i>Historical Sketch of the Christian Woman&rsquo;s Board of Missions</i> (Indianapolis, 1897), archive.org historicalsketch00dick, public domain.'))
A(CWBM)
A(QK('&ldquo;The entrance of women into the public ministry of the churches of Christ in Illinois was ' + GOLDQ('as quiet as the rising sun.') + '&rdquo;',
     'N. S. Haynes, <i>History of the Disciples of Christ in Illinois</i> (1915), p. 650', 'Clara Babcock', 'hay15',
     'Next: &ldquo;To Mrs. C. C. Babcock, of the Sterling Church, belongs the honor of having been the pioneer in this service.&rdquo; Haynes (p. 466): &ldquo;Being in Erie on a Sunday, she was induced to speak to the Christian congregation in the forenoon. The presence and approval of God were so manifest that she was led to continue in the service of that congregation.&rdquo; She baptized 1,502 people in thirty-six years. As a Methodist, about the mourners&rsquo; bench, as Haynes reports her (p. 465): &ldquo;How much does the church teach that is not in the Bible?&rdquo; The online newsletter for ordained Disciples women is called &ldquo;Daughters of Clara.&rdquo;', size='clamp(44px,9vmin,116px)', width='22ch'))

# The divorce (Micah, 2026-12-17: "I'll do the women's ordination one, leading into the question (we lost the women's ordination in the divorce)
# of how we split from the DoC and the CC. I think this was in 1906 over instruments and then later over the denominational structure")
A(CARD('We lost it<br>' + G('in the divorce.'),
  'Micah (2026-12-17). Women&rsquo;s ordination went with the Disciples; the a cappella Churches of Christ came last (1987). The Encyclopedia (&ldquo;Women in Ministry&rdquo;) counts &ldquo;controversy over the proper role of women in the church and in the culture&rdquo; among the causes of the second split, in the 1920s. So how did one movement become three churches?', 'Women'))
# Micah, 2026-12-18: "Two primary questions: Women, Our Divorce." The instrument and the missionary societies are side paths off the timeline.
A(MARK('sec-divorce', CARD('How did one movement<br>' + G('become three churches?'), 'The second open question: our divorce. The timeline, then two side paths off it (1, the instrument; 2, the missionary societies), then Lipscomb in 1908.', 'Our divorce')))
_SPLIT = [
    ('1849', 'The American Christian Missionary Society, Campbell its president'),
    ('1859', 'Midway, Kentucky: a melodeon in worship'),
    ('1889', 'Sand Creek: no fellowship with instruments, choirs, missionary societies, hired pastors'),
    ('1890', 'Lipscomb rejects Sand Creek&rsquo;s break'),   # Micah, 2026-12-20: "put when Lipscomb refusing division" ("isn't there a time before he accepts division, before 1892")
    ('1892', 'Nashville: the missionary convention, women on its platform; Lipscomb accepts division'),
    ('1899', 'Sherman, Texas: two churches try to reunite; the organ stays'),
    ('1906', 'The census lists the Churches of Christ separately'),
    # Micah, 2026-12-20: "cut the timeline after 1906" (1927, 1968, 1971, 2006 now in the notes)
]
A('<section class="slide"><div class=eyebrow>How one movement became three churches</div>'
  '<div class=litany style="text-align:left;gap:1vmin;max-width:94vw">'
  + ''.join('<div class="no frag" style="font-size:clamp(22px,5vmin,64px);line-height:1.2;padding-left:3em;text-indent:-3em"><span style="color:var(--gold);display:inline-block;width:3em;text-indent:0">%s</span>%s</div>' % y for y in _SPLIT)
  + '</div><aside class=notes>Seven clicks. Cut from the slide (2026-12-20), say aloud if wanted: 1927, the North American Christian Convention, the conservatives&rsquo; own meeting; 1968, Restructure, the Disciples organize as a denomination; 1971, the Christian Churches ask to be listed separately; 2006, the centennial, both sides mark it, some calling the division no longer in force. 1889, Lipscomb: Daniel Sommer&rsquo;s Sand Creek &ldquo;Address and Declaration&rdquo; said those who kept the innovations, after admonition, &ldquo;we can not and will not regard&hellip; as brethren.&rdquo; Lipscomb agreed with its theology but would not join its break: he held the meeting and its document &ldquo;just as unscriptural as the missionary societies they denounced&rdquo; (<i>Global History</i>, p. 81, paraphrasing Lipscomb, <i>Christian Unity: How Promoted, How Destroyed. Faith and Opinion</i>, 1890, pp. 28&ndash;29). His own words, from 1892, are the next slide. A mass meeting telling congregations what to do was itself the thing he opposed. Garrison ridiculed the &ldquo;seceders&rdquo; too. So in 1889 neither editor would sign a division; by 1892 Lipscomb accepted it. 1892: the General Christian Missionary Convention met in Nashville in late October; Lipscomb attended, and what angered him most was women from the Christian Woman&rsquo;s Board of Missions speaking (&ldquo;lowered the standard of womanly modesty&rdquo;); he called it &ldquo;an open, defiant rejection of God and his holy word&rdquo;; &ldquo;After this event, Lipscomb seemed resigned to the reality of division&rdquo; (<i>Global History</i>, p. 81; the 1892 <i>Advocate</i> is not in the database). So women&rsquo;s public role was already part of the quarrel. 1899: side path 1 (the Advocate page). Micah&rsquo;s summary is right in outline: 1906 over the instrument, and later over denominational structure. Two refinements. (1) The first split was over the missionary societies as much as the organ: Sand Creek (1889) named &ldquo;instrumental music and choirs in worship, missionary societies, hiring of preacher-pastors, raising money outside the Sunday contribution&rdquo; (<i>Global History</i>). The 1906 Census of Religious Bodies gave &ldquo;formal recognition&rdquo; to the first division; The director, S. N. D. North, wrote to Lipscomb on June 17, 1907, asking whether there was a religious body called &ldquo;Church of Christ&rdquo; not identified with the Disciples; Lipscomb&rsquo;s answer (<i>Gospel Advocate</i>, July 18, 1907) explained why there now was. That is the article with &ldquo;As they increased in number and wealth, many desired to become popular also&rdquo; (the &ldquo;What went wrong?&rdquo; notes). (2) The second split, the Christian Churches/Churches of Christ from the Disciples, grew from the 1920s (open membership, biblical criticism, the United Christian Missionary Society; the North American Christian Convention, Indianapolis, 1927) and became formal after the Disciples&rsquo; Restructure, adopted in Kansas City on Sept. 28, 1968 (the Global History says Sept. 26; Christianity Today, Oct. 25, 1968, and the assembly dates, Sept. 27–Oct. 2, settle it) (the Provisional Design: congregational, regional and general &ldquo;manifestations&rdquo; of one church). In 1971 the conservatives asked the <i>Yearbook of American and Canadian Churches</i> to list them separately. Many of their congregations had stayed in the Disciples&rsquo; <i>Yearbook</i> until 1968. In 2006 both the Disciples and the North American Christian Convention marked the census centennial; the NACC, in Louisville, invited members of Churches of Christ and declared that for many the division was no longer in force. Midway: database <i>The Whole Church Sings</i>/15 (the documented story and the legend). Sources: <i>Global History</i>, the 1906 census chapter and the Restructure chapter; Encyclopedia, &ldquo;Christian Churches/Churches of Christ&rdquo; and &ldquo;North American Christian Convention.&rdquo;</aside></section>')
A(QK('&ldquo;If there is a real division, and it cannot be healed, I own I have no objection to it being known. ' + GOLDQ('Division is sinful. To conceal it would be to practice deception.') + '&rdquo;',
     'David Lipscomb, <i>Gospel Advocate</i>, January 23, 1908, pp. 56&ndash;57', 'Make it official', 'ga08',
     'Answering J. H. Garrison, who had deplored &ldquo;a formal division&rdquo; and blamed Lipscomb&rsquo;s census letter (<i>Christian-Evangelist</i>, Dec. 26, 1907: &ldquo;It was news to us&rdquo;). The division was already real, Lipscomb says, so telling the census otherwise would be a lie. Same article as the last slide.', size='clamp(36px,7.4vmin,96px)', width='30ch'))
A(QK('&ldquo;' + GOLDQ('I do not know a more fearful sin than dividing the children of God.') + ' I have long since determined I would separate from no man of any name, kindred, color, or tongue, that walks with God.&rdquo;',
     'David Lipscomb, <i>Gospel Advocate</i>, January 23, 1908, pp. 56&ndash;57', 'They hated division', 'ga08',
     'And yet: the next sentence, &ldquo;To do this forces one to separate from every one that refuses to walk with God,&rdquo; and walking with God means &ldquo;walking in the laws and appointments of God.&rdquo; Two years later the census had counted us as two. Both sides hated division and divided. That is the honest picture.', size='clamp(36px,7.2vmin,94px)', width='30ch'))
A(CARD('We divided over the one thing<br>' + G('everyone does together: the song.'),
  'Micah&rsquo;s reading, drawn from Ferguson (side path 1, Instrumental music): the instrument divided because the song belongs to the whole priesthood; those who could not in conscience join it had to leave. The priesthood we said every member holds was the thing we could no longer share.', 'The divorce'))
A(CARD('One movement for unity,<br>' + G('three churches.'),
  'Churches of Christ (a cappella); Christian Churches/Churches of Christ (independent); Christian Church (Disciples of Christ). Next: what went wrong?', 'The divorce'))

# What went wrong?
A(MARK('sec-wrong', CARD('What<br>' + G('went wrong?'), 'Micah: &ldquo;I&rsquo;m not sure my thesis.&rdquo; Five candidates, then two who saw it coming (Richardson, 1857; Garrison, 1891).', 'Open question')))
A(BULLETS('Candidates', ['We got good at ' + G('debating.'), 'We took our slogans ' + G('almost opposite') + ' to their intent.',
  'Later, we lost the future: church order became ' + G('the legalism of the present.'), 'We concluded the reformation ' + G('had fully arrived.'),
  'We split over ' + G('sociological issues,') + ' including the instrument.'],
  'Five clicks, Micah&rsquo;s points (2026-12-15). On debating, J. H. Garrison (1891, p. 450): if our preachers had had the same zeal &ldquo;for prayer-meetings and missionary collections&hellip; which many of them have displayed for religious debates,&rdquo; the cause would be &ldquo;far more widely and favorably known.&rdquo; Richardson (1857): &ldquo;controversy is the most fruitful parent of opinionism.&rdquo; On sociology, Lipscomb himself (1907): &ldquo;As they increased in number and wealth, many desired to become popular also.&rdquo; On the future (reworded 2026-12-18 after the historians&rsquo; reading): in 1906 the anti-society side held the stronger hope of God&rsquo;s coming kingdom (Hughes: rejecting innovations and refusing to vote were &ldquo;two sides of the same apocalyptic coin&rdquo;); the slide from future to legalism is documented later, inside the Churches of Christ, in the 1930s&ndash;40s. Both heirs lost the future: one by turning it into progress, the other by arguing it away. Harrell: &ldquo;the division&hellip; bears no simple or singular explanation.&rdquo;', size='clamp(26px,5.6vmin,74px)'))
A(QK('&ldquo;a principle potent and all-puissant in the hands of our honored pioneers, in breaking the shackles of bondage to human creeds and traditions, has become, in other hands, ' + GOLDQ('an instrument for binding on the minds and consciences of men') + ' the traditions and limitations of a past age&rdquo;',
     'J. H. Garrison, &ldquo;Lessons from Our Past Experience,&rdquo; <i>The Old Faith Restated</i> (1891), p. 434', 'The motto turned around', 'jhg',
     'The motto: Thomas Campbell&rsquo;s &ldquo;Where the Scriptures speak, we speak; and where the Scriptures are silent, we are silent.&rdquo; Garrison (p. 432): &ldquo;It was a declaration of independence from human authority in religion.&rdquo; The sentence begins: &ldquo;If the motto used by our fathers, as a slogan of liberty from religious tyranny, has become with some in our day a wail of lamentation over the progress of truth; if&hellip;&rdquo; and ends &ldquo;history is only repeating itself.&rdquo; Next: its abuse has been &ldquo;the most fruitful source of bitter and unprofitable controversy.&rdquo; Garrison aimed this at the anti-organ, anti-society side.', size='clamp(30px,6vmin,78px)', width='34ch'))

# What did the generation after Stone and Campbell think?
# hidden 2026-12-18 (Micah: "The next generation needs a clearer idea, and or to be reallocated among sections"): Errett to the close,
# McGarvey to the missionary societies, Richardson and Garrison to What went wrong, Lipscomb to the divorce
HIDE(CARD('What did the generation<br>' + G('after Stone and Campbell think?'), 'The third open question. Four voices, 1857&ndash;1908: they kept the priesthood, feared the rulebook, warned against fossilizing, and hated division, even while dividing.', 'Open question'))
A(QK('&ldquo;makes the Bible either ' + GOLDQ('a rubric which prescribes forms and ordinances,') + ' or a species of mere logical machinery&rdquo;',
     'Robert Richardson, &ldquo;Faith versus Philosophy,&rdquo; <i>Millennial Harbinger</i> (1857)', 'The rulebook', 'fvp',
     'Richardson, Campbell&rsquo;s physician, co-editor and biographer, in 1857, while Campbell was alive, describing the &ldquo;word alone&rdquo; party. Also: &ldquo;controversy is the most fruitful parent of opinionism.&rdquo; And in 1853: &ldquo;It is preposterous to expect that men will ever agree in their religious opinions.&rdquo;', size='clamp(44px,8.6vmin,112px)', width='24ch'))
A(QK('&ldquo;The mistake of all previous reforms had been ' + GOLDQ('premature fossilization.') + '&rdquo;',
     'J. H. Garrison, <i>The Old Faith Restated</i> (1891), pp. 430&ndash;431', 'Fossilization', 'jhg',
     'Garrison names as a mark of party spirit &ldquo;the tendency to abandon the quest for truth and to rest satisfied with what has been gained.&rdquo; Complication: Errett&rsquo;s <i>Our Position</i> says there has been &ldquo;no doubt and no controversy&rdquo; on its points, as if the work were done. Pendleton, 1859, still spoke of &ldquo;Our Progress and Prospects.&rdquo;', size='clamp(48px,10vmin,128px)', width='20ch'))
A('<section class="slide breath"><div class=eyebrow>Division</div><h2 style="max-width:none">Make anything else a term of communion,<br><span style="color:var(--gold)">and it will not make us one.<br>It will divide us again.</span></h2>'
  '<aside class=notes>Chapter 3b&rsquo;s line. Cups, classes, institutions, the millennium, and the instrument: in 1906 the census counted us as two bodies (say it aloud; it is not on the slide). Thomas Campbell&rsquo;s answer is Proposition 6: an inference may be held and taught, but not &ldquo;made terms of communion.&rdquo; Both sides could cite Proposition 3; the argument from silence is itself an inference. The Prologue&rsquo;s kinder reading: &ldquo;not pettiness, but a body defending the only skeleton it had.&rdquo;</aside></section>')

# Toward each other again (proposed 2026-12-18 from the research push; Micah: "The rest with your additions is fine")
A(MARK('sec-toward', CARD('Toward each other<br>' + G('again.'), 'From the wound toward repentance. Research: database, <i>The Division of 1906</i>, &ldquo;Second Split and Reconciliation (2026-12-18).&rdquo;', 'And since?')))
A(SIDE(ST('Pittsburgh, October 17, 1909.<br>' + G('About 25,000 at the Lord&rsquo;s table.'),
  'The Centennial of the <i>Declaration and Address</i>: the Lord&rsquo;s Supper at Forbes Field, 3 p.m., 500 deacons, about 100 elders presiding at some 45 tables (<i>Centennial Convention Report</i>, 1909, pp. 491&ndash;496; &ldquo;Fully twenty-five thousand,&rdquo; the <i>Christian Standard</i>; the <i>Century</i> says 30,000). The convention had invited the anti-society brethren: &ldquo;Our only notable failure&hellip; was in the case of the anti-society brethren, from whom we were unable to secure a representative.&rdquo; The <i>Advocate</i> called it &ldquo;a spectacular affair.&rdquo; Picture: the report&rsquo;s order of service (public domain).', 'Forbes Field'), 'centennial-1909-lords-supper-order.jpg'))
A(QK('&ldquo;I felt that the communion and Forbes Field were impossible. ' + GOLDQ('I was mistaken. The Master was there with his people.') + '&rdquo;',
     'Hugh McLellan, &ldquo;Forbes Field and Calvary&rdquo; &middot; <i>Centennial Convention Report</i> (1909), pp. 495&ndash;496', 'Forbes Field', 'cent09',
     'Two separate sentences on the page, joined here. He also wrote: &ldquo;Save me from the legalism of times and places.&rdquo; The night before, L. G. Batman: &ldquo;There is no service in all the world which sinks men&rsquo;s differences and leads them to Jesus as the Lord&rsquo;s Supper.&rdquo;', size='clamp(44px,9vmin,116px)', width='22ch'))
A(QK('&ldquo;' + GOLDQ('Division in the body of Christ is sin') + ' &mdash; contrary to Christ&rsquo;s will (John 17).&hellip; We now bring to God our brokenness and repent of the sin of division.&rdquo;',
     '&ldquo;Confession of Sin and Affirmation of Faith,&rdquo; Stone-Campbell Dialogue, Madison Church of Christ, Nashville, June 2000', 'Repentance', 'conf00',
     'Seventeen signers from all three streams (among them Douglas Foster, Paul Blowers, Newell Williams and Sharon Watkins). Also: &ldquo;We have deeply wounded one another through misrepresentation, suspicion, mistrust, and defamation.&rdquo; It closes: &ldquo;We invite all those of this heritage to join us in this confession and affirmation of faith, and to make them their own.&rdquo; Signed by individuals; no church body has adopted it or formally apologized. Source: disciplescuim.org (copy in decks/src/week12/texts).', size='clamp(36px,7.4vmin,96px)', width='30ch'))
# Micah, 2026-12-18: "The 79 affirmation, we should actually pull the text that was used"
A(QK('&ldquo;As disciples of Jesus Christ<br>We confess that Jesus is the Christ, the Son of the living God, and proclaim him risen Lord and Savior of the world.<br>In Christ&rsquo;s name and by his grace we accept the mission to proclaim the gospel to all the world and live in loving service to all people.<br>We rejoice in God, maker of heaven and earth, and in the covenant of love that binds us to God and one another.<br>Through baptism into Christ we enter into newness of life and are made one with the whole people of God.<br>By the gift of the Holy Spirit we are joined together in discipleship and in obedience to Christ.<br>At the table of the Lord, each week we celebrate with thanksgiving the saving acts and presence of Christ and proclaim the Lord&rsquo;s death until he comes.<br>Within the Body of Christ we receive the gifts of ministry and accept the authoritative witness of scripture.<br>In bonds of Christian faith we yield ourselves to God and one another that we may serve the One whose kingdom has no end.<br>Blessing, glory and honor be to God forever. Amen.&rdquo;',
     'Stone-Campbell Dialogue, Nashville, June 2000', 'The affirmation they signed', 'conf00',
     'The whole affirmation, as signed by all seventeen, from all three streams, after the confession. Read it slowly; the room may recognize itself in it, as the Churches of Christ and Christian Church members did (&ldquo;That&rsquo;s us&rdquo;). Next: where it came from. Source: disciplescuim.org (copy in decks/src/week12/texts).', size='clamp(15px,2.9vmin,38px)', width='78ch'))
A(CARD('Their affirmation of faith came from the 1968 document<br>' + G('that sealed the second split.'),
  'Newell Williams&rsquo;s account (&ldquo;How It All Began,&rdquo; <i>Leaven</i> 23.2, 2015): the group drafted an affirmation; the Churches of Christ members exclaimed &ldquo;That&rsquo;s us&mdash;that&rsquo;s the Churches of Christ!&rdquo; Then he told them it was the Preamble to the Disciples&rsquo; <i>Design</i>, &ldquo;the adoption of which in 1968 had sealed the separation.&rdquo; &ldquo;The initial euphoria quickly subsided.&rdquo; They changed three things (the &ldquo;authority&rdquo; of Scripture; communion &ldquo;each week&rdquo;; &ldquo;As disciples of Christ&rdquo;) and signed it.', 'The irony'))
A(CARD('Abilene, October 4, 2009: three streams,<br>' + G('one table.'),
  'The Great Communion, the bicentennial of the <i>Declaration and Address</i>: about 800 people from four Churches of Christ, three Christian Churches and First Christian (Disciples) at Abilene Christian University&rsquo;s Moody Coliseum; Douglas Foster preached (ACU <i>Optimist</i>, Oct. 7, 2009). Cane Ridge, Forbes Field, Abilene, the space station: the table keeps calling us back.', 'The Great Communion'))

# ---------- IDEAS AND DISCUSSION ----------
IDEAS = [
    ('Unity is defined by what we would not sacrifice.', 'We would not give up freedom of conscience or the priesthood of all believers, and that became our defining character.'),
    ('Priesthood is the center.', 'Every practice we have is the priesthood of all believers, embodied: in the water, at the table, in the Book, in reason, in the assembly, in song.'),
    ('Unity is recognition.', 'We hold the whole church&rsquo;s deepest values, so we belong to the whole church, and we recognize the priesthood wherever Christ&rsquo;s image is found. That is what &ldquo;catholic&rdquo; means.'),
]
A('<section data-a=sec-ideas class="slide room"><div class=eyebrow>Today&rsquo;s ideas</div>'
  '<div class="litany ideasum" style="text-align:left;gap:2vmin;margin-top:2vmin">'
  + ''.join('<div class="no frag" style="font-size:clamp(34px,7vmin,90px)"><span style="color:var(--gold);display:inline-block;width:1.4em">%d.</span>%s</div>' % (n, h) for n, (h, _) in enumerate(IDEAS, 1))
  + '</div><aside class=notes>Three clicks. ' + ' '.join('%d. %s' % (n, t) for n, (_, t) in enumerate(IDEAS, 1)) + '</aside></section>')
A(CARD('What&rsquo;s<br>' + G('beautiful here?'), 'The question asked at the end of every chapter, now for the whole semester. Ask the room; your own answer came just before.', 'Our class questions'))
A(BULLETS('The priesthood of all believers', [
    'Empowered to ' + G('serve at the table,') + ' and to ' + G('baptize:') + ' the meaning of our baptism.',
    'Empowered to ' + G('ordain our ministers,') + ' and so to recognize all ordinations across the church as valid.',
    'Empowered to ' + G('select our leaders,') + ' and keep them accountable to us.',
    'Practiced in communion, in baptism, in Scripture as common ground, ' + G('in singing.')],
  'Four clicks. Micah&rsquo;s personal answer (2026-12-15): &ldquo;My personal answer is Priesthood of All Believers.&rdquo; Brush Run ordained by the choice of the people (Chapter 6); any member may serve the table and baptize (Errett: members &ldquo;may baptize, administer the Lord&rsquo;s Supper&rdquo;). Because a congregation can ordain, we can recognize every church&rsquo;s ordinations as valid.', size='clamp(24px,5vmin,66px)'))
# Errett moved here from the hidden generation card (Micah, 2026-12-18: "the errett quote ... is gold")
A(QK('&ldquo;The distinction of clergy and laity is not known among us. ' + GOLDQ('All Christians are royal priests to God.') + '&rdquo;',
     'Isaac Errett, <i>Our Position</i> (about 1873) &middot; in Young, <i>Historical Documents Advocating Christian Union</i> (1904), p. 312', 'We kept it', 'err',
     'Errett edited the <i>Christian Standard</i>. Next: &ldquo;Preachers, teachers and rulers are not a caste in any sense.&rdquo; Without elders, &ldquo;our members are taught to meet, to keep the ordinances&hellip; and may baptize, administer the Lord&rsquo;s Supper.&rdquo; Also: in matters of opinion &ldquo;we allow the largest liberty&rdquo; (p. 300); and the return &ldquo;is incomplete so long as rival and jarring sects are found in place of the one catholic apostolical church&rdquo; (p. 319). Checked against Young&rsquo;s reprint (OCR); the original is not in the database.', size='clamp(44px,8.6vmin,112px)', width='24ch'))
# Micah, 2026-12-15: "The other thing I find beautiful and worth carrying forward is 'openness to all that is truly rational', pulling from
# Benedict and from our anti-creedal position. I might pull back in AC's idea about creeds as the source of all disbelief. I might point out that
# in God's future, we will embrace the renewal of creation, and thus implicitly all science and technology."
A(CARD('And:<br>' + G('openness to all that is truly rational.'),
  'Micah (2026-12-15): the other thing beautiful here, and worth carrying forward. It comes from two places: Benedict, and our refusal of creeds.', 'Worth carrying forward'))
A(BORROW(w11, 'open to all that is truly rational.', 'Borrowed from Chapter 11 as taught. From Benedict.'))
A(BORROW(w11, 'But for it Deism, Atheism, and Scepticism', 'Borrowed from Chapter 11 as taught. From our refusal of creeds: Campbell thought the creed system, not reason, was what drove people to unbelief. No creed, so nothing true for us to fear.'))
A(CARD('Remain open.<br>' + G('Study for yourself.'),
  'Micah&rsquo;s mother&rsquo;s takeaway from the class (Micah, 2026-12-15: &ldquo;That one connects to my mom&rsquo;s takeaway as well&rdquo;). Openness to all that is truly rational, said plainly: no creed to protect, so nothing true to fear; the Bible in your own hands (Chapter 3); Maldon, &ldquo;read ther on myselfe.&rdquo;', 'A takeaway'))
A(CARD('In God&rsquo;s future, creation is renewed,<br>' + G('so all science and technology are ours to embrace.'),
  'Micah (2026-12-15). &ldquo;Behold, I make all things new&rdquo; (Revelation 21:5); &ldquo;the creature itself also shall be delivered from the bondage of corruption into the glorious liberty of the children of God&rdquo; (Romans 8:21). If God means to renew creation, not discard it, then learning how creation works, and putting it to use, belongs to that future. Chapter 11: the church as the home of reason and science; Victor Glover taking communion on the International Space Station, 2020Victor Glover taking communion in space (Chapter 10&rsquo;s close)ndash;21 (Chapter 11&rsquo;s close; no source says he took it on Artemis II).', 'The future'))
A('<section class="slide room"><div class=eyebrow>&#9670; What&rsquo;s worth carrying forward? &middot; for discussion</div>'
  '<h2 style="max-width:none;font-size:clamp(36px,8vmin,104px);line-height:1.2">How do we embody <span style="color:var(--gold)">God&rsquo;s future</span></h2>'
  '<div class="sub frag" style="max-width:none;font-size:clamp(26px,5.4vmin,70px);margin-top:2.4vmin">the priesthood of all believers, the unity of God&rsquo;s people, the renewal of creation, openness to all that is truly rational</div>'
  '<h2 class=frag style="max-width:none;font-size:clamp(36px,8vmin,104px);margin-top:2.4vmin">in a microcosm, <span style="color:var(--gold)">in our churches today?</span></h2>'
  '<aside class=notes>Two clicks: one question, built in its parts. Micah (2026-12-15): what is worth carrying forward is this question. Leave it open with the room; then the song.</aside></section>')
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>The site: stone-campbell.micahredding.com. Every chapter&rsquo;s slides and sources are there.</aside>',
          w3b.pick('stone-campbell.micahredding.com'), flags=re.S).replace('<h2 class=url>stone-campbell.micahredding.com</h2>',
          '<h2 class=url style="letter-spacing:.02em"><span style="color:var(--gold)">stone-campbell</span><span style="color:#ede4d3;opacity:.75">.micahredding.com</span></h2>', 1))

# ---------- WE SING ----------
# Micah, 2026-12-18: no singing in class; the closing song is kept here, hidden
HIDE(BG(ST('We sing<br>' + G('the whole church&rsquo;s song.'),
  'Kethe&rsquo;s Psalm 100 (1560&ndash;61), to Old Hundredth, from the Genevan Psalter of 1551 (Louis Bourgeois): sung by Christians in every place for four and a half centuries. &ldquo;All people&rdquo;: all those in every place. Then the Doxology to the same tune. Text in a standard nineteenth-century form (<i>The Hawaiian Hymnal</i>, 1862): &ldquo;flock&rdquo; began as a printer&rsquo;s slip for Kethe&rsquo;s &ldquo;folk&rdquo;. Behind: the French Genevan Psalter (Lyon, 1562), Psalm 134, with the melody. If the room allows, stand in a ring, as at Austintown, where each could &ldquo;see all the rest.&rdquo;', 'We sing'), 'geneva-psalter-1562.jpg', .25))
for i in (1, 2, 3):
    HIDE(_verse(PS100[i], 'Psalm 100 &middot; William Kethe, 1561 &middot; Old Hundredth', 'Stanza %d of 4 (stanza 1 was sung in the lead-in).' % (i + 1), 'ps100'))
HIDE(_verse(('Praise God, from whom all blessings flow,', 'Praise him all creatures here below,', 'Praise him above, ye heavenly host,', 'Praise Father, Son, and Holy Ghost.'),
         'The Doxology &middot; Old Hundredth', 'Thomas Ken (1695/1709), the last stanza of his morning and evening hymns; sung across the whole church. Sing, and end.', 'kw'))
A(BLACK)

# ---------- SIDE PATHS BROUGHT BACK FROM EARLIER CHAPTERS (Micah, 2026-12-18: "Put all the side paths up, as side paths. I'll look over them and see.") ----------
# Each is copied as taught from its own chapter's slides (quotations checked there), marked with invisible anchors (<!--spN-a--> / <!--spN-b-->),
# and inserted after the Chapter 12 spine slide it hangs from. Labels and anchors are listed in decks/src/week12map/build.py (SIDE).
_W = {}
def _chapter(week):
    if week not in _W:
        _W[week] = {'week8': w8, 'week9': w9, 'week10': w10, 'week11': w11}.get(week) or _load(week + 'slides_sp', week + '/slides.py')
    return _W[week].S
def LIFT(week, first, last=None, until=None):
    src = _chapter(week)
    i = next(k for k, x in enumerate(src) if first in x)
    if until is not None:
        j = next(k for k, x in enumerate(src) if until in x and k > i) - 1
    else:
        j = next(k for k, x in enumerate(src) if (last or first) in x and k >= i)
    return src[i:j + 1]
def _tag(slide, mark, note):
    slide = re.sub(r'(<section\b[^>]*>)', lambda m: m.group(1) + mark, slide, count=1)
    return slide.replace('<aside class=notes>', '<aside class=notes>' + note + ' ', 1) if note else slide
SIDEPATHS = []   # (label, chapter, after-anchor in Chapter 12, slides)
def HANG(label, chapter, after, slides):
    n = sum(1 for x in SIDEPATHS if x[1] != 'Chapter 12') + 1
    slides = list(slides)
    slides[0] = _tag(slides[0], '<!--sp%d-a-->' % n, 'Side path from %s, as taught.' % chapter)
    slides[-1] = _tag(slides[-1], '<!--sp%d-b-->' % n, '')
    SIDEPATHS.append((label, chapter, after, slides))
def _w5(first, last=None, until=None): return LIFT('week5', first, last, until)
def _w7(first, last=None, until=None): return LIFT('week7', first, last, until)

# ---------- CHAPTER 12'S OWN SIDE PATHS (Micah, 2026-12-18: "Mission societies can be a section. Instrumental music can be a section.
# Both of those can be side paths for the divorce section.") Hung first off the timeline. ----------
_INSTR, _SOC = [], []
_INSTR.append('<section class="slide"><div class=eyebrow><i>Gospel Advocate</i>, May 11, 1899, p. 302</div>'
  '<div style="display:flex;justify-content:center;margin-top:1vmin"><img src="%s" alt="J. H. Lawson on the two churches at Sherman, Texas, and the notice Bargains in Organs directly below" style="max-height:80vh;max-width:90vw;object-fit:contain;background:#f4efe4;padding:1.2vmin;filter:sepia(.25)"></div>'
  '<aside class=notes>Sherman, Texas, 1899. J. H. Lawson, &ldquo;Field Gleanings,&rdquo; written April 6: he and Brother Holsapple were &ldquo;selected by the elders of the two churches,&rdquo; the Central Church and the Houston Street Church, to settle &ldquo;the differences between the two bodies.&rdquo; &ldquo;Brother Holsapple said he could not agree to remove the organ, and unless we were willing to accept the organ, a union could not be effected. I told him that we could never consent to the use of anything unscriptural in the worship; so the meeting came to a close.&rdquo; Directly under his signature, on the same page of the same paper: &ldquo;Bargains in Organs&rdquo; (a Nashville dealer, &ldquo;the Estey and other fine makes&rdquo;), and &ldquo;A Piano for Sale&rdquo; from the Gospel Advocate Publishing Company itself. Let the room find it. The fight was in the church, not the parlor. Scan: Internet Archive, gospel-advocate-1899 (images/SOURCES.md); text checked against the database OCR.</aside></section>' % w9.b64('ga1899-p302-sherman-organs.jpg'))
_INSTR.append('<section class="slide"><div class=eyebrow>The same page</div>'
  '<div style="display:flex;justify-content:center;margin-top:1vmin"><img src="%s" alt="Lawson: Brother Holsapple could not agree to remove the organ; the meeting came to a close. Below his signature: Bargains in Organs" style="max-height:82vh;max-width:90vw;object-fit:contain;background:#f4efe4;padding:1.2vmin;filter:sepia(.25)"></div>'
  '<aside class=notes>Zoomed from the same page: the end of Lawson&rsquo;s report, &ldquo;Brother Holsapple said he could not agree to remove the organ&hellip; so the meeting came to a close,&rdquo; and, under his signature, &ldquo;Bargains in Organs.&rdquo; The two churches were not divided over whether anyone owned an organ. Gospel Advocate, May 11, 1899, p. 302.</aside></section>' % w9.b64('ga1899-p302-zoom.jpg'))
_INSTR.append(QK('&ldquo;Instrumental music&hellip; was more divisive than other differences because it was highly visible and something in which those conscientiously opposed ' + GOLDQ('could not participate, forcing them to meet separately.') + '&rdquo;',
     'Everett Ferguson, &ldquo;Instrumental Music,&rdquo; <i>Encyclopedia of the Stone-Campbell Movement</i> (2004), p. 415', 'Why the organ divided', 'ferg',
     'Omitted: &ldquo;took a prominent place in the controversy and&rdquo;. Ferguson (Abilene Christian, a historian of early Christian worship) frames it as conscience in a shared act; the next card is our reading. He also notes that larger and wealthier churches wanted organs along with &ldquo;expensive buildings, padded pews, stained glass, pastors as clergymen,&rdquo; and that &ldquo;Both sides have accused the other of causing the division&rdquo; (p. 416).', size='clamp(36px,7.2vmin,94px)', width='30ch'))
_SOC.append(CARD('1849: the American Christian Missionary Society.<br>' + G('Campbell, its president.'),
  'The first national convention, Cincinnati, October 1849, organized the society; Alexander Campbell was elected president, &ldquo;from its organization till his decease&rdquo; (the Board&rsquo;s resolution, 1866). Is a society beyond the congregation scriptural? That became the first fault line, with the organ. Then the women&rsquo;s board (1874), McGarvey, Combs and Cassius. Research: database, 08 Timelines, Campbell Associations; <i>The Division of 1906</i>.', 'The missionary societies'))
_SOC.append(CWBM)
_SOC.append(QK('&ldquo;I was president of a missionary society ' + GOLDQ('before I wrote a line in opposition to the use of instrumental music.') + '&rdquo;',
     'J. W. McGarvey &middot; <i>Gospel Advocate</i>, January 27, 1898, pp. 60&ndash;61', 'Neither side', 'mcg98',
     'McGarvey, president of the College of the Bible, the leading scholar against the organ and a lifelong officer of the missionary society; he answered the <i>Advocate</i> in its own pages. When his Lexington church brought in an organ (1902&ndash;03) he asked for a letter and moved to another congregation without &ldquo;public opposition&rdquo; (<i>Autobiography</i>, pp. 61&ndash;66). Larimore, pressed in 1897 to take a side, answered with his own baptism and, as Douglas Foster quotes him (<i>Christian Standard</i> 1897, pp. 965&ndash;67): &ldquo;They may refuse to recognize or fellowship or affiliate with ME; but I will NEVER refuse to recognize or fellowship or affiliate with them&mdash;NEVER.&rdquo; Secondhand: check in <i>Letters and Sermons of T. B. Larimore</i> (ACU digital commons) before putting it on a slide.', size='clamp(40px,8.4vmin,108px)', width='26ch'))
_SOC.append(QK('&ldquo;' + GOLDQ('Dollar marks') + ' are on our speeches and our programs and our prayers.&rdquo;',
     'George H. Combs, president of the American Christian Missionary Society, at Norfolk &middot; <i>Christian-Evangelist</i>, October 31, 1907, p. 1392', 'Money', 'ce07',
     'The society&rsquo;s own president, the year of the census letter. He wanted the pulpit to have &ldquo;room for our Lipscombs and Sewells and Hardings, opponents of missionary societies&hellip;&rdquo; Lipscomb (1907): &ldquo;As they increased in number and wealth, many desired to become popular also.&rdquo; McGarvey (1898) accused the other side of &ldquo;hoarding their money&rdquo; from missions.', size='clamp(48px,10vmin,128px)', width='20ch'))
_SOC.append(QK('&ldquo;I have always said that societies might be a good thing for white Christians, ' + GOLDQ('but it was bad for my people.') + '&rdquo;',
     'S. R. Cassius, &ldquo;Our Colored Disciples,&rdquo; <i>Christian-Evangelist</i>, October 10, 1901, p. 1301', 'From Oklahoma Territory', 'cas01',
     'Context (Micah, 2026-12-20: &ldquo;I need to know what it&rsquo;s in relation to&rdquo;): a letter to the <i>Christian-Evangelist</i> (signed Tohee, Okla., Sept. 29, 1901), mostly an appeal for help: ten years of work, from three disciples to 150 across three counties; the Tohee Industrial School; his home about to be foreclosed. Earlier in the letter: &ldquo;When the convention met in Nashville, I went there to see if the negro board of education and evangelization would help me. I was told that it would be ten years before any help could be given to this work, and I told them that in ten years the work would not need the board, and praise the Lord! I did not miss it.&rdquo; Just before the quote: &ldquo;I have not fought organized work, except to keep it away from my race.&rdquo; The reason he gives right after: &ldquo;My people like office too well to have the temptation of being heads of societies placed before them.&rdquo; So: the society&rsquo;s board had told him to wait ten years, and he did not want the societies&rsquo; offices among Black churches. Samuel Robert Cassius (1853&ndash;1931), born enslaved in Virginia; later with the Churches of Christ. Portrait: from the class site (see SOURCES.md).', size='clamp(40px,8.4vmin,108px)', width='26ch'))
_SOC.append(QK('&ldquo;a general organization of the churches under ' + GOLDQ('a missionary society with a moneyed membership') + '&hellip; This is a subversion of the fundamental principle on which the churches were based.&rdquo;',
     'David Lipscomb to the Director of the Census, June 22, 1907 &middot; <i>Gospel Advocate</i>, July 18, 1907, p. 457', 'Lipscomb on the society', 'ga07',
     'Added 2026-12-18 (Micah: &ldquo;add a Lipscomb quote on the societies&rdquo;). Omitted at the ellipsis: &ldquo;and the adoption of instrumental music in the worship.&rdquo; He named both together. The sentence before: &ldquo;As they increased in number and wealth, many desired to become popular also, and sought to adopt the very human inventions that in the beginning of the movement had been opposed.&rdquo; &ldquo;Moneyed membership&rdquo;: the society&rsquo;s constitution gave votes by payment ($10 a year for a church delegate; $20 for life membership), which the 1910 census sketch names as the clause that gave most offense. Not on the slide: &ldquo;the church, God&rsquo;s only missionary society&rdquo; is C. A. Wheeler (<i>Advocate</i>, 1908), not Lipscomb.', size='clamp(36px,7.4vmin,96px)', width='30ch'))
def OWN(label, tag, after, slides):
    slides = list(slides)
    slides[0] = _tag(slides[0], '<!--sp%s-a-->' % tag, '')
    slides[-1] = _tag(slides[-1], '<!--sp%s-b-->' % tag, '')
    SIDEPATHS.append((label, 'Chapter 12', after, slides))
# (2026-12-20: the instrument and the societies moved to the spine, see CONSOLIDATED below)
HANG('Two ways not to become a sect', 'Chapter 5', '1804: they gave up their own body', _w5('<h2 style="max-width:none">Two ways not to become a sect</h2>', 'they became Baptists.'))
HANG('Creeds as tests', 'Chapter 5', 'We would not sacrifice: conscience', _w5('Side path &middot; creeds as tests', 'They may not fence the table.'))
HANG('Who may ordain?', 'Chapter 6', 'ordained their own minister.', _w5('<div class=eyebrow>Church government &middot; a resource</div>', 'Every other office answers to that'))
HANG('Who may serve?', 'Chapter 6', 'Anyone may serve at the table', _w5('<h2>Who serves the table?</h2>', 'Hosted by any.'))
HANG('The church as a microcosm', 'Chapter 7', 'practiced today as a microcosm.', _w7('The church as a microcosm</h2>', until='Practicing the future today</h2>'))
HANG('Practicing the future today', 'Chapter 7', 'practiced today as a microcosm.', _w7('Practicing the future today</h2>', until='In detecting the false gospels'))
HANG('Kings and priests, 1830', 'Chapter 7', '<div class=eyebrow>Baptism</div>', _w7('Side path &middot; kings and priests, 1830', 'without the intervention of a mediator'))
HANG('Your questions', 'Chapter 5', 'in the whole Body of Christ.', _w5('<h2 style="max-width:none">Your questions</h2>', 'Uniformity in God&rsquo;s time.'))
HANG('Wright on unity', 'Chapter 9', 'attacked the <i>practices,</i>', LIFT('week9', 'Side path &middot; Wright on unity', 'Wright: not uniformity'))
HANG('Campbell on unity', 'Chapter 9', 'attacked the <i>practices,</i>', LIFT('week9', 'Side path &middot; Campbell on unity', 'Three kinds of thing'))
HANG('Lunenburg', 'Chapter 10', 'Who is a Christian?', LIFT('week10', 'Side path &middot; Lunenburg', 'innocent when it is involuntary'))
HANG('The whole history of division', 'Chapter 8', 'How one movement became three churches', LIFT('week8', 'Two thousand years of division &middot; 1', until='come together?</span></h2>'))
HANG('Garrison, 1891', 'Chapter 11', 'The motto turned around', LIFT('week11', 'perpetual progress in the knowledge of our Lord Jesus Christ'))
HANG('The reform continues', 'Chapter 11', 'Fossilization', LIFT('week11', 'The reform continues', 'ours to continue in our time'))
HANG('Deism, Atheism, Skepticism', 'Chapter 11', 'Our movement carried them forward', LIFT('week11', 'data-a=deism'))

# ---------- UNITY WITH THE WHOLE BODY: FOUR WAYS (Micah, 2026-12-20) ----------
# "I'm trying to capture the idea of unity with the whole body of Christ, and I think what ultimately is 4 different ways. One is Thomas
# Campbell's way. We recognize it. We recognize that it exists. The Church of Christ consists of everyone who has faith in Christ. 2 is the
# way in which we carry on these concerns that are universal concerns in the body of Christ. They are particularly potent in Protestantism,
# but they go all the way back to the root of our faith. 3 is that if people ever want to join with us in visible unity. Yeah. Or join with
# each other in visible unity. I don't think it will be on the basis of creeds, which most churches already share and aren't uniting them.
# It will be on the basis of, first of all, this recognition and an understanding of that our unity consists in the fact that we profess
# that Jesus is the Christ. And 4, we have these practices that attempt to embody that unity. And those practices are also the ecumenical
# practices. They are the ones that have been already part of the story of the universal church and the ecumenical movements within it."
# Placed in the CONSOLIDATED spine below (section "Catholic, open, embodied").
_M4 = 'Micah (2026-12-20): '
FOUR = LIST('Unity with the whole Body of Christ', 'Unity, four ways', [   # Micah, 2026-12-20: "It should be 'Unity, four ways'" (was 'Four ways', then 'We are catholic')   # Micah, 2026-12-20: "'Four ways', replace with We are catholic"
    '<span style="color:var(--gold)">1.</span> We ' + G('recognize') + ' it.',
    '<span style="color:var(--gold)">2.</span> We ' + G('carry') + ' the whole church&rsquo;s concerns.',
    '<span style="color:var(--gold)">3.</span> We offer a ' + G('ground') + ' for visible unity.',
    '<span style="color:var(--gold)">4.</span> We ' + G('practice') + ' it.'],
  'Four clicks. ' + _M4 + '&ldquo;I&rsquo;m trying to capture the idea of unity with the whole body of Christ, and I think what ultimately is 4 different ways.&rdquo; Since 2026-12-20 a recap after the four slides, just before &ldquo;What is the Church of Christ?&rdquo;',
  size='clamp(32px,6.6vmin,86px)', gap='2.6vmin')
WAY1 = CARD('1. We recognize it.<br>' + G('The Church of Christ is everyone who has faith in Christ.'),
  _M4 + '&ldquo;One is Thomas Campbell&rsquo;s way. We recognize it. We recognize that it exists. The Church of Christ consists of everyone who has faith in Christ.&rdquo; Proposition 1: &ldquo;all those in every place that profess their faith in Christ.&rdquo; Recognition, not creation: the unity is already there.', 'Four ways &middot; 1')
WAY2 = CARD('2. We carry the whole church&rsquo;s concerns.<br>' + G('Strongest in Protestantism, rooted in the faith itself.'),
  _M4 + '&ldquo;2 is the way in which we carry on these concerns that are universal concerns in the body of Christ. They are particularly potent in Protestantism, but they go all the way back to the root of our faith.&rdquo; Conscience, the priesthood, Scripture in every hand, reason, the table: not ours alone.', 'Four ways &middot; 2')
WAY3 = CARD('3. If Christians ever unite visibly,<br>' + G('it will be on the confession that Jesus is the Christ.'),   # merged with WAY3B (Micah, 2026-12-20: "merge 52-53")
  _M4 + 'Merged with the next slide (Micah, 2026-12-20). ' + _M4 + '&ldquo;3 is that if people ever want to join with us in visible unity&hellip; Or join with each other in visible unity. I don&rsquo;t think it will be on the basis of creeds, which most churches already share and aren&rsquo;t uniting them.&rdquo; Say aloud: most churches already confess the Nicene Creed, and it has not made them one table. Then: &ldquo;It will be on the basis of, first of all, this recognition and an understanding of that our unity consists in the fact that we profess that Jesus is the Christ.&rdquo; Walter Scott: the creed of the church is the Messiahship; &ldquo;By a series of negations, I might exclude every creed in Christendom&hellip; but I would arrive at the above at last&rdquo; (<i>The Messiahship</i>, 1859, p. 275).', 'Four ways &middot; 3')
CONF3 = QK('&ldquo;We receive men of all denominations under heaven &mdash; of all sects and parties, who will make ' + GOLDQ('the good confession, on which Jesus Christ builded his church.') + '&rdquo;',
  'Alexander Campbell, <i>Campbell&ndash;Rice Debate</i> (1844), p. 784', 'The good confession', 'cr44',
  'The confession: Peter&rsquo;s, &ldquo;Thou art the Christ, the Son of the living God&rdquo; (Matt. 16:16). Campbell, same debate, p. 505: &ldquo;Our bond of union is not opinion, nor unity of opinion. It is one Lord, one faith, one baptism, one Spirit, one hope, one God and Father of all.&rdquo; And <i>The Christian System</i>, p. 122: &ldquo;The belief of this one fact, and submission to ONE INSTITUTION expressive of it, is all that is required of Heaven to admission into the church.&rdquo; Research: database, <i>The Good Confession and the Ground of Unity</i> (quote bank N9, U6, N8).',
  size='clamp(38px,7.8vmin,100px)', width='28ch')
WAY3B = CARD('It will be on recognition,<br>' + G('and the confession that Jesus is the Christ.'),
  _M4 + '&ldquo;It will be on the basis of, first of all, this recognition and an understanding of that our unity consists in the fact that we profess that Jesus is the Christ.&rdquo; Walter Scott: the creed of the church is the Messiahship; &ldquo;By a series of negations, I might exclude every creed in Christendom&hellip; but I would arrive at the above at last&rdquo; (<i>The Messiahship</i>, 1859, p. 275).', 'Four ways &middot; 3')
WAY4 = CARD('4. Our practices embody God&rsquo;s future,<br>that unity and priesthood,<br>' + G('as ecumenical practices.'),   # Micah, 2026-12-20
  _M4 + '&ldquo;And 4, we have these practices that attempt to embody that unity. And those practices are also the ecumenical practices. They are the ones that have been already part of the story of the universal church and the ecumenical movements within it.&rdquo; Next: the World Council of Churches on the Supper; then Vatican II on the people&rsquo;s participation; then our practices one by one. Research: database, <i>Arguments/The Ecumenical Movement Recommends Our Practices</i>.', 'Four ways &middot; 4')
LIMA4 = QK('&ldquo;As the eucharist celebrates the resurrection of Christ, ' + GOLDQ('it is appropriate that it should take place at least every Sunday.') + '&rdquo;',
  'World Council of Churches, Faith and Order, <i>Baptism, Eucharist and Ministry</i> (Lima, 1982), Eucharist &sect;31', 'Every Lord&rsquo;s day', 'lima',
  'The ecumenical movement&rsquo;s best-known text: Protestant, Orthodox and Catholic theologians together. Also Lima, Baptism &sect;6: &ldquo;Our common baptism, which unites us to Christ in faith, is thus a basic bond of unity.&rdquo; The Disciples&ndash;Catholic dialogue (1992, &sect;8) describes our movement as coming &ldquo;from the desire to lead the Church towards a unity rooted in the weekly celebration of the Lords Supper.&rdquo; Honest limits: Lima is a convergence text, not a decision of any church; it expects an ordained minister to preside, and it says baptism &ldquo;is an unrepeatable act.&rdquo; Australia&rsquo;s Churches of Christ answered Lima: we &ldquo;celebrate the Lord&rsquo;s supper at least each Sunday (&sect;31).&rdquo;',
  size='clamp(40px,8.2vmin,104px)', width='26ch')

# ---------- WHAT I ADMIRE (Micah, 2026-12-20, dictated) ----------
# "This is what I admire about this story. The story of people who were willing to break through barriers to try to recognize the unity of
# the body of Christ. People who are willing to take risks, to go against religious authorities. People who were willing to fight violence
# itself to try to bring about unity. People who were willing to go to great lengths to recognize the priesthood of all believers, to affirm,
# to recognize their freedom of conscience, and try to extend unity with them across that freedom. People who are willing to sacrifice their
# own institutions, the things that they had themselves built, to pursue that unity. A tradition of challenging and critiquing tradition. [...]
# Most fundamentally, a tradition, a movement of people who were willing at any point to challenge everything that had come before. To
# challenge and reconsider. To open themselves to all that was truly rational. And to open themselves to the entirety of the body of Christ.
# And to imagine that it was bigger and broader and wilder than most others had dared to dream."
# ([...]: a few lines the dictation picked up from elsewhere, left out.)
_MA = 'Micah (2026-12-20): '
ADMIRE = CARD('This is what I admire<br>' + G('about this story.'),
  _MA + '&ldquo;This is what I admire about this story.&rdquo; My answer to &ldquo;What&rsquo;s beautiful here?&rdquo;, after the room&rsquo;s (Micah, 2026-12-20: &ldquo;I think this take on the story is what I find beautiful here&rdquo;).', 'What I find beautiful')
PEOPLE = LIST('What I admire', 'People who were willing', [
    'to break through barriers to ' + G('recognize the unity') + ' of the body of Christ.',
    'to take risks, to go ' + G('against religious authorities.'),
    'to ' + G('fight violence itself') + ' to bring about unity.',
    'to go to great lengths to recognize ' + G('the priesthood of all believers.'),
    'to affirm ' + G('freedom of conscience,') + ' and extend unity across it.',
    'to ' + G('sacrifice their own institutions,') + ' the things they had built.'],
  'Six clicks. ' + _MA + '&ldquo;The story of people who were willing to break through barriers to try to recognize the unity of the body of Christ. People who are willing to take risks, to go against religious authorities. People who were willing to fight violence itself to try to bring about unity. People who were willing to go to great lengths to recognize the priesthood of all believers, to affirm, to recognize their freedom of conscience, and try to extend unity with them across that freedom. People who are willing to sacrifice their own institutions, the things that they had themselves built, to pursue that unity.&rdquo; From the semester: Cane Ridge&rsquo;s one table; Thomas Campbell before his synod and Stone before his; Campbell&rsquo;s <i>Address on War</i> (1848) and Lipscomb&rsquo;s refusal to fight; Brush Run ordaining its own; the Springfield Presbytery willing itself to die (1804); the Mahoning Association dissolving itself (1830).',
  size='clamp(26px,5.6vmin,72px)', gap='1.8vmin')
CHALLENGE = CARD('A tradition of challenging<br>' + G('and critiquing tradition.'), _MA + '&ldquo;A tradition of challenging and critiquing tradition.&rdquo;', 'What I admire')
FUNDAMENTAL = LIST('Most fundamentally', 'A movement willing, at any point,<br>' + G('to challenge everything that had come before.'), [
    'To challenge and reconsider.', 'To open themselves to ' + G('all that was truly rational.'), 'To open themselves to ' + G('the entirety of the body of Christ.')],
  'Three clicks. ' + _MA + '&ldquo;Most fundamentally, a tradition, a movement of people who were willing at any point to challenge everything that had come before. To challenge and reconsider. To open themselves to all that was truly rational. And to open themselves to the entirety of the body of Christ.&rdquo;',
  size='clamp(30px,6.2vmin,80px)', gap='2.4vmin').replace('class=litany style="text-align:left;', 'class=litany style="text-align:center;', 1)
WILDER = CARD('And to imagine it was bigger and broader and wilder<br>' + G('than most others had dared to dream.'),
  _MA + '&ldquo;And to imagine that it was bigger and broader and wilder than most others had dared to dream.&rdquo; Our wild democracy. Let it land; then the class&rsquo;s turn.', 'What I admire')

ADMIRED = LIST('What I admire', 'This is what I admire about this story.', [   # Micah, 2026-12-20: "58-61 combine into one slide"
    'People willing to ' + G('recognize the unity') + ' of the body of Christ: to defy religious authorities, fight violence itself, recognize ' + G('the priesthood of all believers') + ' and ' + G('freedom of conscience,') + ' and sacrifice their own institutions.',
    'A tradition of ' + G('challenging and critiquing tradition.'),
    'Willing at any point to ' + G('challenge everything') + ' that had come before; open to ' + G('all that was truly rational') + ' and to ' + G('the entirety of the body of Christ.'),
    'And to imagine it was bigger and broader and wilder ' + G('than most others had dared to dream.')],
  'Four clicks. ' + _MA + 'one slide for the four that were here (&ldquo;People who were willing&rdquo;, &ldquo;A tradition of challenging&rdquo;, &ldquo;Most fundamentally&rdquo;, &ldquo;bigger and broader and wilder&rdquo;; set aside, not deleted). His words in full: &ldquo;The story of people who were willing to break through barriers to try to recognize the unity of the body of Christ. People who are willing to take risks, to go against religious authorities. People who were willing to fight violence itself to try to bring about unity. People who were willing to go to great lengths to recognize the priesthood of all believers, to affirm, to recognize their freedom of conscience, and try to extend unity with them across that freedom. People who are willing to sacrifice their own institutions, the things that they had themselves built, to pursue that unity. A tradition of challenging and critiquing tradition. &hellip; Most fundamentally, a tradition, a movement of people who were willing at any point to challenge everything that had come before. To challenge and reconsider. To open themselves to all that was truly rational. And to open themselves to the entirety of the body of Christ. And to imagine that it was bigger and broader and wilder than most others had dared to dream.&rdquo; Our wild democracy. Let it land; then the class&rsquo;s turn.',
  size='clamp(22px,4.3vmin,54px)', gap='2.2vmin')

# ---------- MORE WOMEN (Micah, 2026-12-20: "Sure sounds good") ----------
def TEXTINFO(eyebrow, name, lines, note):   # INFO without a picture
    return ('<section class="slide"><div class=eyebrow>%s</div>'
            '<h2 style="max-width:none;font-size:clamp(38px,8vmin,100px);margin:1vmin 0 3vmin">%s</h2>'
            '<div style="text-align:left;max-width:78vw;margin:0 auto">%s</div><aside class=notes>%s</aside></section>') % (
        eyebrow, name,
        ''.join('<div style="font-size:clamp(22px,4.6vmin,60px);line-height:1.25;margin:0 0 1.8vmin;padding-left:1em;text-indent:-1em"><span style="color:var(--gold)">&bull;</span> %s</div>' % l for l in lines),
        note)
CRANK = TEXTINFO('1863&ndash;1948 &middot; Illinois', 'Sadie McCoy Crank', [
    'An evangelist: at her meetings people came forward ' + G('to confess Christ.'),
    'So the church ' + G('ordained her,') + ' Marceline, Illinois, March 17, 1892.',
    'Baptized ' + G('5,000 to 7,000;') + ' organized or reorganized 50 rural churches.',
    'In 1893 alone: 127 added to the churches in 188 days.'],
  'Encyclopedia, &ldquo;Crank, Sarah Catherine (Sadie) McCoy&rdquo; (Debra B. Hull): church authorities were &ldquo;torn between denying those confessions and recognizing a woman&rsquo;s authority to receive them,&rdquo; and ordained her. She also officiated at 361 weddings and more than 1,000 funerals, and worked with the women&rsquo;s board and the WCTU. Haynes, <i>History of the Disciples of Christ in Illinois</i> (1915), p. 651: &ldquo;Miss Sadie McCoy, who married Min. J. R. Crank &mdash; she was employed by the State Mission Board in 1893 and added 127 people to the churches in 188 days of service.&rdquo; Her home church, Mt. Pleasant, &ldquo;gave&hellip; Mrs. Sadie McCoy Crank&hellip; to the ministry&rdquo; (p. 221). The priesthood argument in one person: the people&rsquo;s confession made the ordination. No public-domain portrait found.')
HOLMAN = TEXTINFO('1850&ndash;1915 &middot; Tennessee', 'Silena Moore Holman', [
    'President of the Tennessee WCTU for fifteen years; mother of eight.',
    '1888: in Lipscomb&rsquo;s own <i>Gospel Advocate:</i> ' + G('&ldquo;Let Your Women Keep Silence.&rdquo;'),
    'Argued that a woman who knew the Bible could ' + G('teach it to men and women.'),
    'Debated him for years, and over wine at the Lord&rsquo;s table too.'],
  'Encyclopedia, &ldquo;Holman, Silena Moore&rdquo; (which misprints her title as &ldquo;Keep Silent&rdquo;). Her article: &ldquo;Let Your Women Keep Silence,&rdquo; <i>Gospel Advocate</i>, Aug. 1, 1888, answering a Bro. Bunner, who had attacked her earlier piece on women teaching Sunday school (&ldquo;A Peculiar People&rdquo;). Lipscomb answered her too. The third line summarizes her argument; her own words follow on the next two slides. She kept the traditional view of the home (the husband as head), and lifted up the women God himself put in positions of power. In the 1890s she stood for the &ldquo;new woman&rdquo;: suffrage, reform work, education, more leadership in the churches. A Church of Christ woman, in Tennessee, arguing in the <i>Advocate</i>: the debate was inside our own house. No public-domain portrait found.')

HOLQ1 = QK('&ldquo;Is it not a violation of this injunction for women to sing in the Church? If not, why not? ' + GOLDQ('They cannot sing and keep silence') + ' or without speaking the words they sing.&rdquo;',
  'Silena Moore Holman, &ldquo;Let Your Women Keep Silence,&rdquo; <i>Gospel Advocate</i>, August 1, 1888', 'Holman&rsquo;s questions', 'hol88',
  'One of a string of questions she put to Bro. Bunner, who had said women may do no public work in the church. Next in her list: &ldquo;Is it not a violation of the injunction when men and women together sing the words written by women? For thus it is women speaking through the voices of others; for a large portion of the songs sung in our churches are written by women?&rdquo; She asks about Gal. 3:28 too: &ldquo;there is neither male nor female; for ye are all one in Christ.&rdquo; The singing church already let women speak. Scan: Internet Archive, gospel-advocate-1888 (OCR breaks &ldquo;si lence&rdquo;; words match).',
  size='clamp(38px,7.8vmin,100px)', width='28ch')
HOLQ2 = QK('&ldquo;Do you think it was a mere accident with no meaning attached, that Christ appeared first to a woman after he had arisen, and that ' + GOLDQ('a woman received the first commission to tell the tidings of the resurrection?') + '&rdquo;',
  'Silena Moore Holman, &ldquo;Let Your Women Keep Silence,&rdquo; <i>Gospel Advocate</i>, August 1, 1888', 'Holman&rsquo;s questions', 'hol88',
  'Her closing question. Then: &ldquo;I am at present making a study of the &lsquo;woman question,&rsquo; and I want to look at it from every possible standpoint. Indeed, it is my custom to study every side of any question that may come before me, in order that I may not mentally grow one-sided.&rdquo; (Remain open; study for yourself.) Earlier, against Bunner: he wrote &ldquo;as if a woman&rsquo;s standpoint and a scriptural standpoint were quite two different things.&rdquo; Mother of seven at the time (&ldquo;the oldest just twelve&rdquo;).',
  size='clamp(36px,7.4vmin,96px)', width='30ch')

# Micah, 2026-12-20: "Include her quotes on a slide. Put his on a side path slide. We probably won't get into the back and forth on it."
HOLPENT = QK('&ldquo;The women were present on the day of Pentecost at that mighty outpouring of the spirit and ' + GOLDQ('men and women alike were equally blessed') + ' with that wonderful baptism that enabled them to speak with tongues and to prophesy. It certainly cannot be said that women did not speak in public on at least one occasion in the New Testament&hellip;&rdquo;',
  'Silena Moore Holman &middot; <i>Gospel Advocate</i>, October 10, 1888', 'Holman on Pentecost', 'hol88b',
  'The sentence ends: &ldquo;where there were as many as one hundred and twenty persons present when they began, and a much larger number when they quit.&rdquo; Her proof: Acts 2:4, &ldquo;they were all filled,&rdquo; with Acts 1:14, &ldquo;these all continued&hellip; with the women.&rdquo; Then Peter &ldquo;told them that the time had come when the Lord had promised he would pour out his Spirit on all flesh; when the sons and the daughters should prophesy.&rdquo; Also: &ldquo;I never could understand how a man could say that woman shall not tell the story of the cross, when she received her commission to do so from the Savior&rsquo;s own lips.&rdquo; Her close: &ldquo;let us, in all charity, and brotherly kindness, at least give each other the credit of being sincere in our convictions, and conscientious in our interpretations.&rdquo; Lipscomb&rsquo;s answer is the side path (down arrow), if asked.',
  size='clamp(30px,6.2vmin,80px)', width='36ch')
DLPENT = QK('&ldquo;Well if our sister will look back into the first chapter she will see ' + GOLDQ('the all did not include the women.') + '&hellip; Now it is not certain a single woman was present, if so they were in addition to the all mentioned.&rdquo;',
  'David Lipscomb, &ldquo;Women in the Church&rdquo; &middot; <i>Gospel Advocate</i>, November 21, 1888', 'Lipscomb answers', 'dl88',
  'Omitted at the ellipsis: his reading of Acts 1:14, &ldquo;These all (apostles) continued with one accord in prayer and supplication, with the women and Mary the mother of Jesus and his brethren,&rdquo; &ldquo;showing that these all were the apostles, and the women and the mother of Jesus and his brethren are in addition to these all&rdquo;; so the &ldquo;all&rdquo; filled at Pentecost (Acts 2:4) were the men. He goes on: &ldquo;This last is positive and there is not the shadow of ground for saying a woman spoke on this occasion&rdquo;; and &ldquo;There is no doubt women received spiritual gifts during the apostolic age, but not the least evidence that these led her to speak in public.&rdquo; Both read the same verse, Acts 1:14, the opposite ways: an inference either way (Proposition 6).',
  size='clamp(34px,7vmin,90px)', width='30ch')
OWN('Lipscomb answers', 'L', 'Holman on Pentecost', [SIDE(DLPENT, 'lipscomb-portrait.jpg')])

# Micah, 2026-12-20: "After 20, give me a picture slide showing the three churches. We have one from earlier in the season, with Stone and
# Campbell and the Three Churches coming out of it" (Chapter 2's tree, borrowed as taught; the week 3 engine fills its portraits)
w2 = _load('w2slides', 'week2/slides.py')
TREE = next(x for x in w2.S if 'treeslide' in x)
TREE = (TREE.replace('<section class="slide treeslide">', '<section class="slide treeslide" style="padding:2vmin 3vmin 6vmin">', 1)
            .replace('<svg class=tree ', '<svg class=tree style="width:min(96vw,150vh);height:auto;display:block;margin:0 auto" ', 1)
            .replace('<aside class=notes>', '<aside class=notes>Borrowed from Chapter 2, as taught (Micah, 2026-12-20). One movement, three churches: the a cappella Churches of Christ, the Christian Churches/Churches of Christ, the Christian Church (Disciples of Christ). How it happened is next. ', 1))

# Micah, 2026-12-20: "I would like to have his words rejecting the break if possible"
SANDCREEK = QK('&ldquo;The evils opposed, we oppose&hellip; This looks very much like a convention unknown to the New Testament exercising judicial and executive functions to oppose error and maintain truth, and ' + GOLDQ('it looks very much like doing the thing they condemn.') + '&rdquo;',
  'David Lipscomb, &ldquo;Sand Creek Address and Declaration&rdquo; &middot; <i>Gospel Advocate</i>, November 17, 1892, p. 725', 'Lipscomb on Sand Creek', 'sc92',
  'Omitted at the ellipsis: &ldquo;But there is no more authority for officers of different congregations to assemble in a meeting or convention to oppose and provide a remedy for these sins of individuals and churches, than there is for individuals and church representatives to assemble to oppose and provide a remedy for the failure of Christians and churches to evangelize the world. This was a convention of the elders to oppose and remedy one class of evils. The society is a convention to oppose and remedy another. Then they say: [the Sand Creek sentence, &lsquo;we can not and will not regard them as brethren&rsquo;] This was signed by the elders and members of six churches.&rdquo; Next: &ldquo;It has been the besetting sin of Christians, when they start out to oppose a wrong, to commit another wrong to oppose this.&rdquo; He had said as much in 1890 (<i>Christian Unity</i>, pp. 28&ndash;29, per the <i>Global History</i>); this is his own restatement, written a few weeks after the Nashville convention. He saw it, he says, only when Sommer printed it: &ldquo;We never saw it before.&rdquo; Unsigned editorial; attributed to Lipscomb by the <i>Global History</i> (p. 81 n. 35), and it follows a piece signed D. L. on the same page.',
  size='clamp(32px,6.6vmin,86px)', width='34ch')

# ---------- CONSOLIDATED (Micah, 2026-12-20) ----------
# "I think we need: Victor Glover intro. Beginning end. / Quiz on shape notes. Need a simpler picture of these shapes on a staff. /
# The Story of Singing as I would have told it / The shape of all the stories as I would have told it / What is the Church of Christ /
# Unpacking that a bit, how we are Catholic, etc. How we open to all the body of Christ, open to all that is truly rational, embodying
# that in our practices. / That's what I find beautiful here / Our class questions / Open questions: Women / Open questions: Divorce /
# Two issues that went to the heart of our movement: / The issue of mission societies. How to maintain freedom? How to avoid the
# influence of money? / The issue of instrumental music. How to avoid replacing the people? How to avoid offending the conscience? /
# Consolidate everything around that I think. Or a side path off of that."
# The spine is rebuilt here from the slides above, found by their visible text; every slide not on the spine goes to a side path
# (or, for section titles that no longer fit, is set aside, listed in _SETASIDE). Nothing above is deleted.
import html as _html
def _plain(x):
    x = re.sub(r'<aside class=notes>.*?</aside>|<style>.*?</style>', ' ', x, flags=re.S)
    x = _html.unescape(re.sub(r'<[^>]+>', ' ', x)).replace('\u2019', "'").replace('\u2018', "'").replace('\u201c', '"').replace('\u201d', '"')
    return re.sub(r'\s+', ' ', x)
_i0 = next(i for i, x in enumerate(S) if 'in their own mouth?' in x)
_i1 = next(i for i, x in enumerate(S) if 'How did we become a church of priests?' in x)
_LEADIN = S[_i0:_i1 + 1]
_POOL = S[:_i0] + S[_i1 + 1:]
_used = set()
def P(text):
    hits = [i for i, x in enumerate(_POOL) if text in _plain(x)]
    assert len(hits) == 1, 'consolidate: %r matches %d slides: %r' % (text, len(hits), [_plain(_POOL[i])[:80] for i in hits])
    _used.add(hits[0]); return _POOL[hits[0]]

# the quiz: shapes on a staff (Micah: "a simpler picture")
def _staff():
    W, H = 900, 330; top, gap = 70, 26
    lines = ''.join('<line x1="40" y1="%d" x2="%d" y2="%d" stroke="#e9dfc9" stroke-width="2.4"/>' % (top + k * gap, W - 40, top + k * gap) for k in range(5))
    clef = '<text x="52" y="%d" font-size="120" fill="#e9dfc9" font-family="serif">&#119070;</text>' % (top + 4 * gap + 14)
    # fa (triangle), sol (round), la (square), mi (diamond): the four shapes of The Southern Harmony, on the notes F, G, A, B
    xs = [270, 430, 590, 750]; ys = [top + 3.5 * gap, top + 3 * gap, top + 2.5 * gap, top + 2 * gap]
    r = 17; gold = '#c9a24a'; out = []
    out.append('<polygon points="%d,%d %d,%d %d,%d" fill="%s"/>' % (xs[0] - r - 4, ys[0] + r - 2, xs[0] + r + 4, ys[0] + r - 2, xs[0] + r + 4, ys[0] - r - 2, gold))
    out.append('<ellipse cx="%d" cy="%d" rx="%d" ry="%d" fill="%s" transform="rotate(-20 %d %d)"/>' % (xs[1], ys[1], r + 4, r - 4, gold, xs[1], ys[1]))
    out.append('<rect x="%d" y="%d" width="%d" height="%d" fill="%s"/>' % (xs[2] - r - 2, ys[2] - r + 4, 2 * r + 4, 2 * r - 8, gold))
    out.append('<polygon points="%d,%d %d,%d %d,%d %d,%d" fill="%s"/>' % (xs[3] - r - 6, ys[3], xs[3], ys[3] - r + 2, xs[3] + r + 6, ys[3], xs[3], ys[3] + r - 2, gold))
    for x, y in zip(xs, ys):
        out.append('<line x1="%d" y1="%d" x2="%d" y2="%d" stroke="%s" stroke-width="3"/>' % (x + r + 3, y, x + r + 3, y - 3.4 * gap, gold))
    names = '<g class="frag">' + ''.join('<text x="%d" y="%d" text-anchor="middle" font-size="44" font-style="italic" fill="%s" font-family="serif">%s</text>' % (x, top + 4 * gap + 78, gold, n) for x, n in zip(xs, ('fa', 'sol', 'la', 'mi'))) + '</g>'
    return '<svg viewBox="0 0 %d %d" style="width:min(86vw,140vh);height:auto" role="img" aria-label="Four shape notes on a staff: triangle, round, square, diamond">%s%s%s%s</svg>' % (W, H, lines, clef, ''.join(out), names)
QUIZ = ('<section data-a=sec-quiz class="slide"><div class=eyebrow>Quiz</div>'
  '<h2 style="max-width:none;font-size:clamp(40px,7.4vmin,94px)">What are these?</h2>'
  '<div style="display:flex;justify-content:center;margin-top:1vmin">' + _staff() + '</div>'
  '<div class=sub style="margin-top:2vmin">Extra points if you can sing them.</div>'
  '<aside class=notes>One click shows the names. From <code>quizzes.md</code>. Shape notes: <i>The Southern Harmony</i> (1847), &ldquo;the me is a diamond, faw is triangle, sol is round, and law is square.&rdquo; Four shapes, so people who could not read music could sight-read four parts; on this staff they sit on F, G, A, B. Our gospel songbooks used seven shapes (do, re, mi&hellip;); same idea. Drawn for this deck (Micah, 2026-12-20: &ldquo;a simpler picture of these shapes on a staff&rdquo;); the Southern Harmony page is set aside in the source. Hold the answer: the singing schools taught everyone to sing their part.</aside></section>')

_N = []
def N(*xs): _N.extend(xs)
_SOCQ = LIST('Two issues &middot; 1', 'The missionary societies', [
    'How do we keep ' + G('our freedom?'), 'How do we keep clear of ' + G('the influence of money?')],
  'Two clicks. Micah (2026-12-20): &ldquo;The issue of mission societies. How to maintain freedom? How to avoid the influence of money?&rdquo; Freedom: a society over the churches, with a vote bought by payment (Lipscomb: &ldquo;a moneyed membership&rdquo;). Money: Combs, the society&rsquo;s own president, &ldquo;Dollar marks.&rdquo; And yet: missions to Jamaica and India, the women&rsquo;s board.',
  size='clamp(36px,7.4vmin,96px)', gap='3vmin').replace('class=litany style="text-align:left;', 'class=litany style="text-align:center;', 1)
_INSQ = LIST('Two issues &middot; 2', 'Instrumental music', [
    'How do we keep from ' + G('replacing the people?'), 'How do we keep from ' + G('offending the conscience?')],
  'Two clicks. Micah (2026-12-20): &ldquo;The issue of instrumental music. How to avoid replacing the people? How to avoid offending the conscience?&rdquo; Replacing the people: the organ, then the choir, then the people listening (the Reformation&rsquo;s old fear, Luther, Chapter 3b). The conscience: Ferguson, those opposed &ldquo;could not participate.&rdquo;',
  size='clamp(36px,7.4vmin,96px)', gap='3vmin').replace('class=litany style="text-align:left;', 'class=litany style="text-align:center;', 1)

# Micah, 2026-12-20: "after 1890, stop the timeline, go to the next slide with the lipscomb quote. After that, Then bring back in the timeline
# to that point, with bullets building to 1906." Two slides from _SPLIT: TL1 builds 1849-1890; TL2 shows those and builds 1892-1906.
_TLORIG = P('1849 The American Christian Missionary Society')
_TLNOTE = re.search(r'<aside class=notes>(.*?)</aside>', _TLORIG, re.S).group(1)
def _tl(rows, built, note):
    return ('<section class="slide"><div class=eyebrow>How one movement became three churches</div>'
            '<div class=litany style="text-align:left;gap:1vmin;max-width:94vw">'
            + ''.join('<div class="no%s" style="font-size:clamp(22px,5vmin,64px);line-height:1.2;padding-left:3em;text-indent:-3em"><span style="color:var(--gold);display:inline-block;width:3em;text-indent:0">%s</span>%s</div>'
                      % (' frag' if k >= built else '', y, t) for k, (y, t) in enumerate(rows))
            + '</div><aside class=notes>' + note + '</aside></section>')
_cut = next(k for k, (y, t) in enumerate(_SPLIT) if y == '1890') + 1
TL1 = _tl(_SPLIT[:_cut], 0, 'Part 1 of the timeline: %d clicks, to 1890. Then Lipscomb on Sand Creek, then the timeline resumes. ' % _cut + _TLNOTE)
TL2 = _tl(_SPLIT, _cut, 'Part 2: the timeline again, 1849&ndash;1890 already shown; %d clicks, 1892 to 1906. (Full notes on part 1.)' % (len(_SPLIT) - _cut))
def _socpic(x):   # Micah, 2026-12-20: "the quote from Cassius, pair it with a photo / same for Combs if we can find one"
    if 'moneyed membership' in x: return SIDE(x, LIPSCOMB_IMG)
    if 'bad for my people' in x: return SIDE(x, 'cassius-portrait.jpg')
    if 'Dollar marks' in x: return SIDE(x, 'combs-1909-centennial-report.jpg')
    return x

def _split2():
    F1 = 'font-family="IM Fell English SC,IM Fell English,Georgia,serif"'; F2 = 'font-family="IM Fell English,Georgia,serif"'; F3 = 'font-family="Spectral,Georgia,serif" font-style="italic"'
    g = '#c89b3c'; ink = '#ede4d3'; dim = '#8e8272'
    t = lambda x, y, s, size, fill, fam, extra='text-anchor="middle"': '<text x="%d" y="%d" %s font-size="%d" fill="%s" %s>%s</text>' % (x, y, fam, size, fill, extra, s)
    out = [t(500, 60, 'The Stone&#8211;Campbell Movement', 40, g, F2),
           '<path d="M500,78 L500,110 M500,110 C500,140 220,140 200,175 M500,110 C500,140 640,140 660,175" fill="none" stroke="%s" stroke-width="2.5"/>' % g,
           t(330, 130, '1906', 22, dim, F1),
           t(200, 210, 'Churches of Christ', 36, g, F2), t(200, 240, 'a cappella, no societies', 18, dim, F3),
           t(660, 210, 'Christian Churches / Disciples', 34, ink, F2), t(660, 240, 'instruments, societies; still one body', 18, dim, F3),
           '<path d="M660,258 L660,300 M660,300 C660,335 520,335 500,375 M660,300 C660,335 800,335 820,375" fill="none" stroke="%s" stroke-width="2.5" stroke-dasharray="6 6"/>' % g,
           t(648, 292, '1920s &#8594; 1968&#8211;71', 20, dim, F1, 'text-anchor="end"'),
           t(500, 410, 'Christian Churches /', 28, ink, F2), t(500, 442, 'Churches of Christ', 28, ink, F2), t(500, 472, 'independent congregations', 18, dim, F3),
           t(820, 410, 'Christian Church', 28, ink, F2), t(820, 442, '(Disciples of Christ)', 28, ink, F2), t(820, 472, 'restructured, 1968', 18, dim, F3)]
    return ('<svg viewBox="0 0 1000 500" style="width:min(94vw,150vh);height:auto;display:block;margin:0 auto" role="img" '
            'aria-label="The Stone-Campbell Movement divides in 1906 into Churches of Christ and the Christian Churches/Disciples, which divide again from the 1920s to 1968-71">' + ''.join(out) + '</svg>')
SPLIT2 = ('<section class="slide"><div class=eyebrow>Then the second split</div>' + _split2() +
  '<aside class=notes>Micah (2026-12-20): &ldquo;we need a slide depicting the later Disciples / independent Christian Churches split.&rdquo; The dashed line is the slow second divorce: the 1920s fights over open membership (receiving the unimmersed) in the China mission, biblical criticism and the new United Christian Missionary Society (1919&ndash;20, which absorbed the women&rsquo;s board); the North American Christian Convention, the conservatives&rsquo; own meeting (Indianapolis, 1927); the Disciples&rsquo; Restructure (Kansas City, vote Sept. 28, 1968; the new church constituted Oct. 1), when 2,113 of 8,047 congregations gave notice they would not take part (<i>Christianity Today</i>, Oct. 25, 1968) and in the end over 3,000 withdrew; and 1971, when the <i>Yearbook of American and Canadian Churches</i> listed the Christian Churches/Churches of Christ separately. The Disciples restructured to be one church among the churches; the independents saw a denomination over the congregations. (Research: database, <i>The Division of 1906</i>, &ldquo;Second Split and Reconciliation&rdquo; and &ldquo;What Each Side Was Thinking.&rdquo;)</aside></section>')
LIPSCOMB_IMG = 'lipscomb-portrait.jpg'   # Micah, 2026-12-20: "give me Lipscomb photo with his quotes too"
def LIP(x): return SIDE(x, LIPSCOMB_IMG)
DLINFO = INFO(LIPSCOMB_IMG, '1831&ndash;1917 &middot; Tennessee', 'David Lipscomb', [
    'Edited the ' + G('<i>Gospel Advocate</i>') + ', Nashville, for forty-six years',
    'After the Civil War: ' + G('Christians should not go to war') + ' or take part in government',
    'Opposed the missionary society and, by 1878, ' + G('the organ')
    , 'Founded the ' + G('Nashville Bible School') + ' (1891), today Lipscomb University',
  ], 'Micah (2026-12-20): &ldquo;give me a slide with just David Lipscomb and a few details about him.&rdquo; Born Franklin County, Tennessee, 1831, to parents who had left the Baptists for Campbell&rsquo;s reform; the family freed its slaves and moved to Illinois in 1834. Studied under Tolbert Fanning at Franklin College (graduated 1849). After the war he and Fanning reissued the <i>Gospel Advocate</i> (1866); he published and edited it for 46 years. The war made him a near-pacifist &ldquo;two kingdoms&rdquo; Christian: the kingdom of God against the kingdoms of the world (<i>Civil Government</i>, 1889). Through the <i>Advocate</i> he organized relief for the destitute postwar South; in the 1873 cholera he wrote that anyone, &ldquo;white or black,&rdquo; who died of neglect was &ldquo;a reproach to the professors of the Christian religion in the vicinity of Nashville&rdquo; (<i>GA</i>, June 26, 1873, p. 619). Held that Christianity does not allow the racial division of the church (&ldquo;Race Prejudice,&rdquo; 1878). Firmly a cappella by 1878; the Nashville Bible School with James A. Harding, 1891. More than anyone he defined the southern Churches of Christ; in 1907 he answered the census director&rsquo;s question about them. Died 1917. Sources: Encyclopedia, &ldquo;Lipscomb, David&rdquo; (Foster); database <i>02 Figures/David Lipscomb</i>. Picture: the class site&rsquo;s portrait (small original, enlarged).', img_style='height:70vh;max-width:34vw')
BOTHQ = ('<section class="slide room"><div class=eyebrow>Our class questions</div>''<div class=litany style="gap:5vmin;margin-top:3vmin">''<div class=no style="font-size:clamp(46px,10vmin,128px);line-height:1.1">What&rsquo;s <span style="color:var(--gold)">beautiful</span> here?</div>''<div class=no style="font-size:clamp(46px,10vmin,128px);line-height:1.1">What&rsquo;s worth <span style="color:var(--gold)">carrying forward?</span></div>''</div><aside class=notes>Micah (2026-12-20): &ldquo;put both of our class questions, large, on one slide.&rdquo; The two questions asked at the end of every chapter, now for the whole semester. Then each in turn: the room first, then my answer.</aside></section>')
NEW = [
  # Opening: Glover, the beginning and the end
  MARK('sec-open', P('The Story, Promise, and Future')), P('One priesthood, one church'),   # Micah, 2026-12-20: "move 5 after 1"
  QUIZ.replace('data-a=sec-quiz ', '', 1),   # the shape-note quiz back on the spine, before Glover (Micah, 2026-12-20: "put back in the shape notes slide")
  P('Victor Glover, from the moon.'), P('This class began at Cane Ridge'), P('on the space station.'),
  BOTHQ.replace('<aside class=notes>', '<aside class=notes>A copy, before Open Questions (Micah, 2026-12-20: &ldquo;put a copy of the class questions before Open Questions&rdquo;): name the two questions we will come back to at the end. ', 1),   # the quiz is a side path now (Micah, 2026-12-20: "put the quiz on a side path, before Open Questions put a copy there as well")
  # Micah, 2026-12-20: "I think we tackle the women and divorce question first, then do the story ofs and defining the CoC. So we end on that as what I would carry forward."
  P('The threads we left hanging'),
  # Open questions: women
  MARK('sec-women', P('What about women?')), P('all exhorted with great effect'), P('Of this sort was Phebe'),
  P('When each church first ordained a woman'), P('A Methodist preacher'), CRANK, HOLMAN, HOLQ2,   # HOLQ1 (the singing injunction) dropped, Micah, 2026-12-20: "drop 15"
  HOLPENT, P('The women organize'), P('as quiet as the rising sun'), CARD('What happened?', 'Micah (2026-12-20): &ldquo;before 20, put a slide &lsquo;What happened?&rsquo;&rdquo; Pause on the question; the answer is the next slide.', 'Women'), P('We lost it in the divorce.'), TREE,
  # Open questions: our divorce
  P('How did one movement become three churches?'), DLINFO, TL1,   # DLINFO: Micah, 2026-12-20, "after 22"
   LIP(SANDCREEK), TL2, LIP(P('I do not know a more fearful sin')), LIP(P('If there is a real division')),   # SPLIT2 moved after the instrument (Micah, 2026-12-20)
  CARD('Two issues that went<br>' + G('to the heart of our movement.'), 'Micah (2026-12-20). The missionary societies, and instrumental music. Both are about the priesthood of the people: who governs, and who sings.', 'Our divorce'),
  MARK('sec-soc', _SOCQ)] + [_socpic(x) for x in _SOC if x is not CWBM and not any(k in x for k in ('I was president of a missionary society', 'Campbell, its president', 'but it was bad for my people'))] + [   # McGarvey set aside (Micah, 2026-12-20: "drop 33"); Campbell as president, the CWBM and Cassius dropped (Micah, 2026-12-20)
  MARK('sec-instr', _INSQ)] + _INSTR + [
  P('We divided over the one thing everyone does together'),
  SPLIT2,   # Micah, 2026-12-20: "Move the second split slide after 41, and hang the side path off of that"
  # The story of singing, as I would have told it
  MARK('sec-singing', SECT('', 'The Story of Singing', 'As I would have told it', 'Micah (2026-12-18, 2026-12-20): the story of singing, as I would have told it.')),
  P('toward democratizing the means of worship'), P('Bibles in every language:'), P('insisting, to a fault'), P('Worship is not something we watch'),
  # The shape of all the stories
  MARK('sec-shape2', SECT('', 'The Shape of All the Stories', 'As I would have told it', 'Micah (2026-12-18, 2026-12-20).')),
  P('have always been hard to live out'), P('Reformers in every era'), P('Our movement carried them forward'), BOTHQ.replace('<aside class=notes>', '<aside class=notes>A copy (Micah, 2026-12-20: &ldquo;put another What is beautiful here what do we carry forward&rdquo;). ', 1), FOUR.replace('<aside class=notes>', '<aside class=notes>A copy, the summary before the four ways (Micah, 2026-12-20: &ldquo;before 48, put a copy of the four ways summary slide&rdquo;). ', 1),   # the 'We are catholic' copy dropped (Micah, 2026-12-20: "drop 47-50")

  # Unpacking it: catholic; open to the whole Body; open to all that is truly rational; embodied in our practices
  # Our class questions (Micah, 2026-12-20: "I think this take on the story is what I find beautiful here. The four ways of unity, the
  # emphasis on priesthood, and the embodying God's future are my answer to what we can carry forward.") Each question to the room, then his answer.
  # What's beautiful here? My answer: this take on the story
  # dropped (Micah, 2026-12-20: "drop 47-50, turn 51-52 into a side path"): the questions card, both questions, "What's beautiful here?"; ADMIRE and ADMIRED are the side path 'What I admire'
  # What's worth carrying forward? My answer: the four ways of unity, the priesthood, embodying God's future
  # 62-65 (the carry-forward question, openness, Remain open) are a side path off the slide above (Micah, 2026-12-20: "62-65 make a side path")
  # 1. the four ways of unity
  # Micah, 2026-12-20: "drop 61, 63, 65, 67, 68, 75, 76, 79, 81, 82" (set aside in _SETASIDE); "swap 70 71"
  MARK('sec-carry', WAY1), P('It is the image of Christ the Christian looks for'),
  WAY2, P('The Reformation: every believer a priest.'),
  WAY3, CONF3,   # WAY3B merged into WAY3 (Micah, 2026-12-20)
  WAY4, FOUR, P('Our practices •'),   # FOUR moved here, just before 'What is the Church of Christ?' (Micah, 2026-12-20)
    # Our practices after way 4: Micah, 2026-12-20, "move 73 after 67"; Every Lord's day (LIMA4) and Who wrote this? dropped ("drop 57-58")
  # Micah, 2026-12-20: "make 63-66 into a side path, drop 59-62": the priesthood slides set aside; "We kept it" and the future are the side path 'We kept it' off 'Who wrote this?'
  # What is the Church of Christ? (moved to the end, before the closing url: Micah, 2026-12-20, "48-53 move to the end of the slide deck")
  P('The thesis What is the Church of Christ?'), P('That the Church of Christ upon earth is essentially'), P('Irenaeus Gregory of Nyssa'), CARD('What is<br>' + G('<i>our</i> Church of Christ?'), 'Micah (2026-12-20): a title slide like &ldquo;What is the Church of Christ?&rdquo; Pause; then the answer.', 'The thesis', ';font-size:clamp(64px,15vmin,190px);line-height:1.05'), P('What is our Church of Christ? An embodiment of the deepest values'), P('every voice raised in song'),   # Micah, 2026-12-20: "then 64 goes after 55"
  BOTHQ.replace('<aside class=notes>', '<aside class=notes>A copy, at the end (Micah, 2026-12-20). ', 1),
  # close
  MARK('sec-close', P('stone-campbell'))]
_BLACK = [i for i, x in enumerate(_POOL) if not _plain(x).strip()]
assert len(_BLACK) == 1; _used.add(_BLACK[0]); NEW.append(_POOL[_BLACK[0]])
# side paths of what no longer sits on the spine
def G_(*texts): return [P(t) for t in texts]
_FIRST = G_('Part I A Unity Movement', 'We started out as a unity movement.', 'Unity is defined by what you are willing', '1804: they gave up their own body',
            'What we would not sacrifice •', 'We would not sacrifice: conscience', 'The people ordained their own minister.', 'So this became our defining character.',
            'And what is our Church of Christ?', 'The thesis An embodiment of the deepest values')
_BURL = G_('Burlington, Kentucky, 1819', 'as they sung these with their sweet', 'The next day a friend warned him', 'His daughter Jane had taught', 'Aimed at her own people')
_TOWARD = G_('Toward each other again.', 'Pittsburgh, October 17, 1909.', 'I felt that the communion and Forbes Field', 'Division in the body of Christ is sin',
             'The affirmation they signed', 'Their affirmation of faith came from the 1968', 'Abilene, October 4, 2009')
_CLOSE = G_("Today's ideas")
# What went wrong, with its two Chapter 11 paths folded in where they hung
_sp = {lab: sl for lab, ch, aft, sl in SIDEPATHS}
_WRONG = G_('What went wrong?', 'Candidates •', 'The motto turned around') + _sp['Garrison, 1891'] + G_('The rulebook "makes the Bible', 'premature fossilization.') + _sp['The reform continues'] + G_('Make anything else a term of communion')
SIDEPATHS[:] = [x for x in SIDEPATHS if x[0] not in ('Garrison, 1891', 'The reform continues')]
# set aside: section titles of the old order and the old quiz picture
_SETASIDE = G_('Who wrote this?',  # Micah, 2026-12-20: "drop 57-58"
                'Our defining character •', 'The table Anyone may be invited', 'Scripture The Bible: common ground', 'Empowered to serve at the table',  # Micah, 2026-12-20: "drop 59-62"
                "What's beautiful here?",  # Micah, 2026-12-20: "drop 47-50"
                'Unity is recognizing that priesthood', 'Where we narrowed it', 'None of this was ours alone', 'One of the two great Reformers', 'It is catholic.',
                'Every believer a priest.', 'whoever comes out of the water of baptism', 'Being a royal priesthood', 'so soon as they have believingly been immersed', 'No one sings for you.',  # Micah, 2026-12-20: "drop 61, 63, 65, 67, 68, 75, 76, 79, 81, 82"
                'One movement for unity, three churches.',  # Micah, 2026-12-20: "Drop 29 three churches"
                'open to all that is truly rational.', 'This creed system has been the fruitful source',  # Micah, 2026-12-20: "drop 67 68"
                '1849 The American Christian Missionary Society',  # replaced by TL1/TL2 (2026-12-20)
                'voiced, not yet extended',  # Micah, 2026-12-20: "Drop slide 11"
                'But mostly, the priesthood of all believers.', 'Extra points if you can sing this.', 'A second way in', 'Part II Priesthood Our defining character', 'Part III Unity With the whole church')
_KEPT = G_('The distinction of clergy and laity', 'And hast made us unto our God kings and priests', 'practiced today as a microcosm.', 'creation is renewed')   # Micah, 2026-12-20: "make 63-66 into a side path"
_CARRY = [P("What's worth carrying forward?").replace('<aside class=notes>', '<aside class=notes>Ask the room first; then my answer (Micah, 2026-12-20): the four ways of unity, the emphasis on priesthood, and embodying God&rsquo;s future. ', 1),
          P('And: openness to all that is truly rational.'), P('An openness to the future, to discovery, to science.'), P('Remain open. Study for yourself.')]
_missing = [(i, _plain(x)[:80]) for i, x in enumerate(_POOL) if i not in _used]
assert not _missing, 'consolidate: slides not placed: %r' % _missing
# hang-points that moved (Micah's new spine)
_REHANG = {'Two ways not to become a sect': 'The Reformation: every believer a priest.', 'Creeds as tests': 'Our movement carried them forward',
           'Who may ordain?': 'Our practices •',
           # their slides were dropped (2026-12-20); each path moves to the spine slide before
           'Your questions': 'The Church of Christ is everyone who has faith in Christ.', 'Wright on unity': 'The Reformation: every believer a priest.',
           'Campbell on unity': 'The Reformation: every believer a priest.', 'Kings and priests, 1830': 'Our practices •',
           'Who may serve?': 'Our practices •', 'The church as a microcosm': 'Our practices •', 'Practicing the future today': 'Our practices •'}
SIDEPATHS[:] = [(lab, ch, _REHANG.get(lab, aft), sl) for lab, ch, aft, sl in SIDEPATHS]
S[:] = NEW   # the lead-in side path 'Who may have the Word?' dropped (Micah, 2026-12-20: "drop the side path off of 5"); its slides stay in _LEADIN
# 'The first way in' dropped (Micah, 2026-12-20: "drop 'the first way in', i think it's redundant now"); its slides stay set aside in _FIRST
OWN('Burlington, 1819', 'B', 'Who is a Christian?', _BURL)
SIDEPATHS.insert(0, SIDEPATHS.pop())   # first off its slide, ahead of Lunenburg (so the map hangs it from the spine)
# 'What went wrong?' dropped (Micah, 2026-12-20: "Drop 29 what went wrong"); its slides stay set aside in _WRONG
OWN('Toward each other again', 'T', 'Then the second split', _TOWARD)
OWN('What I admire', 'A', 'Our movement carried them forward', [ADMIRE, ADMIRED])   # Micah, 2026-12-20: "turn 51-52 into a side path"
SIDEPATHS.insert(0, SIDEPATHS.pop())
OWN('Openness', 'O', 'Our movement carried them forward', _CARRY)   # Micah, 2026-12-20: "62-65 make a side path"
SIDEPATHS.insert(0, SIDEPATHS.pop())   # first off its slide, ahead of Creeds as tests and Deism
SIDEPATHS.insert(0, SIDEPATHS.pop(next(k for k, x in enumerate(SIDEPATHS) if x[0] == 'What I admire')))   # What I admire first, then Openness
OWN('We kept it', 'K', 'Our practices •', _KEPT)
SIDEPATHS.insert(0, SIDEPATHS.pop())   # first off its slide
OWN('To close', 'C', 'every voice raised in song', _CLOSE)   # off the last thesis slide (Micah, 2026-12-20: "yes")

# insert each path after its Chapter 12 slide, after any paths already hanging there
_side = [False] * len(S)
for _label, _ch, _after, _sl in SIDEPATHS:
    _hits = [i for i, x in enumerate(S) if (_after in x or _after in _plain(x)) and not _side[i]]
    assert _hits, 'side path %r: hang-point not found: %r' % (_label, _after)
    _k = _hits[0]
    while _k + 1 < len(S) and _side[_k + 1]:
        _k += 1
    S[_k + 1:_k + 1] = _sl
    _side[_k + 1:_k + 1] = [True] * len(_sl)
