# -*- coding: utf-8 -*-
# Chapter 12: The People's Song (planned for Sunday, December 20, 2026; probably the last session; we end by singing).
# Micah's frame (2026-12-07): three big moves of democratization, the Scriptures, the liturgy (the Book of Common Prayer)
# and singing; "locating singing within this story makes it communicate the whole Wild Democracy thesis." We are the tail
# end of that story, and in singing perhaps its keepers. Earlier frame (2026-12-02): Christians have always fought over
# singing, always over whose voice; instruments came late. The first draft is kept in slides_draft1.py.
# Outline: research/week12-outline-three-democratizations.md. Research: stone-campbell-database,
# 10 Research Projects/The Whole Church Sings/ (08-13).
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

# ---------- OPENING ----------
A(w3b.S[0])   # the class title

def _quiz_img():
    for n in ('shape-notes-rudiments.jpg', 'shape-notes.jpg'):
        if have(n):
            return '<img src="%s" alt="" style="max-height:60vh;max-width:84vw;object-fit:contain;border:1px solid rgba(201,162,74,.55);filter:sepia(.15)">' % w9.b64(n)
    return ''
A('<section class="slide"><div class=eyebrow>Quiz</div>'
  '<h2 style="max-width:none;font-size:clamp(40px,7.4vmin,94px)">What are these?</h2>'
  '<div style="display:flex;justify-content:center;margin-top:2vmin">' + _quiz_img() + '</div>'
  '<div class=sub style="margin-top:2vmin">Extra points if you can sing this.</div>'
  '<aside class=notes>From <code>quizzes.md</code>. Shape notes: the rudiments page of <i>The Southern Harmony</i> (1847): &ldquo;the me is a diamond, faw is triangle, sol is round, and law is square.&rdquo; Four shapes, so people who could not read music could sight-read four parts. Our churches&rsquo; gospel songbooks used seven shapes (do, re, mi&hellip;); same idea. Let the room sing it. We come back to it near the end.</aside></section>')

A(CARD('Last week:<br>' + G('&ldquo;Our God, He Is Alive&rdquo;'),
  'Recap of Chapter 11, Restoration and Science (December 13). Revise after it is taught. 728b, A. W. Dicus (1966): quote only the title line (copyright). This morning: the singing itself.', 'Recap'))

A('<section class="slide"><div class=eyebrow>Our Wild Democracy &middot; Chapter 12</div>'
  '<h1>The People&rsquo;s Song</h1><div class=table-line></div>'
  '<div class=sub>The Book, the Prayer, the Song</div>'
  '<aside class=notes>Chapter 12, probably our last session; we end by singing. The thesis of the whole class in one story: over five centuries the Reformation handed ordinary Christians three things, the Book, the Prayer and the Song. Our movement is the tail end of that story; in singing, perhaps its keeper. Research: database <i>The Whole Church Sings</i>, notes 08&ndash;13.</aside></section>')

# Cold open: London, 1560 (setup; paid off in Part III and at the close)
A(BG(ST('London, 1560.<br>' + G('A crowd gathers at Paul&rsquo;s Cross.'),
  'Paul&rsquo;s Cross: the open-air pulpit in the churchyard of old St Paul&rsquo;s, London&rsquo;s great public meeting place. Elizabeth has been queen for a year. Bishop John Jewel writes to his friend Peter Martyr in Zurich about something new. Picture: a woodcut of a sermon at Paul&rsquo;s Cross, from Offor&rsquo;s 1836 edition of Tyndale&rsquo;s New Testament (it seems to follow Gipkyn&rsquo;s painting of 1616).', 'Cold open'), 'pauls-cross-woodcut-1836.jpg', .3))
A(QK('&ldquo;You may now sometimes see at Paul&rsquo;s cross, after the service, ' + GOLDQ('six thousand persons, old and young, of both sexes, all singing together') + ' and praising God.&rdquo;',
     'Bishop John Jewel to Peter Martyr, March 5, 1560 &middot; <i>Zurich Letters</i> (Parker Society), p. 71', 'Six thousand', 'jew',
     'It began &ldquo;in only one little church in London,&rdquo; and spread: &ldquo;immediately not only the churches in the neighbourhood, but even the towns far distant, began to vie with each other in the same practice.&rdquo; What did they sing? Metrical psalms, in English, to tunes anyone could learn. Hold this picture; we come back to it.'))
A(QK('&ldquo;This sadly annoys the mass-priests, and the devil. For they perceive&hellip; that their kingdom is weakened and shaken ' + GOLDQ('at almost every note.') + '&rdquo;',
     'Jewel to Peter Martyr, 1560 &middot; <i>Zurich Letters</i>, p. 71', 'Why it mattered', 'jew',
     'Omitted: &ldquo;that by these means the sacred discourses sink more deeply into the minds of men, and&rdquo;. A crowd singing was a crowd that had taken something back. How did it come to this? Three gifts.'))
