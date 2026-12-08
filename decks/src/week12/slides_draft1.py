# -*- coding: utf-8 -*-
# FIRST DRAFT (2026-12-07), kept for reference: "Christians have always fought about singing." Not built. The deck is slides.py.
# Chapter 12: The Story of Congregational Singing (planned for Sunday, December 20, 2026; probably the last session; end by singing).
# Micah's frame (2026-12-02): Christians have always found singing contentious, which softens our own contention over
# instruments, a question that did not enter the period we have studied. Every fight was over the people's voice:
# who may sing, what and how, whether to sing at all. Then our people sang (Austintown, 1828); then Isaac Errett's
# life (his mother kept from the singing school; the Warren choir war; "taught to sing"). Then what it meant, a
# current voice from beyond our walls, and the close: we sing Errett's own Morning Hymn.
# Research: stone-campbell-database, 10 Research Projects/The Whole Church Sings/ (08, 09, 10).
# Build:  python3 decks/src/week12map/build.py   ->  decks/chapter12.html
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
PORTRAIT, WITHBG, SIDEBG, TALK, SECT = w9.PORTRAIT, w9.WITHBG, w10.SIDEBG, w10.TALK, w10.SECT
have = w9.have

PUBLIC = os.environ.get('CH12_PUBLIC') == '1'

HAY = 'A. S. Hayden, <i>Early History of the Disciples in the Western Reserve</i> (1875)'
LAM1 = 'J. S. Lamar, <i>Memoirs of Isaac Errett</i>, vol. 1 (1893)'
LAM2 = 'J. S. Lamar, <i>Memoirs of Isaac Errett</i>, vol. 2 (1893)'
DAV = 'Robert Davidson, <i>History of the Presbyterian Church in Kentucky</i> (1847)'
KEACH = 'Benjamin Keach, <i>The Breach Repaired in God&rsquo;s Worship</i> (1691)'
WATTS07 = 'Isaac Watts, Preface to <i>Hymns and Spiritual Songs</i> (1707)'
WATTS19 = 'Isaac Watts, Preface to <i>The Psalms of David Imitated</i> (1719)'
E70 = 'Isaac Errett, &ldquo;Instrumental Music in Our Churches,&rdquo; <i>Christian Standard</i>, April 30, 1870 &middot; in ' + LAM2

def ST(html, note, eyebrow=''):
    # a story card: the narrative in plain words between the quotations (Chapter 10's convention)
    return CARD(html, note, eyebrow)
def PERSON(img, name, line, note, eyebrow='', h='66vh'):
    # a name slide; a plain card until the portrait is in decks/src/week9/images/
    if have(img):
        return PORTRAIT(img, name, line, note, eyebrow=eyebrow, h=h, frame=False)
    return CARD(name + '<div class=sub style="margin-top:2vmin">' + line + '</div>', note, eyebrow)
def SIDE(slide, img, dim=.5, h=100):
    # the person's portrait at the side (Chapter 10's standard), when we have it
    return SIDEBG(slide, img, dim, h=h) if have(img) else slide
def BG(slide, img, dim=.3, pos='center'):
    return WITHBG(slide, img, dim, pos) if have(img) else slide
def GOLDQ(t):
    return '<span style="color:var(--gold)">%s</span>' % t

S = []
A = S.append
def HIDE(slide): pass

# ---------- OPENING ----------
A(w3b.S[0])   # the class title

# Quiz (quizzes.md, first item): "What are these? Extra points if you can sing this." The shape notes.
def _quiz_img():
    for n in ('shape-notes-rudiments.jpg', 'shape-notes.jpg'):
        if have(n):
            return '<img src="%s" alt="" style="max-height:62vh;max-width:84vw;object-fit:contain;border:1px solid rgba(201,162,74,.55);filter:sepia(.15)">' % w9.b64(n)
    return ('<div style="display:flex;gap:5vw;justify-content:center;align-items:center;margin-top:4vmin">'
            '<svg viewBox="0 0 100 100" style="width:14vmin"><polygon points="10,90 90,90 10,10" fill="#ede4d3"/></svg>'
            '<svg viewBox="0 0 100 100" style="width:14vmin"><ellipse cx="50" cy="50" rx="44" ry="32" fill="#ede4d3"/></svg>'
            '<svg viewBox="0 0 100 100" style="width:14vmin"><rect x="14" y="22" width="72" height="56" fill="#ede4d3"/></svg>'
            '<svg viewBox="0 0 100 100" style="width:14vmin"><polygon points="50,8 92,50 50,92 8,50" fill="#ede4d3"/></svg></div>')
A('<section class="slide"><div class=eyebrow>Quiz</div>'
  '<h2 style="max-width:none;font-size:clamp(40px,7.4vmin,94px)">What are these?</h2>'
  '<div style="display:flex;justify-content:center;margin-top:2vmin">' + _quiz_img() + '</div>'
  '<div class=sub style="margin-top:2vmin">Extra points if you can sing this.</div>'
  '<aside class=notes>From <code>quizzes.md</code>. Shape notes: fa (triangle), sol (oval), la (square), mi (diamond). Four shapes, so a farmer who could not read music could still sight-read four-part harmony. Let the room sing it. Hold it: we come back to the shape notes at the end of the story, and they are the answer to a problem.</aside></section>')

A(CARD('Last week:<br>' + G('&ldquo;Our God, He Is Alive&rdquo;'),
  'Recap of Chapter 11, Restoration and Science (December 13). Revise after it is taught. 728b, A. W. Dicus, a physicist (1966): natural theology, sung by the whole congregation. Quote only the title line (copyright). This morning: the singing itself, and why the whole congregation sings.', 'Recap'))

A('<section class="slide"><div class=eyebrow>Our Wild Democracy &middot; Chapter 12</div>'
  '<h1>The Story of Congregational Singing</h1><div class=table-line></div>'
  '<div class=sub>Christians have always fought about singing</div>'
  '<aside class=notes>Chapter 12, and probably our last session. We end by singing. Micah&rsquo;s frame: Christians over the centuries have found singing incredibly contentious. Our own fight over instruments is the latest chapter of a very old argument, and instruments never entered the founders&rsquo; worship: they were first argued in print about 1849&ndash;51 and first used about 1855&ndash;59. Every older fight was over the people&rsquo;s voice. Research: database <i>The Whole Church Sings</i>, notes 08&ndash;10.</aside></section>')

# ---------- I. WHO MAY SING? ----------
A(SECT('Part I', 'Who May Sing?', 'The clergy&rsquo;s song', 'For most of Christian history the singing in church belonged to the clergy and the choir.'))
A(ST('For centuries, the singing in church<br>' + G('belonged to the clergy and the choir.'),
  'Not at the start: Pliny (c. 112) reports Christians singing &ldquo;a hymn to Christ as to a god,&rdquo; and Basil and Chrysostom describe whole congregations singing psalms. But over the centuries the song moved to the clergy and trained singers, and the people listened.', 'Who may sing?'))