A(THREE(None, 'The map of the morning. Three gifts the Reformation handed to ordinary Christians, one after another: the Book (the Bible in the people&rsquo;s tongue), the Prayer (the service in the people&rsquo;s tongue), and the Song (the people&rsquo;s own voice). Three clicks? No: shown whole. Then one at a time.', 'Three gifts'))

# ---------- I. THE BOOK ----------
A(SECT('Part I', 'The Book', 'The Bible in the people&rsquo;s tongue', 'Short: two or three slides. Chapter 3 told it at length.'))
A(ST('For a thousand years the Bible in church was in Latin,<br>' + G('read by the priest.'),
  'Most people could not read; those who could, could not read Latin. In England, owning an unlicensed English Bible had been forbidden since 1409 (the Constitutions of Oxford).', 'Before'))
A(PERSON('tyndale-portrait.jpg', 'William Tyndale', 'Translator &middot; c. 1494&ndash;1536',
  'Translated the New Testament from Greek into English (1526), printed abroad and smuggled in; strangled and burned at Vilvoorde, 1536. Foxe&rsquo;s famous report, in indirect speech: Tyndale said he would cause &ldquo;a boy that driveth the plough&rdquo; to know more Scripture than a learned man. Those are Foxe&rsquo;s words, not Tyndale&rsquo;s.', eyebrow='The Book'))
A(SIDE(QK('&ldquo;impossible to establish the lay-people in any truth, except the scripture were plainly laid before their eyes in their ' + GOLDQ('mother-tongue') + '&rdquo;',
     'William Tyndale, prologue to the Five Books of Moses (1530)', 'Why he translated', 'tyn',
     'Just before: &ldquo;Which thing only moved me to translate the new Testament. Because I had perceived by experience, how that it was&hellip;&rdquo; Then: &ldquo;that they might see the process, order, and meaning of the text.&rdquo; Luther, 1521: &ldquo;that this book alone might be on the tongues and in the hands, the eyes, the ears, and the hearts of all men.&rdquo;'), 'tyndale-portrait.jpg'))
A(BG(QK('&ldquo;one book of the whole Bible of the largest volume, in English, and the same set up in some convenient place within the said church&hellip; whereas your parishioners may most commodiously resort to the same, and read it&rdquo;',
     'Royal Injunctions of Henry VIII, 1538 &middot; Gee and Hardy, <i>Documents Illustrative of English Church History</i>, pp. 275&ndash;276', '1538: in every church', 'inj',
     'Omitted: &ldquo;that you have cure of,&rdquo;. Twelve years after Tyndale&rsquo;s smuggled Testament, the king ordered an English Bible chained in every parish church. The Great Bible (1539) was printed for it; its title page shows the king handing the Word down and the people crying &ldquo;Vivat Rex.&rdquo; Crowds gathered to hear it read aloud. Our movement&rsquo;s version: Thomas Campbell, every Christian reading for himself (Chapter 3).'), 'great-bible-1539-title.jpg', .25))

# ---------- II. THE PRAYER ----------
A(THREE(1, 'Second gift: the prayer. The Bible came first in England (1538); the whole service in English came eleven years later.', 'Three gifts'))
A(SECT('Part II', 'The Prayer', 'The service in the people&rsquo;s tongue', 'Short. The Book of Common Prayer, 1549.'))
A(BG(QK('&ldquo;the service in this Churche of England (these many yeares) hath been read in Latin to the people, ' + GOLDQ('whiche they understoode not;') + ' so that they have heard with theyr eares onely&rdquo;',
     '<i>The Book of Common Prayer</i> (1549), The Preface', 'Common prayer', 'bcp',
     'Next: &ldquo;and their hartes, spirite, and minde, have not been edified thereby.&rdquo; Thomas Cranmer&rsquo;s preface. The first time the whole service was in English (the Litany came in 1544, the Communion order in 1548). It assumes the Bible is already there: the curates need &ldquo;none other bookes for their publique service, but this boke and the Bible.&rdquo; The Prayer Book did come before the Bibles people owned at home (Geneva 1560, King James 1611). Article XXIV (1571): no service &ldquo;in a tongue not vnderstanded of the people.&rdquo;'), 'bcp-1549-title.jpg', .25))
A(QK('&ldquo;Denn wir deudschen sind eyn wild / rho tobend volck&rdquo; &middot; ' + GOLDQ('&ldquo;For we Germans are a wild, rough, raging people.&rdquo;'),
     'Martin Luther, preface to the <i>Deutsche Messe</i> (1526)' + OURS, 'Side path &middot; a wild people', 'none',
     'Luther explaining why he kept some Latin and moved carefully. A nod to the class title. German checked by eye against Lietzmann&rsquo;s edition (1929), the saved text in the database (note 13); &ldquo;volck&rdquo; as printed.'))
A(ST('We went further:<br>' + G('no prayer book at all.'),
  'Our movement took the second gift past where the Reformers left it: no printed liturgy, any brother may pray, any may serve the table (Brush Run, Chapter 6), the congregation chooses its own elders. Common prayer became the prayer of the commons.', 'Our movement'))

# ---------- III. THE SONG ----------
A(THREE(2, 'Third gift, and this morning&rsquo;s story: the song. It took the longest, and it was fought over the hardest.', 'Three gifts'))
A(SECT('Part III', 'The Song', 'The people&rsquo;s own voice', 'The heart of the morning. The Reformation gives the people the psalm; the evangelicals give them the hymn.'))
A(ST('For centuries the singing belonged<br>' + G('to the clergy and the choir.'),
  'The people watched and listened. (Council of Laodicea, c. 363, Canon 15: &ldquo;No others shall sing in the Church, save only the canonical singers&rdquo;; probably about who leads. By the Middle Ages the people&rsquo;s part at Mass was to watch the elevation.) Luther, 1523, wanting German songs for the people at the Gradual, the Sanctus and the Agnus Dei: &ldquo;For who doubts that these were once the voices of the whole people, which now the choir alone sings, or answers to the bishop&rsquo;s blessing?&rdquo; (our translation; Latin: &ldquo;Quis enim dubitat, eas olim fuisse voces totius populi, quae nunc solus Chorus cantat vel respondet Episcopo benedicenti?&rdquo;, <i>Formula Missae</i>, WA 12, p. 218). Not a decree: a slow drift, as Latin went unheard and the chant grew elaborate; the people still sang vernacular songs (Leisen) outside the liturgy itself.', 'Before'))
A(QK('&ldquo;compose for the common people German psalms, that is spiritual songs, so that the Word of God may remain ' + GOLDQ('among the people in the form of song also.') + '&rdquo;',
     'Martin Luther to Georg Spalatin, 1523 &middot; Smith and Jacobs, <i>Luther&rsquo;s Correspondence</i>, vol. 2 (1918)', 'Luther, 1523', 'luth',
     'The sentence begins: &ldquo;There is a plan afoot to follow the example of the prophets and the fathers of the early Church and&hellip;&rdquo; Then: &ldquo;We are seeking everywhere for poets.&rdquo; The first Lutheran hymnals came out the next year, 1524, two years before his German Mass.'))
A(ST('Magdeburg, May 1524.<br>' + G('A beggar sells Luther&rsquo;s songs in the market, and sings them.'),
  'Sebastian Langhans, the archbishop&rsquo;s own judicial officer in Magdeburg, wrote it down (his chronicle survives in a copy of 1601). The beggar &ldquo;taught men and women, young women and journeymen too.&rdquo; Later tradition: he was an old cloth-maker, singing by the statue of Emperor Otto, and the songs were &ldquo;Aus tiefer Not&rdquo; (Psalm 130) and &ldquo;Es wolle Gott uns gn&auml;dig sein&rdquo; (Psalm 67).', 'Magdeburg'))
A(QK('&ldquo;six or eight hundred people came together in no time and brought the prisoner out by force&hellip; ' + GOLDQ('This was the first uprising.') + '&rdquo;',
     'Sebastian Langhans, <i>Historia</i> (1524&ndash;25) &middot; <i>Chroniken der deutschen St&auml;dte</i> 27, p. 143' + OURS, 'Jailed for singing', 'none',
     'The council had him arrested on May 6 and put in the cellar under the town hall. The German: &ldquo;kamen im nw uber sechß- oder acht hundert Menschen zusamen und brachten den gefangenen mit gewalt darauß&hellip; Dies war der erste Aufruhr.&rdquo; The popular version, where the crowd sings him free, is legend. Checked by eye against the page scan (database note 13).'))
A(QK('&ldquo;the German songs and psalms became so common that the common people afterwards sang them publicly ' + GOLDQ('every day in all the churches') + ' before the sermons began, and still sing them.&rdquo;',
     'Langhans, <i>Historia</i>, p. 143' + OURS, 'What followed', 'none',
     'German: &ldquo;das die deutschen Lieder und Psalmen so gemeine worden, daß die von gemeinem Volcke dieselbigen dornach teglich in allen Kirchen, ehe man die Predigten angefangen, offentlich gesungen und noch singet.&rdquo; In Langhans this comes before the arrest; here it is the payoff. The song spread from the market into the churches, by the people.'))
A(QK('&ldquo;quand nous les chantons, nous sommes certains que Dieu nous met en la bouche les parolles, ' + GOLDQ('comme si luy-mesmes chantoit en nous') + '&rdquo; &middot; &ldquo;as if he himself were singing in us&rdquo;',
     'John Calvin, preface to the Genevan Psalter (1543)' + OURS, 'Geneva', 'none',
     'Next: Chrysostom &ldquo;exhorts men and women and little children&rdquo; to sing them. In Geneva the prayers and the psalms came in one book (1542). In Paris, May 1558, people walking at the Pr&eacute;-aux-Clercs began singing psalms; &ldquo;five or six thousand&rdquo; gathered every evening until the king forbade it (<i>Histoire eccl&eacute;siastique</i>). Checked by eye against <i>Calvini Opera</i> (OCR damaged).'))