A(QK('&ldquo;No others shall sing in the Church, save only the canonical singers, who go up into the ambo and sing from a book.&rdquo;',
     'Council of Laodicea (c. 363&ndash;364), Canon 15 &middot; NPNF, 2nd ser., vol. 14', 'An early rule', 'laod',
     'A local council in Phrygia; date uncertain. The ancient summary: &ldquo;No one should ascend the ambon unless he is tonsured.&rdquo; Honest gloss: the canon&rsquo;s editor (Hefele) thinks it only forbade non-cantors &ldquo;taking the lead,&rdquo; since Basil and Chrysostom show congregations still singing; others (Binius) read it as silencing the laity. Either way: who leads the song is already a question of office.'))
A(QK('&ldquo;elevated so that it can be seen by all&rdquo;',
     'Bishop Eudes de Sully&rsquo;s statutes (Paris, 1196&ndash;1208), as Herbert Thurston gives them &middot; <i>Catholic Encyclopedia</i>, vol. 5 (1909), &ldquo;The Elevation&rdquo;', 'The people&rsquo;s part: to watch', 'thur',
     'The medieval Mass: the priest and choir sang; the people&rsquo;s part became seeing. The Host was raised after the words of consecration; a bell was tolled &ldquo;in order that those at work in the fields might kneel down and adore&rdquo; (Thurston). &ldquo;An extraordinary desire developed to see the Host.&rdquo;', size='clamp(44px,9vmin,116px)', width='22ch'))
A(QK('&ldquo;For who doubts that originally all the people sang these which now only the choir sings&hellip;?&rdquo;',
     'Martin Luther, <i>Formula Missae</i> (1523), LW 53:36&ndash;37', 'The Reformation', 'none',
     'Luther wanted &ldquo;as many songs as possible in the vernacular which the people could sing during mass.&rdquo; Checked against LW as quoted by the Evangelical Lutheran Synod&rsquo;s &ldquo;The First Lutheran Hymnbooks&rdquo; (2024); database <i>The Whole Church Sings</i>, note 03. Calvin&rsquo;s Geneva put the psalms in the people&rsquo;s mouths. The Reformers gave the song back, and then argued for three centuries about what the people might sing.'))
A(PERSON('pius-x-portrait.jpg', 'Pope Pius X', 'Rome &middot; 1903',
  'Four centuries on, Rome too wanted the people singing. Pius X&rsquo;s first great act on worship, <i>Tra le sollecitudini</i>, November 22, 1903. Photograph, public domain.', eyebrow='Rome, 1903'))
A(SIDE(QK('&ldquo;so that the faithful may again take a more active part in the ecclesiastical offices, as was the case in ancient times.&rdquo;',
     'Pius X, <i>Tra le sollecitudini</i> (1903), &sect;3', 'The people&rsquo;s song, restored', 'pius',
     'The sentence begins: &ldquo;Special efforts are to be made to restore the use of the Gregorian Chant by the people&rdquo;. The introduction gives the Catholic Church the phrase &ldquo;active participation.&rdquo; Translation: Adoremus; Italian at vatican.va.'), 'pius-x-portrait.jpg'))
A(SIDE(QK('&ldquo;women, being incapable of exercising such office, cannot be admitted to form part of the choir.&rdquo;',
     'Pius X, <i>Tra le sollecitudini</i> (1903), &sect;13', 'In the same document', 'pius',
     'Because &ldquo;singers in church have a real liturgical office.&rdquo; Next sentence: high parts &ldquo;must be taken by boys, according to the most ancient usage of the Church.&rdquo; The Sistine Chapel&rsquo;s last castrato, Alessandro Moreschi, sang there until 1913 (secondhand). The same document opens the song to the people and closes the choir to women.'), 'pius-x-portrait.jpg'))

# ---------- II. WHAT, AND HOW? ----------
A(SECT('Part II', 'What, and How?', 'The Protestant psalm', 'The Reformed churches gave the people the psalms; then argued over how to sing them, and whether to sing anything else.'))
A(QK('&ldquo;But for the present, where many in the Congregation cannot read, it is convenient that the Minister&hellip; doe read the Psalme, line by line, before the singing thereof.&rdquo;',
     'Westminster Assembly, <i>Directory for the Public Worship of God</i> (1645), &ldquo;Of Singing of Psalmes&rdquo;', 'Lining out', 'wd',
     'Just before: &ldquo;That the whole Congregation may joyne herein, every one that can reade is to have a Psalme book, and all others not disabled by age, or otherwise, are to be exhorted to learn to reade.&rdquo; Omitted after &ldquo;Minister&rdquo;: &ldquo;or some other fit person appointed by him and the other Ruling Officers.&rdquo; The leader reads a line; the people sing it back. &ldquo;For the present&rdquo; lasted generations. Our grandparents&rsquo; churches still knew a song leader.'))
A(QK('&ldquo;I my self have twice in one Note paused to take Breath.&rdquo;',
     'Thomas Walter, <i>The Grounds and Rules of Musick Explained</i> (Boston, 1721), preface', 'How slow it became', 'walt',
     'A Boston minister arguing for singing by note. The sentence: &ldquo;a tedious Protraction of the Notes beyond the compass of a Man&rsquo;s Breath, and the Power of his Spirit: A Fault very frequent in the Country, where I my self have twice in one Note paused to take Breath.&rdquo; Also: &ldquo;there are no two Churches that sing alike.&rdquo;', size='clamp(48px,10vmin,128px)', width='20ch'))
A(PERSON('watts-portrait.jpg', 'Isaac Watts', 'English Congregationalist &middot; 1674&ndash;1748',
  'Watts wrote &ldquo;When I Survey the Wondrous Cross&rdquo; and &ldquo;Joy to the World.&rdquo; Side path: how he started, as the story was told.', eyebrow='A young man'))
A(QK('&ldquo;The hymns which were sung at the dissenting-meeting at Southampton were so little to the gust of Mr. Watts that he could not forbear complaining of them to his father. The father bid him try what he could do to mend the matter.&rdquo;',
     'John Morgan, reporting Samuel Price &middot; Thomas Gibbons, <i>Memoirs of the Rev. Isaac Watts</i> (1780), pp. 254&ndash;55', 'Side path &middot; how he started', 'none',
     'Tradition, not documented fact: first printed in 1780, at third hand (Watts&rsquo;s colleague Price told Morgan; Morgan wrote to Gibbons), about eighty-five years after the event. The earliest source says &ldquo;hymns,&rdquo; not psalms. Checked by eye against the Gibbons scan (archive.org memoirsofrevisaa00gibb); database note 10.'))