A(BG(ST('And in London, by 1560:<br>' + G('six thousand, all singing together.'),
  'Back to Paul&rsquo;s Cross. Three gifts in England in twenty-two years: the Bible in every church (1538), the service in English (1549), the people&rsquo;s psalm (1560).', 'Paul&rsquo;s Cross'), 'pauls-cross-woodcut-1836.jpg', .3))
A(QK('&ldquo;But for the present, where many in the Congregation cannot read, it is convenient that the Minister&hellip; doe read the Psalme, line by line, before the singing thereof.&rdquo;',
     'Westminster Assembly, <i>Directory for the Public Worship of God</i> (1645)', 'But slowly', 'wd',
     'Lining out. The people had the song, but a leader held the words. &ldquo;For the present&rdquo; lasted generations; in Boston in 1721 a minister &ldquo;twice in one Note paused to take Breath.&rdquo; And what they could sing was only David&rsquo;s psalms. Some Baptists sang nothing at all: side path, Keach.'))
A(SIDE(QK('&ldquo;for we are not Lords over one anothers Faith, but ' + GOLDQ('Helpers of each others Joy.') + '&rdquo;',
     KEACH + ', letter to his church, April 3, 1691', 'Side path &middot; whether to sing at all', 'keach',
     'Benjamin Keach&rsquo;s Baptist church in Southwark sang one hymn, after the Lord&rsquo;s Supper, through the years of persecution. In 1691 it voted to sing every Lord&rsquo;s Day, &ldquo;almost every ones Hand was up for it.&rdquo; Those who objected &ldquo;might freely go forth.&rdquo; Isaac Marlow: women may not sing, &ldquo;Singing is Teaching.&rdquo; Keach: &ldquo;No need; &rsquo;tis a Moral Duty&rdquo;; &ldquo;the whole Church is that spiritual Priesthood.&rdquo; The objectors founded Maze Pond, &ldquo;singing only excepted,&rdquo; silent until 1733.'), 'keach-portrait.jpg'))
A(PERSON('watts-portrait.jpg', 'Isaac Watts', 'Hymns and Spiritual Songs &middot; 1707',
  'The hymn as we know it begins here, barely three hundred years ago. Before Watts, English-speaking Protestants sang almost only metrical psalms. Louis Benson (1915): his &ldquo;undoubted leadership in the establishment and extension of hymn singing&rdquo;. &ldquo;When I Survey the Wondrous Cross,&rdquo; &ldquo;Joy to the World.&rdquo;', eyebrow='The hymn'))
A(SIDE(QK('&ldquo;that part of Worship which of all others is the nearest a-kin to Heaven: and &lsquo;tis pity that this of all others ' + GOLDQ('should be performed the worst upon Earth.') + '&rdquo;',
     'Isaac Watts, preface to <i>Hymns and Spiritual Songs</i> (1707)', 'Watts, 1707', 'w07',
     'Next: &ldquo;To see the dull Indifference, the negligent and the thoughtless Air that sits upon the Faces of a whole Assembly, while the Psalm is on their Lips&hellip;&rdquo; In 1719 he rewrote the psalms &ldquo;to teach my Author to speak like a Christian,&rdquo; so the people could sing of Christ by name. (In Kentucky in 1789 a Presbyterian minister barred &ldquo;all the admirers of Watts&rdquo; from the Lord&rsquo;s table.)'), 'watts-portrait.jpg'))
A(QK('&ldquo;Were not your women and children afraid?&rdquo; &middot; ' + GOLDQ('&ldquo;No; our women and children are not afraid to die.&rdquo;'),
     'John Wesley&rsquo;s <i>Journal</i>, January 25, 1736', 'Side path &middot; the singers in the storm', 'none',
     'On the ship to Georgia, a storm: &ldquo;the sea broke over, split the main-sail in pieces&hellip; The Germans calmly sung on&rdquo; (1740 edition). Wesley, an ordained priest, was afraid to die; the Moravian craftsmen, women and children sang. Two years later: &ldquo;I felt my heart strangely warmed.&rdquo; Checked against Curnock&rsquo;s edition and the 1740 <i>Extract</i> (database note 12, group B1).'))
A(BG(ST('Bristol, 1739.<br>' + G('The coal miners of Kingswood.'),
  'The pulpits of Bristol were closed to George Whitefield, so he preached in the open air to the colliers, people the churches had written off. He remembered &ldquo;the white gutters made by their tears, which plentifully fell down their black cheeks, as they came out of their coal pits&rdquo; (Gillies, <i>Memoirs of Whitefield</i>, 1772, p. 38).', 'Kingswood'), 'whitefield-field-preaching.jpg', .3))
A(QK('&ldquo;Suffice, that for the season past, Hell&rsquo;s horrid language fill&rsquo;d our tongues&hellip; And loudly sang the drunkard&rsquo;s songs. But, O the power of grace divine! ' + GOLDQ('In hymns we now our voices raise') + '&rdquo;',
     'Charles Wesley, &ldquo;Hymn for the Kingswood Colliers,&rdquo; <i>Hymns and Sacred Poems</i> (1740)', 'A hymn in their own voice', 'kw',
     'Stanzas 7&ndash;8; omitted: &ldquo;We all thy words behind us cast,&rdquo;. Written for them, in their &ldquo;we.&rdquo; The next lines: &ldquo;Loudly in strange hosannas join, And blasphemies are turn&rsquo;d to praise!&rdquo; It ends with the Doxology: &ldquo;Praise God, from whom all blessings flow.&rdquo; The next hymn in the book is &ldquo;To Be Sung while at Work.&rdquo;'))
A(PERSON('wesley-john-portrait.jpg', 'John Wesley', '&ldquo;Sing all&rdquo; &middot; 1761',
  'Wesley&rsquo;s Directions for Singing (1761), printed in Methodist hymn books: &ldquo;Sing All. See that you join with the congregation as frequently as you can.&rdquo; &ldquo;Sing lustily.&rdquo; His 1780 hymn book was for people too poor to buy many books: &ldquo;the greater part of the people being poor, are not able to purchase so many books&rdquo; (OCR; read the page).', eyebrow='The Methodists'))
A(SIDE(QK('&ldquo;So that this book is in effect ' + GOLDQ('a little body of experimental and practical divinity.') + '&rdquo;',
     'John Wesley, preface to <i>A Collection of Hymns for the Use of the People Called Methodists</i> (1780)', 'Theology, sung', 'wes',
     'The hymn book as the people&rsquo;s theology: what they believed, they learned by singing. &ldquo;Body,&rdquo; not &ldquo;book&rdquo; (an 1800 reprint misprints it). The Book, the Prayer and the Song meet in one volume.'), 'wesley-john-portrait.jpg'))

# ---------- IV. AMERICA ----------
A(SECT('Part IV', 'The People Take the Song', 'America, 1800&ndash;1900', 'The democratization of American Christianity: our own movement inside it.'))
A(BG(QK('&ldquo;as books were scarce, the few that were attainable were ' + GOLDQ('cut up, and the leaves distributed,') + ' so that all in turn might learn them by heart.&rdquo;',
     DAV + ', p. 141', 'Kentucky, 1800', 'davi',
     'The Great Revival in Kentucky, the world of Cane Ridge. Davidson: the Methodists &ldquo;succeeded in introducing their own stirring hymns, familiarly, though incorrectly, entitled &lsquo;Wesley&rsquo;s Hymns&rsquo;.&rdquo; The English hymn revolution arrives in Kentucky, torn into leaves so everyone could have a page. Stone at Cane Ridge: &ldquo;We all engaged in singing the same songs of praise.&rdquo;'), 'camp-meeting.jpg', .25))
A(QK('&ldquo;Popular gospel music became a pervasive reality in Jacksonian culture because ' + GOLDQ('people wrested singing from churchly control.') + '&rdquo;',
     'Nathan O. Hatch, <i>The Democratization of American Christianity</i> (1989), p. 152', 'A historian&rsquo;s word for it', 'hatch',
     'Hatch, Yale historian, on the early republic&rsquo;s popular movements: Methodists, Baptists, Black churches, and Stone&rsquo;s and Campbell&rsquo;s Christians and Disciples. Also: &ldquo;Never has the Christian church been blessed with such a furious and creative outpouring of vernacular song.&rdquo; (p. 152; the second line p. 159. Pages from the running heads beside archive.org search snippets: read the printed book before class.) Hatch p. 68: people &ldquo;awoke one morning to find it self-evident that the priesthood of all believers meant just that&mdash;religion of, by, and for the people.&rdquo; The Stone-Campbell <i>Encyclopedia</i> thinks his populist portrait &ldquo;clearly overdrawn.&rdquo; Our wild democracy is very nearly his thesis.'))
A(ST('Austintown, Ohio, 1828.<br>' + G('A new church is formed on the green.'),
  'Walter Scott&rsquo;s preaching on the Western Reserve (Chapter 10). Hayden, who was there: &ldquo;After a discourse in the house, we were called out upon the green in front of it.&rdquo;', 'Our people'))
A(QK('&ldquo;each member, with his right hand clasping the left of the one next him, so stood, that he could ' + GOLDQ('see all the rest') + '&rdquo;',
     HAY + ', p. 132', 'A ring of 110', 'hay',
     '&ldquo;Here all the disciples, one hundred and ten in number, were disposed in a large circle.&rdquo; Then the hymn &ldquo;Lo! he comes, with clouds descending&rdquo; (a Methodist hymn, Cennick and Charles Wesley), &ldquo;led by Hayden and Henry, was sung with raptures of joy. So began the church of Austintown.&rdquo; OCR: &ldquo;airthe.&rdquo;', size='clamp(40px,8.4vmin,108px)', width='26ch'))