A(SIDE(QK('&ldquo;that part of Worship which of all others is the nearest a-kin to Heaven: and &lsquo;tis pity that this of all others should be performed the worst upon Earth.&rdquo;',
     WATTS07, 'Watts, 1707', 'w07',
     'Next: &ldquo;To see the dull Indifference, the negligent and the thoughtless Air that sits upon the Faces of a whole Assembly, while the Psalm is on their Lips, might tempt even a charitable Observer to suspect the Fervency of inward Religion.&rdquo;'), 'watts-portrait.jpg'))
A(SIDE(QK('&ldquo;In all places I have kept my grand Design in View, and that is to teach my Author to ' + GOLDQ('speak like a Christian.') + '&rdquo;',
     WATTS19, 'What may be sung', 'w19',
     'The author: David. Watts rewrote the psalms so Christians could sing of Christ: &ldquo;For why should I now address God my Saviour in a Song with burnt sacrifices of Fatlings and with the Incense of Rams?&rdquo; To the psalms-only churches, this was singing &ldquo;human composition&rdquo; in worship. Note: Watts himself praised lining out; his quarrel was with what was sung, not how.'), 'watts-portrait.jpg'))
A(BG(ST('Lexington, Kentucky, 1789.<br>' + G('A Presbyterian minister would sing only the old psalms.'),
  'Adam Rankin, pastor at Mount Zion, Lexington. The Synod of 1787 had allowed Watts&rsquo;s psalms while being &ldquo;far from disapproving of Rouse&rsquo;s version,&rdquo; the old literal psalms, &ldquo;as each congregation may judge to be most for their peace and edification.&rdquo; Rankin would not have it. This is Stone&rsquo;s Kentucky, seven years before he came (1796). Our source is a Presbyterian historian writing against Rankin; the tone is his.', 'Kentucky'), 'stone-1847-bg.jpg', .2))
A(QK('&ldquo;all the admirers of Watts he unceremoniously debarred from the Lord&rsquo;s table.&rdquo;',
     DAV + ', p. 89', 'The table, fenced by a hymnbook', 'davi',
     'The Presbytery&rsquo;s charge: &ldquo;that he had unwarrantably debarred from the table of the Lord, all such as used or approved Watts&rsquo; Psalmody.&rdquo; Back to Chapter 1: the fenced table. Here the fence is what you sing.', size='clamp(44px,9vmin,116px)', width='24ch'))
A(QK('&ldquo;Tell me was the institution of Watts of Heaven or of men, and I will tell you by what authority I did these things.&rdquo;',
     'Adam Rankin, asked by what authority he went to the General Assembly &middot; ' + DAV + ', p. 89', 'His answer', 'davi',
     'Rankin turning Jesus&rsquo; question (Mark 11:30) on the Presbyterians. He also claimed dreams and visions directed him. OCR: &ldquo;w^ill.&rdquo;'))
A(QK('&ldquo;a hundred of the spectators promptly stepped forward, and giving him the right hand of fellowship, pledged themselves to stand by him.&rdquo;',
     DAV + ', p. 92', 'His trial, April 1792', 'davi',
     'Censured, suspended, he walked out: &ldquo;I appeal to God, angels and men.&rdquo; His party drew &ldquo;portions of twelve congregations, representing five hundred families.&rdquo; Deposed October 2, 1792; his party joined the Associate Reformed in 1793. Davidson insists Rankin was tried for slander and for fencing the table, not for his psalmody.'))

# ---------- III. WHETHER TO SING AT ALL ----------
A(SECT('Part III', 'Whether to Sing at All', 'Baptists in London', 'Some churches did not sing at all. The Campbells joined the Baptists in 1813; this is a Baptist story.'))
A(ST('In the 1600s, many English Baptist churches<br>' + G('did not sing at all.'),
  'Particular Baptists, London. Singing was a &ldquo;set form,&rdquo; like a written prayer; and the unconverted might sing alongside the saints. Ivimey (1814): &ldquo;the prejudices amongst his people against singing were general among the baptists.&rdquo;', 'London'))
A(PERSON('keach-portrait.jpg', 'Benjamin Keach', 'Baptist pastor &middot; Horsley-down, Southwark &middot; 1640&ndash;1704',
  'A tailor turned preacher, pilloried in 1664 for a children&rsquo;s primer. Pastor of the Baptist church at Horsley-down, Southwark, from 1668. Our first story.', eyebrow='Our first story'))
A(SIDE(ST('His church sang one hymn:<br>' + G('after the Lord&rsquo;s Supper.'),
  'As Jesus and the disciples did: &ldquo;when they had sung an hymn, they went out&rdquo; (Matthew 26:30). Crosby (1740): Keach &ldquo;first obtained their consent to the practice of it at the conclusion of the sacrament of the Lord&rsquo;s supper,&rdquo; with only two brethren opposed. These were the years of persecution, when meeting at the table could mean prison: Ivimey says they &ldquo;had often left the Lord&rsquo;s table to appear at the Magistrate&rsquo;s bar.&rdquo;', 'Southwark, 1670s'), 'keach-portrait.jpg'))
A(SIDE(QK('&ldquo;Hath not the Church sung at breaking of Bread always for 16 or 18 Years last past, and could not, nor would omit it in the time of the late Persecution?&rdquo;',
     KEACH + ', letter to his church, April 3, 1691', 'Through the persecution', 'keach',
     'Keach to &ldquo;my Beloved Brethren and Sisters, (who meet on Horselydown).&rdquo; Then thanksgiving days for &ldquo;12 or 14 Years.&rdquo; In 1691 the church voted to sing every Lord&rsquo;s Day. Spelling as printed.'), 'keach-portrait.jpg'))
A(SIDE(QK('&ldquo;almost every ones Hand was up for it&hellip; but about 5 or 6 at most (as I remember) were against it.&rdquo;',
     KEACH + ', letter to his church', 'The vote', 'keach',
     'Omitted: &ldquo;or to give Liberty to the Church at such times to sing. And when put up in the Negative,&rdquo;. The congregation decided, by hands. Back to Brush Run (Chapter 6): the choice of the people.'), 'keach-portrait.jpg'))
A(SIDE(QK('&ldquo;they might freely go forth, and we would not be offended with them&hellip; for we are not Lords over one anothers Faith, but ' + GOLDQ('Helpers of each others Joy.') + '&rdquo;',
     KEACH + ', letter to his church', 'Those who could not sing', 'keach',
     'Two places, one letter. The first: &ldquo;if those few Brethren and Sisters who were not satisfied, could not stay whilst we sung, they might freely go forth&hellip;&rdquo; The second, a little later: &ldquo;For the Lord&rsquo;s sake let us not fall out by the way&hellip; for we are not Lords over one anothers Faith, but Helpers of each others Joy.&rdquo; (2 Corinthians 1:24.) Freedom of conscience, in the hymn.'), 'keach-portrait.jpg'))