A(SIDE(QK('&ldquo;For my part, I vote that every Christian man, woman, and child&mdash;every professor that has one note of praise in his heart, one chord of music in his soul, should ' + GOLDQ('open his mouth') + ' and make a joyful noise unto the Rock of our Salvation.&rdquo;',
     'Alexander Campbell, &ldquo;Christian Psalmody&mdash;No. III,&rdquo; <i>Millennial Harbinger</i> (1844), p. 289', 'Who shall sing?', 'mh44',
     'Before: &ldquo;Even the question &lsquo;Who shall sing?&rsquo; is not yet decided by myriads.&rdquo; After: &ldquo;sooner than I acquire the habit of singing dumb while my brethren are in full chorus.&rdquo;'), 'acold-engraving-oval.jpg'))
A(SIDE(QK('&ldquo;as the command to read cannot be obeyed unless we are first taught to read, even so ' + GOLDQ('the command to sing cannot be obeyed unless we are first taught to sing.') + '&rdquo;',
     'Walter Scott, preface to his <i>Psalms, Hymns, and Spiritual Songs</i> (1839), p. vi', 'Taught to read, taught to sing', 'scott39',
     'The Book and the Song in one sentence. Scott printed the book &ldquo;with the Music of Mason&rsquo;s Sacred Harp&rdquo; (the Masons&rsquo; Cincinnati tunebook, not the 1844 Georgia <i>Sacred Harp</i>), &ldquo;that the brethren may not be compelled to rely for music on the scanty resources of their own memory merely.&rdquo; Verified this month: the line usually cited to <i>The Evangelist</i> is here. OCR &ldquo;wo,&rdquo; &ldquo;fitst.&rdquo;'), 'walter-scott-oval.png'))
A(ST('Raccoon John Smith,<br>' + G('to a few disciples with no preacher:'),
  'Monticello, Kentucky, 1832. Back to Chapter 10: Smith, whose wife Anna had a sweet voice and was out singing to a dying neighbor the night their cabin burned. Now a little group without a preacher asks what to do.', 'Kentucky, 1832'))
A(SIDE(QK('&ldquo;If you can not exhort one another, pray together ; or, if you can not do that, then ' + GOLDQ('read the Book and sing.') + '&rdquo;',
     WIL + ', p. 427', 'The Book and the Song', 'wil',
     'Next: &ldquo;They followed his advice, and grew in grace and in knowledge ; and soon, one of them began to speak in public.&rdquo; The priesthood of all believers, in one sentence: no preacher needed, only the Book and the song. Smith, dying, 1868: &ldquo;Daughter, I want some music to cheer me through this dark Valley&rdquo; (p. 573).'), 'smith-sartain-bg.jpg'))
A(SIDE(QK('&ldquo;We can count by scores churches without instruments, in which ' + GOLDQ('not one in ten joins in the singing') + '&rdquo;',
     E70 + ', p. 36', 'Then, silence', 'lam2',
     'Isaac Errett, 1870. By then many churches had gone quiet: &ldquo;The singing has been resigned to the few; the masses&hellip; have given themselves to silence.&rdquo; His remedy: &ldquo;see to it that all who can sing are taught to sing.&rdquo; (His mother, as a girl, had been refused the singing school: side path material in the first draft.) The instruments came in the 1850s&ndash;60s; the fight was always over whose voice.'), 'errett-portrait.jpg'))
A(ST('And the singing schools<br>' + G('taught everyone to sing.'),
  'Shape notes, two-week schools in the country, a teacher who picked cotton by day and taught at night (Tillit Teddlie, secondhand). Back to the quiz. The Book and the Song again: the church taught its people to read, and to sing.', 'The singing schools'))
A(QK('&ldquo;There had been no meeting here for five years&hellip; I then converted it into a singing school; this took well&hellip; Now we have taken in members ' + GOLDQ('out of my singing school') + ' until we have twenty-three&rdquo;',
     'P. E. Davis, Antioch, Florida &middot; <i>Gospel Advocate</i>, September 23, 1909, p. 1205', 'A church raised by singing', 'ga09',
     'He came &ldquo;six years ago&rdquo;; the church had broken up over its elder&rsquo;s scandal; people told him &ldquo;You can&rsquo;t do anything here.&rdquo; A Sunday school failed: &ldquo;the neighborhood was prejudiced against Sunday schools.&rdquo; He closes: &ldquo;We have no finances; we feel our poverty; still, we have the gift of continuance.&rdquo; OCR &ldquo;twen&shy; ty-three,&rdquo; &ldquo;It.&rdquo;'))
A(QK('&ldquo;Is it right for a sister to lead the singing in public worship?&rdquo; &middot; &ldquo;It is better for a man to lead the singing, and they ought to learn and do it. ' + GOLDQ('If they will not, I think a sister may.') + '&rdquo;',
     '&ldquo;A Sister,&rdquo; Gowers, Tennessee, and David Lipscomb &middot; <i>Gospel Advocate</i>, March 9, 1899', 'Who may lead?', 'ga99',
     'She cited &ldquo;Let your women keep silence in the churches.&rdquo; Lipscomb: &ldquo;I do not think a sister violates that law in singing. She is not in this usurping the position of teacher.&rdquo; In 1907 he added: &ldquo;Women have been singing in the service of God ever since Moses led them through the Red Sea.&rdquo; The ideal voiced, not yet extended. OCR spacing throughout.'))

# ---------- V. THE SONG GOES ON ----------
A(SECT('Part V', 'The Song Goes On', 'Beyond our walls', 'The same gift, carried by others. Learning from Christians beyond our walls is itself our tradition.'))
A(QK('&ldquo;An important part of the mass meetings was the freedom songs. ' + GOLDQ('In a sense the freedom songs are the soul of the movement.') + '&rdquo;',
     'Martin Luther King Jr., <i>Why We Can&rsquo;t Wait</i> (1964), ch. 4, p. 61', 'The freedom songs', 'king',
     'The mass meetings met in Black churches and sang church songs. &ldquo;We Shall Overcome&rdquo; grew partly from Charles Tindley&rsquo;s hymn &ldquo;I&rsquo;ll Overcome Some Day&rdquo; (first printed 1901), through the Charleston tobacco strike (1945), Highlander, and the student movement (1960). Read p. 61 in the printed book before class (from the searchable text).'))
A(QK('&ldquo;I would start a song and everybody would join in. After the song, the differences among us would not be as great. Somehow, making a song required ' + GOLDQ('an expression of that which was common to us all.') + '&rdquo;',
     'Bernice Johnson Reagon, &ldquo;Black Music in Our Hands&rdquo; (1977)', 'In jail, Albany, Georgia', 'reag',
     'Reagon, a student in the Albany Movement (1961&ndash;62), later founder of Sweet Honey in the Rock, on singing in jail. A song started by anyone; everyone joins. (From the searchable text; read the printed page.)'))
A(QK('&ldquo;I am a grassroot, ' + GOLDQ('a grassroot filled with the Holy Spirit.') + '&rdquo;',
     'L&uuml; Xiaomin, writer of the <i>Canaan Hymns</i>, as quoted in <i>Christianity Today</i>, December 11, 2025', 'China, today', 'ct25',
     'A farm girl in Henan who left school and learned her characters herding sheep; since 1990 more than two thousand songs, spread by cassette and by itinerant preachers, sung by China&rsquo;s house churches. Also: &ldquo;I don&rsquo;t really understand music theory, but I know the Spirit gives the song.&rdquo; Through the reporter&rsquo;s translation.'))

# ---------- VI. WHAT IT MEANT ----------
IDEAS = [
    ('The Reformation gave the people<br>' + G('the Book, the Prayer, and the Song.'),
     'Our Wild Democracy in one sentence. Tyndale and the 1538 Bible; the 1549 Prayer Book; Luther, Geneva, Paul&rsquo;s Cross, Watts, the Wesleys. Each gift was resisted, and each was carried by ordinary people: a beggar in Magdeburg, six thousand at Paul&rsquo;s Cross, coal miners, a church formed in a ring.'),
    ('Singing is the priesthood of all believers,<br>' + G('embodied: no one sings for you.'),
     'Keach: &ldquo;the whole Church is that spiritual Priesthood.&rdquo; Campbell 1830: the church rises from the table to sing &ldquo;And made us priests to God.&rdquo; 1 Corinthians 14:26: &ldquo;every one of you hath a psalm.&rdquo; Austintown: everyone could &ldquo;see all the rest.&rdquo;'),
    ('We are the tail end of this story,<br>' + G('and the keepers of its song.'),
     'Our a cappella singing, usually defended on other grounds, keeps the oldest form of the people&rsquo;s song: everyone singing, anyone may lead, no one standing in. Scott: &ldquo;taught to sing.&rdquo; Errett: &ldquo;all who can sing.&rdquo; The singing schools. Keep it by teaching it.'),
]
def IDEA(k):
    h, n = IDEAS[k - 1]
    return ('<section class="slide idea room"><div class=eyebrow>Idea %d of %d</div><h2 style="max-width:none">%s</h2><aside class=notes>%s</aside></section>' % (k, len(IDEAS), h, n))
A(SECT('Part VI', 'What It Meant', 'The gifts &middot; The priesthood &middot; The keepers', 'Three ideas.'))
A(THREE(None, 'All three gifts at once. The Bible in every hand (Chapter 3), the prayer of every member (Chapter 6, Brush Run), the song in every mouth (this morning).', 'Three gifts'))
A(IDEA(1))
A(QK('&ldquo;How is it then, brethren? when ye come together, ' + GOLDQ('every one of you hath a psalm') + '&rdquo;',
     '1 Corinthians 14:26 (KJV)', 'From the beginning', 'scr',
     'The verse goes on: &ldquo;hath a doctrine, hath a tongue, hath a revelation, hath an interpretation. Let all things be done unto edifying.&rdquo; Ephesians 5:19 (ASV): &ldquo;speaking one to another in psalms and hymns and spiritual songs.&rdquo; One another: mutual, every member.', size='clamp(48px,10vmin,128px)', width='20ch'))