A(QK('&ldquo;Singing is Teaching, Coloss. 3.16. and Speaking, Ephes. 5.19. both of which are plainly forbidden to Women in the Church.&rdquo;',
     'Isaac Marlow, <i>A Brief Discourse concerning Singing</i> (1690), p. 21', 'The objection', 'marl',
     'Marlow, a member of Keach&rsquo;s own church, led the opposition: &ldquo;I therefore greatly marvel that any Man should assert and admit of such a Practice as Womens Singing.&rdquo; He also called set hymns &ldquo;counterfeiting that excellent Gift of the Holy Spirit.&rdquo;'))
A(SIDE(QK('&ldquo;Obj. But (say you) there is no Institution for Womens Singing. Answ. No need; ' + GOLDQ('&lsquo;tis a Moral Duty.') + '&rdquo;',
     KEACH + ', p. 142', 'Keach&rsquo;s answer', 'keach',
     'Also: &ldquo;We see all Men and Women more or less are naturally as apt and ready to sing as to speak&rdquo; (p. 35); &ldquo;The Lord deliver poor Women, and Men too, from such kind of Doctrine as this&rdquo; (<i>Answer to Mr. Marlow&rsquo;s Appendix</i>, pp. 34&ndash;35). Hanserd Knollys: women &ldquo;have the Essence of Singing (as well as Men) both in their Souls, and with their Voices.&rdquo;'), 'keach-portrait.jpg'))
A(SIDE(QK('&ldquo;the whole Church is that spiritual Priesthood, to offer up spiritual Sacrifices acceptable to God by Jesus Christ&rdquo;',
     KEACH + ', p. 133', 'Why everyone sings', 'keach',
     '1 Peter 2:5. Also p. 101: &ldquo;pray what ground has one Man to sing from hence more than another? Are not all equally concerned to praise God?&rdquo; The priesthood of all believers, as the reason for congregational singing, in 1691.'), 'keach-portrait.jpg'))
A(ST('The objectors left and founded their own church:<br>' + G('&ldquo;on the same principles, singing only excepted.&rdquo;'),
  'Thomas Crosby, <i>History of the English Baptists</i>, vol. 4 (1740), p. 301, quoted by Ivimey (1814), vol. 2, p. 432. The church at Maze Pond, Southwark, formed about 1691&ndash;92. The 1692 General Assembly named a committee &ldquo;to reconcile the angry brethren.&rdquo;', 'Maze Pond'))
A(QK('&ldquo;The practice of disusing singing in public worship was continued till after the death of Mr. Edward Wallin, 1733.&rdquo;',
     'Joseph Ivimey, <i>History of the English Baptists</i>, vol. 2 (1814), p. 432', 'Forty years', 'ivi',
     'Then: &ldquo;Mr. West his successor made it a condition of his acceptance of their call to the pastoral office that they should introduce the practice.&rdquo; A church silent for some forty years, until a pastor would not come unless they sang. OCR: &ldquo;tiU,&rdquo; &ldquo;ueath oi.&rdquo; At Eythorne, Kent, a General Baptist church did not sing &ldquo;till about 1750&rdquo; (Ivimey p. 217).'))

# ---------- IV. OUR PEOPLE SANG ----------
A(SECT('Part IV', 'Our People Sang', 'The Western Reserve, 1828', 'Walter Scott&rsquo;s preaching on the Western Reserve (Chapter 10). Whole communities were baptized and formed churches.'))
A((ST('Austintown, Ohio, 1828.<br>' + G('A new church is formed on the green.'),
  'Walter Scott had preached through the Western Reserve that spring (Chapter 10). The day came to gather the new disciples as a church. Hayden: &ldquo;the day appointed for collecting the disciples as a church of Christ was fair, and a large assembly convened. Scott, Bentley, and Raines were present. After a discourse in the house, we were called out upon the green in front of it.&rdquo; Hayden writes as one who was there.', 'Austintown')))
A(QK('&ldquo;Here all the disciples, one hundred and ten in number, were disposed in a large circle.&rdquo;',
     HAY + ', p. 132', 'A circle', 'hay',
     'The preachers stood in a gap of about twelve feet.', size='clamp(44px,9vmin,116px)', width='24ch'))
A(QK('&ldquo;each member, with his right hand clasping the left of the one next him, so stood, that he could ' + GOLDQ('see all the rest') + '&rdquo;',
     HAY + ', p. 132', 'Hand in hand', 'hay',
     'Everyone facing everyone. Compare the Sacred Harp&rsquo;s hollow square today: singers facing one another, &ldquo;singing for each other and for God&rdquo; rather than for an audience. OCR reads &ldquo;airthe&rdquo; for &ldquo;all the.&rdquo;', size='clamp(40px,8.4vmin,108px)', width='26ch'))
A(QK('&ldquo;Then the hymn: &lsquo;Lo! he comes, with clouds descending&rsquo;&hellip; led by Hayden and Henry, was sung with ' + GOLDQ('raptures of joy.') + ' So began the church of Austintown.&rdquo;',
     HAY + ', pp. 132&ndash;133', 'Then they sang', 'hay',
     'Omitted: the hymn&rsquo;s second line, &ldquo;Once for favored sinners slain.&rdquo; A hymn by Charles Wesley and John Cennick, Methodists, sung by a church of new Disciples. Before it: Scott&rsquo;s prayer, &ldquo;imploring blessings unbounded and unending from the divine Head upon every member of his mystic body.&rdquo;'))
A(PERSON('wilcox-william-hayden.jpg', 'William Hayden', 'The singer &middot; 1799&ndash;1863',
  'Scott&rsquo;s companion on the Reserve. Side path: why Scott chose him.', eyebrow='Side path &middot; the singer'))
A(SIDE(QK('&ldquo;Brethren, give me my Bible, my Head, and Bro. William Hayden, and we will go out and convert the world.&rdquo;',
     'Walter Scott, 1828 &middot; ' + HAY + ', p. 174', 'Side path &middot; why Scott chose him', 'hay',
     'Hayden p. 175: Scott chose him &ldquo;not because he could preach better than any one else, but for his powers of music.&rdquo; When Scott could not get a hearing: &ldquo;I&rsquo;ll send Willie, and he&rsquo;ll sing you out!&rdquo; &ldquo;For twenty-five years he was absent from his own home on an average two hundred and forty days and nights each year&rdquo; (p. 179). His tune for &ldquo;When the King of kings comes&rdquo; &ldquo;was rapidly caught by the people, who swelled the song like a grand jubilee chorus&rdquo; (p. 176).'), 'wilcox-william-hayden.jpg'))
A(ST('Not every church could raise a tune.', 'Salt Run, Ohio, a night meeting. A visiting preacher announced the hymn and asked some brother to &ldquo;set the tune.&rdquo; No one started. &ldquo;I hope some brother will raise the tune.&rdquo; All were silent.', 'Salt Run, Ohio'))
A(QK('&ldquo;The apostle James says; &lsquo;Is any merry, let him sing psalms; is any afflicted, let him pray.&rsquo; I think the people here must be afflicted&mdash;' + GOLDQ('let us pray!') + '&rdquo;',
     HAY + ', p. 368', 'All were silent', 'hay',
     'James 5:13. Hold the laugh. The problem that is coming: a church that cannot sing. OCR &ldquo;afdicted,&rdquo; &ldquo;pray 1.&rdquo;'))
A(PERSON('stone-painted-oval.png' if have('stone-painted-oval.png') else 'stone-painted-oval.jpg', 'Barton W. Stone', 'Editor, <i>Christian Messenger</i> &middot; 1828',
  'The same year, 1828, Stone read a report from England.', eyebrow='The same year'))
A(SIDE(QK('&ldquo;To us, backwoods-Americans, this conduct of those seceders appears [to] be the extreme of fo[lly], and it argues that they have a greater taste for music, than they have for religion.&rdquo;',
     'Barton W. Stone, editor &middot; <i>Christian Messenger</i>, vol. 3 (December 1828)', 'An English split over an organ', 'cm28',
     'The report: &ldquo;about 30,000 Methodists in England, withdrawing from that church and connexion, because the Conference disapproved of the introduction of instrumental music in the churches.&rdquo; (The Leeds organ case, 1827&ndash;28; Stone&rsquo;s report has the sides confused.) The page is damaged: brackets mark the missing letters. Dividing over an organ: Stone thought it folly. Instruments were not yet a question here.'), 'stone-1847-bg.jpg'))
A(PERSON('acold-engraving-oval.jpg', 'Alexander Campbell', '&ldquo;Who shall sing?&rdquo; &middot; 1844',
  'Campbell, sixteen years later, writing on psalmody.', eyebrow='Bethany, 1844'))
A(SIDE(QK('&ldquo;For my part, I vote that every Christian man, woman, and child&mdash;every professor that has one note of praise in his heart, one chord of music in his soul, should ' + GOLDQ('open his mouth') + ' and make a joyful noise unto the Rock of our Salvation.&rdquo;',
     'Alexander Campbell, &ldquo;Christian Psalmody&mdash;No. III,&rdquo; <i>Millennial Harbinger</i> (1844), p. 289', 'Who shall sing?', 'mh44',
     'Just before: &ldquo;Even the question &lsquo;Who shall sing?&rsquo; is not yet decided by myriads. Shall a choir only with organs, or the whole congregation sing, are questions in doubt with some.&rdquo; Man, woman, and child.'), 'acold-engraving-oval.jpg'))
A(SIDE(QK('&ldquo;&lsquo;Let my tongue cleave to the roof of my mouth, and my right hand forget its cunning,&rsquo; sooner than I acquire the habit of ' + GOLDQ('singing dumb') + ' while my brethren are in full chorus of praise to Him whom angels worship on their golden lyres.&rdquo;',
     'Alexander Campbell, <i>Millennial Harbinger</i> (1844), p. 289', 'Singing dumb', 'mh44',
     'Psalm 137:5&ndash;6, turned around. Then: &ldquo;But this is not my present theme.&rdquo; OCR &ldquo;thay.&rdquo;'), 'acold-engraving-oval.jpg'))
A(QK('&ldquo;Congregational singing, therefore, being a prime privilege of the church, nothing should be introduced into this part of the worship which will destroy or abridge this privilege.&rdquo;',
     'W. K. Pendleton, &ldquo;Pew-Renting and Organ-Music,&rdquo; <i>Millennial Harbinger</i> (1864), pp. 123&ndash;130', 'Side path &middot; Pendleton', 'mh64',
     'Campbell&rsquo;s son-in-law and co-editor. Also: &ldquo;Better the occasional discord of an untrained voice, and more acceptable to God, provided it bear the melody of a true and loving heart, than the sublimest swell of harmony ever uttered by the deep-throated organ.&rdquo; He quotes Chrysostom: &ldquo;instead of organs, we may use our own bodies to praise him withal.&rdquo; Pendleton liked the organ, but would rather lose it than the whole congregation&rsquo;s singing: the participation argument crossed the coming divide.'))

# ---------- V. THE PEOPLE WHO STOPPED SINGING ----------
A(SECT('Part V', 'The People Who Stopped Singing', 'Isaac Errett, 1820&ndash;1888', 'One life, from his mother to his hymn.'))
A(PERSON('errett-portrait.jpg', 'Isaac Errett', 'Preacher and editor &middot; 1820&ndash;1888',
  'Our second story. Son of Henry Errett, the New York Scotch Baptist who wrote the 1820 pamphlet on baptism Walter Scott went to see (Chapter 10). Pastor at Pittsburgh, Warren, Detroit; later editor of the <i>Christian Standard</i>. Everything here is from his biographer, J. S. Lamar (1893), an admirer.', eyebrow='Our second story'))
A(ST('His mother loved to sing.', 'Sophia Kemmish, New York, before 1811. Her stepfather, Sanders, &ldquo;belonged to the straitest sect, not of the Pharisees, but of the rigidly good.&rdquo; Lamar tells it as &ldquo;a pretty little story of love and religion,&rdquo; written long after.', 'New York, before 1811'))
A(QK('&ldquo;her heart was like a bird&rsquo;s, and she was full of fun and frolic and song; but there was no outlet for these.&rdquo;',
     LAM1 + ', p. 12', 'Sophia', 'lam1',
     '&ldquo;Not yet sixteen.&rdquo; &ldquo;All her natural inclinations were supposed to be of the wicked one, and they had to be suppressed.&rdquo; Every Sunday she sang the psalms, &ldquo;for she was fond of singing.&rdquo;'))
A(QK('&ldquo;A singing school was started in the neighborhood. All the young people were going. ' + GOLDQ('She longed to go.') + '&rdquo;',
     LAM1 + ', p. 13', 'A singing school', 'lam1',
     '&ldquo;It would give her a little freedom. She would be thrown with girls and boys of her own age, and she could sing to her heart&rsquo;s content.&rdquo; She was refused: &ldquo;she ought to have known that it was &lsquo;wrong to sing secular songs.&rsquo;&rdquo; A neighbor told her only sacred music was sung there; she asked again.', size='clamp(44px,9vmin,116px)', width='24ch'))
A(QK('&ldquo;But it was all in vain. She must know that it was &lsquo;wicked to use God&rsquo;s tunes for the purpose of worldly instruction.&rsquo;&rdquo;',
     LAM1 + ', p. 13', 'The second answer', 'lam1',
     'Lamar: &ldquo;I am not sure that Sophia was totally depraved, but I imagine that she began to think there was a good deal of total depravity in her immediate neighborhood!&rdquo; She married Henry Errett, June 12, 1811. Their son Isaac and his brothers &ldquo;were gifted in singing&rdquo; (p. 37). Hold this: the payoff is in 1870.'))