A(QK('&ldquo;They then arose, and with one consent, sang&mdash;&lsquo;To him that lov&rsquo;d the sons of men, And wash&rsquo;d us in his blood; To royal honors rais&rsquo;d our heads, ' + GOLDQ('And made us priests to God.') + '&rsquo;&rdquo;',
     'Alexander Campbell, &ldquo;Breaking the Loaf,&rdquo; <i>Millennial Harbinger</i> Extra (1830), pp. 67&ndash;68', 'From the table, a song', 'mh30',
     'Campbell&rsquo;s model church: the loaf passed &ldquo;from one to another, until they all partook of it,&rdquo; &ldquo;each one waiting upon his brother.&rdquo; Then they rose and sang. Table and song in one scene.'))
A(IDEA(2))
A(IDEA(3))

# ---------- CLOSE ----------
A('<section class="slide room"><div class=eyebrow>Today&rsquo;s ideas</div>'
  '<div class="litany ideasum" style="text-align:left;gap:1vmin;margin-top:2vmin">'
  + ''.join('<div class=no style="font-size:clamp(28px,5vmin,62px)"><span style="color:var(--gold);display:inline-block;width:1.6em">%d.</span>%s</div>' % (n, h.replace('<br>', ' ')) for n, (h, _) in enumerate(IDEAS, 1))
  + '</div><aside class=notes>All three together.</aside></section>')
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>Prompts: Which of the three gifts do we hold most tightly, and which least? Who in our church does not sing, and why? Where do we still let a few stand in for the many? What would it take to teach everyone?</aside>',
         w3b.pick('&#9670; for discussion', 0), flags=re.S).replace('&#9670; for discussion', '&#9670; for discussion &middot; Chapter 12', 1))
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>The site: stone-campbell.micahredding.com. Today&rsquo;s sources: Jewel&rsquo;s letters; Tyndale; the 1538 Injunctions; the 1549 Prayer Book; Luther&rsquo;s letters; Langhans&rsquo;s chronicle; Calvin; Watts; the Wesleys; Davidson; Hatch; Hayden; Campbell; Scott; Williams; Errett; the <i>Gospel Advocate</i>; King; Reagon; <i>Christianity Today</i>.</aside>',
          w3b.pick('stone-campbell.micahredding.com'), flags=re.S).replace('<h2 class=url>stone-campbell.micahredding.com</h2>',
          '<h2 class=url style="letter-spacing:.02em"><span style="color:var(--gold)">stone-campbell</span><span style="color:#ede4d3;opacity:.75">.micahredding.com</span></h2>', 1))

# We sing (closing song: see CLOSING below; set after the hymn check, 2026-12-08)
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
CLOSING = [BG(ST('We sing<br>' + G('the people&rsquo;s song.'),
  'William Kethe&rsquo;s Psalm 100, first printed in the London and Geneva psalters of 1560&ndash;61 (Julian, <i>Dictionary of Hymnology</i>, pp. 43&ndash;44): the kind of song the six thousand sang at Paul&rsquo;s Cross that year. The tune, Old Hundredth, came from the Genevan Psalter of 1551 (Louis Bourgeois). Then the Doxology, which ends the Kingswood colliers&rsquo; hymn, to the same tune. Text as in a standard nineteenth-century form (<i>The Hawaiian Hymnal</i>, 1862): &ldquo;flock&rdquo; began as a printer&rsquo;s slip for Kethe&rsquo;s &ldquo;folk&rdquo;; some books read &ldquo;mirth&rdquo; for &ldquo;fear&rdquo; (Scottish Psalter, 1650). Behind: a page of the French Genevan Psalter (Lyon, 1562), Psalm 134, &ldquo;Or sus, serviteurs du Seigneur,&rdquo; with the melody that became Old Hundredth. Alternative: Isaac Errett&rsquo;s &ldquo;A Morning Hymn&rdquo; (1865), also long metre (in the first draft); it does not borrow from Ken.', 'We sing'), 'geneva-psalter-1562.jpg', .25)] + \
    [_verse(v, 'Psalm 100 &middot; William Kethe, 1561 &middot; Old Hundredth', 'Stanza %d of 4.' % (i + 1), 'ps100') for i, v in enumerate(PS100)] + \
    [_verse(('Praise God, from whom all blessings flow,', 'Praise him all creatures here below,', 'Praise him above, ye heavenly host,', 'Praise Father, Son, and Holy Ghost.'),
            'The Doxology &middot; Old Hundredth', 'Thomas Ken (1695/1709), the last stanza of his morning and evening hymns; it ends Charles Wesley&rsquo;s hymn for the Kingswood colliers (1740), the text checked there. Sing, and end.', 'kw')]
for _s in CLOSING: A(_s)
A(BLACK)