A(SIDE(ST('Pittsburgh, about 1840.<br>The old Thomas Campbell<br>' + G('rebuked the choir.'),
  'Errett&rsquo;s own recollection, printed by Lamar (vol. 2, pp. 25&ndash;26, note): &ldquo;In the beginning of my ministry the venerable Thomas Campbell came to Pittsburg and spent some three months with me.&rdquo; &ldquo;At that time &lsquo;the best singers,&rsquo; with a &lsquo;leader,&rsquo; sat together to lead the singing of the congregation, and had their &lsquo;note books&rsquo; with them.&rdquo; Campbell rebuked it from the pulpit &ldquo;owing to the &lsquo;constant tendency to forget the words and sentiments in the music.&rdquo;', 'Pittsburgh'), 'tcampbell-oval.png'))
A(SIDE(QK('&ldquo;He said that if a brother or sister found the tune pitched too high, why just pitch it a little lower. ' + GOLDQ('Let every one pitch it to suit himself.') + '&rdquo;',
     'Isaac Errett, recalling Thomas Campbell &middot; ' + LAM2 + ', p. 26, note', 'Thomas Campbell', 'lam2',
     'Next: &ldquo;He saw no necessity for one tune for the whole church, and he thought that every one could sing his own tune, altering the words to whatever sound would best express the worship of the heart. And he practiced what he taught.&rdquo; Errett&rsquo;s words; laugh with him.'), 'tcampbell-oval.png'))
A(BG(ST('Warren, Ohio, 1851.<br>' + G('Two song leaders.'),
  'Errett&rsquo;s first Sunday trials at Warren (Lamar vol. 1, pp. 128&ndash;130). &ldquo;It all originated with the singing, which at that day was not organized, but quite the reverse.&rdquo; One brother (Lamar calls him Jasper, &ldquo;inasmuch as his name was not Jasper&rdquo;) had led the singing for years, &ldquo;except when Bro. Bracewell (in like manner so called) could manage to &lsquo;chip&rsquo; in ahead.&rdquo; Behind: Warren in 1846 (Howe).', 'Warren'), 'bg-warren-1846.jpg', .3))
A(QK('&ldquo;The moment a hymn was announced, the rush for the &lsquo;go&rsquo; between these two racers became exciting.&rdquo;',
     LAM1 + ', p. 128', 'The race', 'lam1',
     '&ldquo;The ungodly looked on with delight; the preacher and the sober brethren and sisters, with anxiety and distress.&rdquo; &ldquo;Sometimes in his eagerness to get ahead, Bro. Jasper would pitch the tune so high that he could not sing it himself.&rdquo;'))
A(QK('&ldquo;But it was when they both happened to start together, and on different tunes, and each manfully holding out&mdash;faithful to the end&mdash;that ' + GOLDQ('the agony of the hearers was complete.') + '&rdquo;',
     LAM1 + ', p. 129', 'Two tunes at once', 'lam1',
     '&ldquo;Each had his backers.&rdquo; &ldquo;Sometimes, like colts at a fair, they would both fail to get off, and would have to come back to the line and start over again.&rdquo;'))
A(QK('&ldquo;a good sister, who was an excellent singer, took up the strain and led off in a clear, sweet confident voice&mdash;' + GOLDQ('and thereby gave both parties mortal offense!') + '&rdquo;',
     LAM1 + ', p. 129', 'A woman sang', 'lam1',
     'Next: &ldquo;The &lsquo;leaders&rsquo; closed their books with a bang, and refused to sing a note. It was manifestly wrong in her: &lsquo;Your women&rsquo; are to &lsquo;keep silence in the churches.&rsquo;&rdquo; Lamar is joking; Marlow, 160 years before, meant it.'))
A(QK('&ldquo;It created a stir. It was discussed from house to house. The &lsquo;leaders&rsquo; and their families were hurt; ' + GOLDQ('the rest of the members were glad.') + '&rdquo;',
     LAM1 + ', p. 129', 'What happened', 'lam1',
     'Then: &ldquo;the outcome of it all was the musical talent of the church was collected and organized, and in a very little while the singing became excellent and edifying, and both the church and the public were delighted.&rdquo; No instrument in sight: the fight was over who leads.'))
A(SIDE(QK('&ldquo;as singing is the only part of worship in which the great mass of Christians can personally participate; no choir singing or instrumental music should ever be allowed to interfere for a moment with this ' + GOLDQ('privilege and right of the saints.') + '&rdquo;',
     'Isaac Errett, &ldquo;Church Music,&rdquo; <i>Millennial Harbinger</i> (1861), p. 559', '1861', 'mh61',
     'Signed &ldquo;I. E.&rdquo; Read from the page scan (the OCR is badly damaged). Just before: the movement&rsquo;s &ldquo;sympathies are with the bewildered and sin-oppressed masses, and it wants &lsquo;music for the million.&rsquo;&rdquo; Next: &ldquo;The only way to put a stop to it, is to set to work diligently to train the churches in vocal music.&rdquo;'), 'errett-portrait.jpg'))
A(ST('In the 1860s, the instruments came.', 'First in the cities: Sixth Street, Cincinnati, by 1855; Midway, Kentucky, about 1859 (a melodeon; the stories of its removal are legend). The question had been argued in print from 1849&ndash;51. Lamar (vol. 2, p. 24): of the pioneer churches, &ldquo;Whether the singing, for example, was good or bad, it was all they wanted&rdquo;; their children came home from schools and parlors with pianos.', 'The 1860s'))
A(QK('&ldquo;Men boldly declared that rather than continue this wicked innovation, they would see the church ' + GOLDQ('shivered into a thousand splinters.') + '&rdquo;',
     LAM2 + ', p. 33', '1870', 'lam2',
     'Lamar describing the mood of 1870, not quoting any one man.'))
A(SIDE(QK('&ldquo;The singing has been resigned to the few; the masses, unwilling to learn a new style, have ' + GOLDQ('given themselves to silence') + '&rdquo;',
     E70 + ', pp. 35&ndash;36', 'Errett, 1870', 'lam2',
     'Errett, now editor of the <i>Christian Standard</i>. Just before: &ldquo;New books and new tunes have sealed the lips of many singers in churches where no instruments are used.&rdquo; His diagnosis: the problem under the organ fight was silence.'), 'errett-portrait.jpg'))
A(SIDE(QK('&ldquo;We can count by scores churches without instruments, in which ' + GOLDQ('not one in ten joins in the singing') + '&rdquo;',
     E70 + ', p. 36', 'Not one in ten', 'lam2',
     'Continues: &ldquo;and where choir singing has been resorted to as an absolute necessity.&rdquo; Also: &ldquo;We know one instance in which the leader whistled the tune through the first line, until the congregation could catch it&mdash;yet that church would have been alarmed out of measure at the thought of instrumental music!&rdquo; (p. 37). Back to Salt Run.'), 'errett-portrait.jpg'))
A(SIDE(QK('&ldquo;see to it that ' + GOLDQ('all who can sing are taught to sing') + '&rdquo;',
     E70 + ', p. 37', 'His remedy', 'lam2',
     'The payoff: the girl who was not allowed to go to the singing school; her son asks that everyone be taught. (Our framing; Lamar does not connect them.) The sentence: &ldquo;they must give considerable time, and labor, and money for the cultivation of vocal music in the churches, and see to it that all who can sing are taught to sing, and that the musical forces of the churches are effectively organized.&rdquo; Then: &ldquo;Give us, at whatever cost, good vocal music, and the demand for the organ will cease.&rdquo; On women, same article: &ldquo;Women are not allowed to do much but sing, in the church&rdquo; (the next lines are not quotable).', size='clamp(48px,10vmin,128px)', width='20ch'), 'errett-portrait.jpg'))
A(SIDE(QK('&ldquo;We shall advise our brethren everywhere, for the sake of peace&hellip; to discard the use of instruments in the churches. At the same time, we set ourselves most decidedly against all attempts to create division&rdquo;',
     'Isaac Errett, <i>Christian Standard</i> (1870) &middot; ' + LAM2 + ', pp. 40&ndash;41', 'For peace, against division', 'lam2',
     'Omitted after &ldquo;peace&rdquo;: &ldquo;and from a reverential regard to one of the noblest lessons of Christian brotherhood,&rdquo;. The sentence ends: &ldquo;on the ground of difference in regard to an expedient.&rdquo; Lamar: &ldquo;Hundreds of churches, in which even a small minority were conscientiously opposed to the organ, refrained from introducing it.&rdquo; The division came anyway (1906). The irony: Errett&rsquo;s <i>Standard</i> became the paper of the instrumental churches.'), 'errett-portrait.jpg'))
A(ST('And the a cappella churches did what he asked:<br>' + G('they taught everyone to sing.'),
  'The singing schools. Tillit S. Teddlie (1885&ndash;1987) taught his first singing school in 1903: six-hour sessions daily for two weeks; at Frederick, Oklahoma, he picked cotton by day and taught singing at night (secondhand: therestorationmovement.com). Richard Beck: &ldquo;To be raised in the Churches of Christ meant a capella singing, and growing up shape-note.&rdquo;', 'The singing schools'))
A(BG(CARD('Every farmer<br>' + G('could read four parts.'), 'Back to the quiz. The shape notes made it possible: four shapes, four syllables, so people who could not read music learned to sight-read harmony. Like the Sunday school and literacy (the teacher page): the church taught its people to read, and to sing, so that no one had to stand in for them.', 'The quiz, again'), 'shape-notes.jpg', .25))

# ---------- VI. WHAT IT MEANT ----------
IDEAS = [
    ('Christians have always fought about singing,<br>' + G('and always over whose voice.'),
     'Who may sing (Laodicea; Pius X and women). What and how (lining out; Watts; Rankin fencing the table). Whether to sing at all (Keach; Maze Pond). Then Warren&rsquo;s two leaders. Our fight over instruments is the latest chapter, not a strange one; and the founders cared most that everyone sang.'),
    ('Congregational singing is the priesthood of all believers,<br>' + G('embodied.'),
     'Keach: &ldquo;the whole Church is that spiritual Priesthood.&rdquo; Campbell 1830: the church rises from the table to sing &ldquo;And made us priests to God.&rdquo; Austintown: every member could &ldquo;see all the rest.&rdquo; No one sings for you.'),
    ('Everyone can be taught.<br>' + G('No one has to stand in for us.'),
     'Errett: &ldquo;see to it that all who can sing are taught to sing.&rdquo; The shape notes; the singing schools; the Sunday school. The church taught its people to read and to sing.'),
]
def IDEA(k):
    h, n = IDEAS[k - 1]
    return ('<section class="slide idea room"><div class=eyebrow>Idea %d of %d</div><h2 style="max-width:none">%s</h2><aside class=notes>%s</aside></section>' % (k, len(IDEAS), h, n))
A(SECT('Part VI', 'What It Meant', 'Whose voice &middot; Priesthood &middot; Taught to sing', 'Three ideas, one at a time; each ends in one of today&rsquo;s ideas.'))
A('<section class="slide room"><div class=eyebrow>Three ideas</div>'
  '<div class="litany ideasum" style="text-align:left;gap:1vmin;margin-top:2vmin">'
  + ''.join('<div class="no frag" style="font-size:clamp(28px,5vmin,62px)"><span style="color:var(--gold);display:inline-block;width:1.6em">%d.</span>%s</div>' % (n, h.replace('<br>', ' ')) for n, (h, _) in enumerate(IDEAS, 1))
  + '</div><aside class=notes>Three clicks. The map of what follows.</aside></section>')

A(SECT('What It Meant', 'Whose Voice', '', 'First: every fight was over the people&rsquo;s voice.'))
A(LIST('Whose voice?', 'Every fight', [
    '<b>Who may sing:</b> the clergy, the choir, or all?',
    '<b>What may be sung:</b> David only, or Christ by name?',
    '<b>How:</b> by the leader&rsquo;s line, or by note?',
    '<b>Whether:</b> a song, or silence?',
    '<b>Instruments:</b> the latest chapter.'],
  'Five clicks. Laodicea and Pius X; Watts and Rankin; lining out and Walter; Keach and Maze Pond; then the 1860s. Stone in 1828 thought dividing over an organ was folly. Errett in 1870 said the real danger was silence.', 'clamp(30px,5.6vmin,70px)', '2.2vmin'))
A(IDEA(1))

A(SECT('What It Meant', 'Priesthood', '', 'Second: why everyone sings.'))
A(QK('&ldquo;They then arose, and with one consent, sang&mdash;&lsquo;To him that lov&rsquo;d the sons of men, And wash&rsquo;d us in his blood; To royal honors rais&rsquo;d our heads, ' + GOLDQ('And made us priests to God.') + '&rsquo;&rdquo;',
     'Alexander Campbell, &ldquo;Breaking the Loaf,&rdquo; <i>Millennial Harbinger</i> Extra (1830), pp. 67&ndash;68', 'From the table, a song', 'mh30',
     'Campbell&rsquo;s description of a model church (from his &ldquo;Memorandum Book&rdquo;): the loaf passed &ldquo;from one to another, until they all partook of it,&rdquo; &ldquo;each one waiting upon his brother.&rdquo; Then they rose and sang. The table and the song meet in one scene. The hymn is usually attributed to Watts (unverified).'))
A(QK('&ldquo;Laus cantandi est ipse cantator.&rdquo; &middot; ' + GOLDQ('&ldquo;The singer himself is the praise of the song.&rdquo;'),
     'Augustine, Sermon 34.6 &middot; our translation', 'Augustine', 'none',
     'Latin checked at augustinus.it (database note 08): &ldquo;Cantate vocibus, cantate cordibus, cantate oribus, cantate moribus&hellip; Laus cantandi est ipse cantator. Laudes vultis dicere Deo? Vos estote quod dicatis.&rdquo; Ours: &ldquo;Sing with your voices, sing with your hearts, sing with your mouths, sing with your lives&hellip; You want to speak praises to God? Be what you say.&rdquo; The body is the instrument. Chrysostom, via Pendleton: &ldquo;instead of organs, we may use our own bodies.&rdquo;'))
A(QK('&ldquo;Musical instruments in the Liturgy are best understood as an extension of and support to the primary liturgical instrument, which is the ' + GOLDQ('human voice.') + '&rdquo;',
     'U.S. Conference of Catholic Bishops, <i>Sing to the Lord: Music in Divine Worship</i> (2007), &sect;86', 'A voice from beyond our walls', 'usccb',
     'A century after Pius X. Just before: &ldquo;Of all the sounds of which human beings, created in the image and likeness of God, are capable, voice is the most privileged and fundamental.&rdquo; (&sect;87 still gives the organ &ldquo;pride of place&rdquo;.) Learning from Christians beyond our walls is itself our tradition.'))
A(QK('&ldquo;When we sing congregationally, there is a togetherness there which helps us understand what it means to walk through this life together. ' + GOLDQ('We share the same breath, the same melody line, the same text.') + '&rdquo;',
     'Kristyn Getty, hymn writer (Northern Ireland and Nashville), Crossway podcast (2025)', 'And another', 'none',
     'Checked against the Crossway transcript, 2026-12-01 (database note 08). Next: &ldquo;It binds us together.&rdquo; Her book <i>Sing!</i> (2017): &ldquo;Your voice may not be of professional standard, but it is of confessional standard&rdquo; (secondhand).'))
A(ST('When people sing together,<br>' + G('their hearts speed up and slow down together.'),
  'Vickhoff and others, <i>Frontiers in Psychology</i> 4 (2013): 334: &ldquo;Unison singing of regular song structures makes the hearts of the singers accelerate and decelerate simultaneously.&rdquo; &ldquo;singers may change their egocentric perspective of the world to a we-perspective.&rdquo; Small study: fifteen eighteen-year-olds; the hymn was a Swedish &ldquo;Fairest Lord Jesus.&rdquo; A coda, not a proof.', 'One body'))
A(IDEA(2))

A(SECT('What It Meant', 'Taught to Sing', '', 'Third: no one has to stand in for us.'))
A(ST('Sophia could not go to the singing school.<br>' + G('Her son asked that everyone be taught.'),
  'The arc of one family (our framing). And the churches that kept singing a cappella built the schools: the shape notes, Teddlie, the song books. Like the Sunday school, which taught poor children to read the Bible for themselves.', 'One family'))
A(IDEA(3))

# ---------- CLOSE ----------
A('<section class="slide room"><div class=eyebrow>Today&rsquo;s ideas</div>'
  '<div class="litany ideasum" style="text-align:left;gap:1vmin;margin-top:2vmin">'
  + ''.join('<div class=no style="font-size:clamp(28px,5vmin,62px)"><span style="color:var(--gold);display:inline-block;width:1.6em">%d.</span>%s</div>' % (n, h.replace('<br>', ' ')) for n, (h, _) in enumerate(IDEAS, 1))
  + '</div><aside class=notes>All three together. Whose voice; the priesthood, embodied; everyone taught.</aside></section>')
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>Prompts: Who in your church does not sing, and why? Where do we still let a few stand in for the many? What would it take to teach everyone? What have we fought about in worship that, looking back, was really about whose voice counts?</aside>',
         w3b.pick('&#9670; for discussion', 0), flags=re.S).replace('&#9670; for discussion', '&#9670; for discussion &middot; Chapter 12', 1))
A(re.sub(r'<aside class=notes>.*?</aside>', '<aside class=notes>The site: stone-campbell.micahredding.com. Today&rsquo;s sources: Hayden, <i>Early History of the Disciples in the Western Reserve</i> (1875); Lamar, <i>Memoirs of Isaac Errett</i> (1893); Campbell and Pendleton, <i>Millennial Harbinger</i>; Stone, <i>Christian Messenger</i>; Keach, <i>The Breach Repaired</i> (1691); Davidson, <i>History of the Presbyterian Church in Kentucky</i> (1847); Watts&rsquo;s prefaces; the Westminster <i>Directory</i>; Pius X; the U.S. Catholic bishops (2007); Kristyn Getty.</aside>',
          w3b.pick('stone-campbell.micahredding.com'), flags=re.S).replace('<h2 class=url>stone-campbell.micahredding.com</h2>',
          '<h2 class=url style="letter-spacing:.02em"><span style="color:var(--gold)">stone-campbell</span><span style="color:#ede4d3;opacity:.75">.micahredding.com</span></h2>', 1))

# We sing: Errett's own hymn, written for the 1865 hymn book, to OLD HUNDREDTH (the Doxology tune; long metre, 8.8.8.8).
A(PERSON('errett-morning-hymn-facsimile.jpg', 'Let us sing', 'Isaac Errett, &ldquo;A Morning Hymn&rdquo; (1865) &middot; tune: Old Hundredth',
  'Errett chaired the committee for the movement&rsquo;s new hymn book (1864&ndash;65: Pendleton, W. T. Moore, T. M. Allen, A. S. Hayden), working for weeks at Bethany; Campbell gave his hymn-book copyright to the Missionary Society at Errett&rsquo;s proposal. Errett wrote this hymn &ldquo;expressly for this work&rdquo; (Lamar vol. 1, pp. 291&ndash;292), No. 1,180. Long metre: sing it to Old Hundredth, the Doxology tune. Picture: Lamar&rsquo;s facsimile of his manuscript, if present. Public domain.', eyebrow='We sing', h='70vh'))
VERSES = [
    ('I praise thy name, O God of Light,', 'For rest and safety through the night', 'Beneath thy wing securely kept,', 'I closed my eyes and sweetly slept'),
    ('Redeemed from weariness, I rise', 'To greet the light with cheerful eyes;', 'And with the birds, on joyful wing,', 'My soul would rise and gaily sing.'),
    ('I thank thee, Lord, for all thy care,', 'For all the blessings that I share&mdash;', 'Life, reason, health, and home, and friends,', 'And every gift thy goodness sends.'),
    ('O let me to thine altar bring', 'A pure and grateful offering;', 'And let my thanks as incense rise', 'In Christ, a pleasing sacrifice.'),
]
for i, v in enumerate(VERSES, 1):
    A(K('<section class="slide room"><div class=eyebrow>A Morning Hymn &middot; Isaac Errett &middot; Old Hundredth</div>'
        '<p class=bigquote style="font-size:clamp(40px,8vmin,104px);line-height:1.3;max-width:none;text-align:left"><span class=q>%s</span></p>'
        '<aside class=notes>Verse %d of %d (Errett&rsquo;s verses 1, 2, 3 and 6; Lamar vol. 1, p. 292). Old Hundredth. The full text has six verses; the fourth and fifth are left out to keep it short.</aside></section>'
        % (' <br>'.join(v), i, len(VERSES)), 'lam1'))
A(BLACK)
