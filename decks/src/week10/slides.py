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
            '<h2 style="max-width:none;font-size:clamp(48px,10vmin,128px)">This cannot be:</h2>'
            '<div class=litany style="text-align:left;gap:2.4vmin;max-width:88vw;margin-top:3vmin">%s</div>'
            '<aside class=notes>%s</aside></section>' % (rows, note))

S = []
A = S.append
def HIDE(slide): pass

# ---------- OPENING ----------
A(w3b.S[0])   # the class title

# Quiz (Micah, 2026-12-04): "Which image depicts baptism?" Three images, which Micah will supply.
# Drop them in decks/src/week9/images/ as quiz-baptism-a.jpg, -b.jpg, -c.jpg (or .png/.webp); empty slots show a dashed frame.
def _quiz_img(letter):
    for ext in ('jpg', 'png', 'webp'):
        n = 'quiz-baptism-%s.%s' % (letter, ext)
        if w9.have(n):
            return '<img src="%s" alt="" style="max-height:52vh;max-width:28vw;height:auto;border:1px solid rgba(201,162,74,.55)">' % w9.b64(n)
    return '<div style="width:26vw;height:44vh;border:2px dashed rgba(201,162,74,.5);display:flex;align-items:center;justify-content:center;color:rgba(201,162,74,.6);font-size:clamp(18px,2.6vmin,32px)">image to come</div>'
A('<section class="slide"><div class=eyebrow>Quiz</div>'
  '<h2 style="max-width:none;font-size:clamp(40px,7.4vmin,94px)">Which image depicts baptism?</h2>'
  '<div style="display:flex;gap:3vw;justify-content:center;align-items:flex-end;margin-top:4vmin">'
  + ''.join('<div style="display:flex;flex-direction:column;align-items:center;gap:1.6vmin">%s'
            '<span style="color:var(--gold);font-size:clamp(34px,6vmin,76px)">%s.</span></div>' % (_quiz_img(l.lower()), l) for l in 'ABC') +
  '</div><aside class=notes>Quiz (Micah, 2026-12-04). Three images, which Micah supplies. [Answer and what each shows: to come with the images.]</aside></section>')

A(CARD('Last week: the Story<br>' + G('does the work.'),
  'Recap of Chapter 9, &ldquo;The Tale of a Young Universalist.&rdquo; Windham, Ohio, 1828: Aylett Raines came to heckle Walter Scott and could not. Scott read whole chapters as one story, night after night, and the story did the work. When some wanted the Universalist expelled at Warren, Thomas Campbell would sooner put his right arm in the fire; the assembly said no law of Christ condemned him. This morning: the same Scott, the same Reserve, the same year. What Scott offered at the end of the story: baptism, that same hour.', 'Recap'))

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
A(QK('&ldquo;that elect infants, dying in infancy, will be &hellip; saved&mdash;while non-elect infants will be left to perish in their corruption entailed upon them, and in the guilt imputed to them.&rdquo;',
     WIL + ', p. 90', 'What he had preached', 'wil',
     'Williams&rsquo;s summary of the Calvinism Smith preached as a young Baptist (not the Confession&rsquo;s own words). Williams goes on: &ldquo;This last doctrine he did not, it is true, love to preach; but neither did he, at that time, venture to call it in question.&rdquo; Now it was his own children.'))
A(QK('&ldquo;Some of the more amiable, though less orthodox, ministers, ventured to speak a word in behalf of the little ones, causing much dissatisfaction by their presumptuous charity.&rdquo;',
     WIL + ', p. 128', 'Kentucky Baptists, c. 1805', 'wil',
     'Williams: &ldquo;the doctrine of infant corruption, and infant damnation, was often discussed.&rdquo; The Bald Eagle church asked the North District Association: &ldquo;What shall be done with preachers that thus propagate infant purity?&rdquo; The answer pointed to the rule just used to silence David Barrow for preaching against slavery: such ministers might be suspended. Hope for a dead child was a disciplinary offense.'))
A(QK('&ldquo;If I tell her that our babies are glorified, the thought that possibly they were of the non-elect will only aggravate her woe.&rdquo;',
     WIL + ', p. 103', 'What he could not say', 'wil',
     'His thoughts as Williams gives them. In his theology a dying child&rsquo;s fate lay in God&rsquo;s secret decree; baptism had nothing to do with it (he was a Baptist; they did not baptize infants). He had no word of comfort to give.', size='clamp(30px,6vmin,76px)'))

# ---------- II. THE YOUNG MAN WHO WAITED ----------
A(PORTRAIT('smith-sartain-1870.jpg', '&ldquo;Raccoon&rdquo; John Smith', 'Baptist preacher<br>Kentucky and Alabama &middot; 1784&ndash;1868',
  'Our first story. Born 1784 on the Tennessee frontier, raised a Baptist under the Philadelphia Confession, and a Baptist preacher. In 1815 he is thirty, with a young family, in a new cabin near Huntsville, Alabama. Sartain&rsquo;s engraving (1870) shows him old. How he got the name is a side path, coming up.', eyebrow='Our first story', h='60vh'))
A(PORTRAIT('smith-sartain-1870.jpg', 'John Smith', 'Stockton&rsquo;s Valley, Kentucky<br>1804 &middot; nineteen years old',
  'Born 1784 on the Tennessee frontier; raised a Baptist under the Philadelphia Confession. The portrait is the old man (Sartain&rsquo;s engraving, 1870): imagine him at nineteen.', eyebrow='The young man who waited'))
A(QK('&ldquo;the fact would be made known to him by an audible voice&mdash;a significant vision&mdash;a well-defined feeling or mental change&rdquo;',
     WIL + ', p. 59', 'What he waited for', 'wil',
     'The sign that God had forgiven him: &ldquo;should it ever please God to grant it, he was persuaded that the fact would be made known to him by&hellip;&rdquo; He believed faith itself was &ldquo;the gift of God, which the sinner could neither reject nor accept at will.&rdquo; So he could only wait.'))
A(QK('&ldquo;His doubts returned, his conscience took up its burden again, and his dream of heaven was over.&rdquo;',
     WIL + ', p. 62', 'The next morning', 'wil',
     'One dawn in the thicket, exhausted, he felt peace: &ldquo;he seemed to pass in a moment from &lsquo;death unto life.&rsquo;&rdquo; His brother William: &ldquo;You are converted, John&hellip; you are converted at last!&rdquo; But after he had slept, the feeling was gone. He begged his brother to tell no one: &ldquo;it was all a delusion, a lie.&rdquo; (pp. 60&ndash;62)'))
A(TALK('Clear Fork church &middot; 1804', [
    ('The elder', '&ldquo;Do you begin, my brother, where the Lord began with you.&rdquo;', 'wil'),
    ('An old man', '&ldquo;One morning, I went out into my woods to pray, and I saw the devil!&rdquo;', 'wil'),
    ('An old brother', '&ldquo;And how did he look?&rdquo;', 'wil'),
    ('The old man', '&ldquo;He was about the size of a yearlin&rsquo;.&rdquo;', 'wil')],
  'Four clicks. Williams pp. 63&ndash;64. His brother urged him to go before the church: they could give him &ldquo;the assurance which he could not obtain from his feelings.&rdquo; First he went to listen, standing outside the log meetinghouse and watching through a crack between the logs, to learn what an accepted experience sounded like. (&ldquo;Of&rdquo;: the scan reads &ldquo;af.&rdquo;) The man went on: the next day the devil was gone, &ldquo;Then I was happy, for I knew that the Lord had saved me.&rdquo;'))
A(QK('&ldquo;Young Smith turned away from the house with sorrow and disgust.&rdquo;',
     WIL + ', p. 64', 'Outside, at the crack in the logs', 'wil',
     'He prayed &ldquo;to keep his poor heart from error.&rdquo; In the end, on December 26, he told his own experience to the church; every hand was raised, and he was baptized the next day (p. 64).'))
A(QK('&ldquo;The thought that he was, perhaps, one of the reprobate, would sometimes paralyze his heart like a touch of death.&rdquo;',
     WIL + ', p. 62', 'Ten months', 'wil',
     'The reprobate: the non-elect, passed over by God&rsquo;s decree. He was willing; the question was whether God was.'))
A(TALK('His mother', [('His mother', '&ldquo;you must wait the Lord&rsquo;s time.&rdquo;', 'wil'),
                      ('John', '&ldquo;I do n&rsquo;t believe that the Lord&rsquo;s time will ever come; I shall die and be lost forever!&rdquo;', 'wil')],
  'Two clicks. Williams p. 62.'))
A(QK('&ldquo;for Mrs. Smith had a sweet voice, and sang, with pathos, all the melodies of the Church.&rdquo;',
     WIL + ', p. 100', 'January 7, 1815', 'wil',
     'Why the neighbor sent for her. Let the room picture it: a young mother singing hymns at a deathbed.'))
A(QK('&ldquo;in the very bed where, at twilight, they had fallen asleep in each other&rsquo;s arms&rdquo;',
     WIL + ', p. 101', 'Eli and Elvira', 'wil',
     'The cabin burned in the night. Neighbors gathered the children&rsquo;s bones into a handkerchief.'))
A(QK('&ldquo;He tried to say something to her; but the thought of reprobation choked him.&rdquo;',
     WIL + ', p. 103', 'Anna', 'wil',
     'She asked him: &ldquo;Can you ever forgive me&hellip; for leaving home as I did last night?&rdquo;'))
A(QK('&ldquo;A mother&rsquo;s heart had already predestined her children to glory&rdquo;',
     WIL + ', p. 104', 'Williams', 'wil',
     'Williams: &ldquo;That phantom was born of his own theology.&rdquo; Anna never had the fear; it was his.'))
A(QK('&ldquo;the good woman sickened and died, and they buried her by the ashes of her children.&rdquo;',
     WIL + ', p. 105', 'That year', 'wil',
     '&ldquo;the pale, melancholy face of that wife never brightened again.&rdquo; Then Smith caught the &ldquo;cold plague&rdquo; and prayed to die; neighbors took his two surviving children.'))
A(QK('&ldquo;the heart of the father could not accept the doctrine of Infant Damnation. &lsquo;My children are happy, for they were innocent&rsquo;&rdquo;',
     WIL + ', p. 110', 'On the road back to Kentucky', 'wil',
     'The first thread he pulled. Williams: Smith knew Calvinism was &ldquo;a logically constructed body of Divinity, and the unsoundness of any one tenet must compromise the whole system&rdquo; (p. 135). It took seven more years.'))
A(QK('&ldquo;I am John Smith, from Stockton&rsquo;s Valley. In more recent years, I have lived in Wayne, among the rocks and hills of the Cumberland. Down there, saltpeter caves abound, and raccoons make their homes.&rdquo;',
     WIL + ', p. 115', 'Side path &middot; how he got the name', 'wil',
     'Side path. Crab Orchard, Kentucky, 1815, at the Tate&rsquo;s Creek Association: he arrived ragged, his white cravat buried with his wife; a young minister asked, &ldquo;Why does that dirty fellow follow us?&rdquo; This was his introduction. The name stuck.'))
A(CANNOT(1, 'Say it plainly: that a child who dies might be damned. Our people said, this cannot be. The list comes at the end of Part III, the mournersThe list comes at the end of Part II, with the second thingrsquo; bench, with the second thing. (Micah&rsquo;s frame; no quotation marks.)'))

# ---------- IV. NOT ONLY SMITH ----------
A(PORTRAIT('james-b-finley-portrait.png', 'James B. Finley', 'A Presbyterian boy in Kentucky, later a Methodist preacher',
  'Finley (1781&ndash;1856): the young skeptic in the crowd at Cane Ridge (Chapter 1). Raised Presbyterian; found release among the Methodists. Engraved portrait (public domain).', eyebrow='Side path &middot; a Presbyterian boy', h='60vh'))
A(QK('&ldquo;If I am one of the elect, I will be saved in God&rsquo;s good time; and if I am one of the non-elect, praying will do me no good, as Christ did not die for them.&rdquo;',
     'James B. Finley, as a boy, to his father &middot; <i>Autobiography of Rev. James B. Finley</i> (1855), p. 162', 'Finley, as a boy', 'fin',
     'His father asked why he did not pray. A catechism child&rsquo;s logic. Finley: &ldquo;This doctrine had well nigh ruined me.&rdquo; He later found release among the Methodists and became one of their great preachers.'))
A(PORTRAIT('david-purviance-rev.png', 'David Purviance', 'Cane Ridge, Kentucky &middot; 1792 &middot; about twenty-five',
  'Purviance (1766&ndash;1847): elder at Cane Ridge, one of Stone&rsquo;s Springfield Presbytery, a signer of the Last Will (Chapter 4). The portrait, captioned &ldquo;Rev. David Purviance,&rdquo; shows the old man (supplied by Micah; source not recorded).', eyebrow='A young man', h='64vh'))
A(QK('&ldquo;The salvation of the non-elect must remain as it ever was, an impossibility.&rdquo;',
     'The book he was handed, as Purviance quotes it &middot; Levi Purviance, <i>Biography of Elder David Purviance</i> (1848), p. 138', 'What he read', 'pur',
     'Troubled by election, he asked a friend, Samuel Wilson, who handed him a book he thought would help. Purviance took it home and began reading &ldquo;with eager hope of relief.&rdquo; The writer, unnamed, showed &ldquo;the stability and certainty of every thing contained in the covenant of redemption,&rdquo; and then added this. Let it sit; the next slide is what he did.'))
A(QK('<span style="font-style:italic;color:var(--gold)">&ldquo;I dashed the book across the room and never opened it again.&rdquo;</span>',
     'David Purviance, recalling 1792 &middot; Levi Purviance, <i>Biography of Elder David Purviance</i> (1848), p. 138', 'Cane Ridge, 1792', 'pur',
     'He had just read: &ldquo;The salvation of the non-elect must remain as it ever was, an impossibility.&rdquo; Earlier: &ldquo;The thought that God was hard, wounded my conscience and increased my distress.&rdquo; Purviance became one of Stone&rsquo;s Springfield Presbytery, and signed the Last Will (Chapter 4).'))

# ---------- V. THE SECOND: WAITING ----------
A(LIST('The standard practice', 'How the mourners&rsquo; bench worked', [
    'At a revival, those under conviction were called to the front: the &ldquo;mourners.&rdquo;',
    'They sat on a bench before the preacher, and the church prayed over them.',
    'They waited for a feeling: the sign that God had pardoned them.',
    'Among Baptists, they then told that experience to the church, and the church voted.',
    'Only then: baptism, membership, the Lord&rsquo;s table.'],
  'One click each. The Presbyterians called it the anxious seat, the Methodists the mourners&rsquo; bench; Baptists added the vote. The feeling might come in an hour, or after years; some never had it. Until it came, they waited. (Next: Stone, describing it as &ldquo;the custom of the times.&rdquo;)', 'clamp(26px,4.4vmin,56px)', '2vmin'))
A(QK('&ldquo;Mourners were invited every day to collect before the stand, in order for prayers, (this being the custom of the times.) The brethren were praying daily for the same people, and none seemed to be comforted.&rdquo;',
     'Barton W. Stone &middot; <i>The Biography of Eld. Barton Warren Stone</i> (1847), p. 61', 'Stone, at Concord &middot; c. 1807', 'sto',
     'A great meeting at Concord, Kentucky, a few years after Cane Ridge. The stand: the preachers&rsquo; platform. Stone goes on: &ldquo;I was considering in my mind, what could be the cause.&rdquo; Peter&rsquo;s words at Pentecost came to him, and he urged the mourners to be baptized. &ldquo;Into the spirit of the doctrine I was never fully led&rdquo; until Campbell revived it years later. We meet Stone at the bench again in a few slides.'))
A(CARD('Many people wanted to come,<br>but the church ' + G('turned them away.'), 'The second thing. The seekers: willing to come, and kept waiting.', 'The mourners'))
A(QK('&ldquo;the Anxious Seat of the Presbyterians, the Mourning Bench of the Methodists and the Experience of the Baptists had usurped the place of christian Baptism&rdquo;',
     'Walter Scott, <i>The Evangelist</i>, June 1841', 'Three seats', 'ev41',
     'Three churches, three waiting places. Presbyterians baptized infants, but conversion came later and opened the Lord&rsquo;s Supper (the token, Chapter 1). Methodists held God willing, but the assurance had to be felt. Baptists voted on your experience before the water. In all three, baptism did not settle it; a feeling did.'))
A(LIST('Side path &middot; who was waiting, and where', 'Three doors', [
    '<b>Presbyterian:</b> baptized as an infant; waiting for conversion, and the Lord&rsquo;s table',
    '<b>Methodist:</b> God is willing; waiting to <i>feel</i> it',
    '<b>Baptist:</b> waiting for an experience the church would approve, and the water'],
  'Side path. Two problems: the decree (God might not want you) and the feeling (you cannot know until you feel it). Scott&rsquo;s gospel met both.'))
A(QK('&ldquo;willing to be saved, yet seeking God&rsquo;s favor in vain for thirteen long years. Was Wesley insincere or God unwilling to save?&rdquo;',
     BAX + ', p. 123', 'Side path &middot; Wesley&rsquo;s thirteen years', 'bax',
     'Side path. Baxter uses John Wesley before Aldersgate (1738): Peter B&ouml;hler told him pardon is given &ldquo;the moment he trusts in Christ&rdquo;; Wesley: &ldquo;Impossible!&rdquo; Baxter&rsquo;s answer: &ldquo;Neither.&rdquo; Not a villain; a seeker the system failed.'))
A(QK('&ldquo;he was willing and anxious to be saved, but, according to the doctrine, the Lord was not&rdquo;',
     BAX + ', p. 93', 'Three brothers, Ohio', 'bax',
     'One brother sought for years, told to wait &ldquo;for God&rsquo;s good time and way.&rdquo; A second &ldquo;saw a coffin passing through the air.&rdquo; The third quietly read the Bible. &ldquo;The wonderful experience, however, was generally regarded as the best.&rdquo;', size='clamp(34px,7vmin,88px)'))
A(LIST('How long?', 'Waiting', [
    '<b>John Smith:</b> ten months',
    '<b>R. L. Coleman:</b> three years at the mourners&rsquo; bench',
    '<b>John Applegate:</b> six years',
    '<b>Isaac Reneau:</b> eleven years',
    '<b>An elder&rsquo;s brother, Grassy Lick:</b> twenty-six years'],
  'One click each. Coleman: Richardson, <i>Memoirs</i> II pp. 314&ndash;316. Applegate: Hayden pp. 276&ndash;278 (&ldquo;I can do nothing but wait; if I am to be lost, I can but fulfill my destined doom&rdquo;). Reneau: Williams p. 409 (&ldquo;had at last begun to despair&rdquo;). The elder&rsquo;s brother: next slide.'))
A(QK('&ldquo;a believer in the Lord Jesus Christ for more than twenty-six years; but, because he could not tell what we have always been in the habit of calling a Christian experience, he has been kept out of the fold of God ever since&rdquo;',
     'An elder at Grassy Lick, Kentucky, of his brother, April 19, 1828 &middot; ' + WIL + ', p. 211', 'Twenty-six years', 'wil',
     'The writer: James Mason, an elder of the church at Grassy Lick, Kentucky, in a letter about Smith&rsquo;s preaching (no known relation to Colonel Mason of Slate Creek, later). His brother is not named. A believer, not a doubter, kept out because he could not tell a story the church would accept. Unaware he was a believer &ldquo;till he heard Brother Smith proclaiming the Ancient Gospel&rdquo;; a few days ago &ldquo;he then went down into the water,&rdquo; and is &ldquo;as happy a man as can be found.&rdquo;'))
A(QK('&ldquo;She stands as a criminal at the bar in the presence of her judges, who at the end of her confession will pass the verdict of Guilty or Not Guilty.&rdquo;',
     'A Baptist correspondent &middot; ' + CB, 'Side path &middot; the trial of experience', 'cb4',
     'Side path. The same letter: &ldquo;But how much more severe is the trial for the young, the poor, the ignorant.&rdquo; Campbell replied in the same issue: &ldquo;we have no right, no law, nor precedent for putting off an applicant for one single day.&rdquo; (We come back to that line.)'))
A(QK('&ldquo;We all know that God is willing to pardon them, and certainly they are anxious to receive it.&rdquo;',
     'Barton Stone at Millersburg, Kentucky, c. 1821, as Samuel Rogers recalled it &middot; <i>Autobiography of Elder Samuel Rogers</i> (1880), p. 55', 'Stone, at the mourners&rsquo; bench', 'rog',
     'His own revival&rsquo;s mourners &ldquo;refused to be comforted.&rdquo; Stone urged them to be baptized. Rogers thought &ldquo;our dear old brother was beside himself,&rdquo; and Stone dropped it. The habit outlived the doctrine: Gen. Samuel Williams told Smith, &ldquo;though we now reject it as absurd, we still strangely act under its influence&rdquo; (Williams p. 201).'))
A(CANNOT(2, 'The list: two clicks, one per item. The first we met in Part I; the second is Parts II and III. Same root: a hidden decree, or a feeling, that no one could read. Next: how Smith and Scott each found the way out.'))

# ---------- VI. SMITH'S TURN ----------
A(QK('&ldquo;Brethren,&rdquo; said he, &ldquo;something is wrong&mdash;I am in the dark&mdash;we are all in the dark; but how to lead you to the light, or to find the way myself, before God, I know not.&rdquo;',
     WIL + ', p. 146', 'Spencer&rsquo;s Creek &middot; March 1822', 'wil',
     'Mid-sermon he saw it: if the elect don&rsquo;t believe, his preaching is false; if the non-elect believe, their faith is false. He could no longer honestly say &ldquo;come.&rdquo; He sat down. &ldquo;The song hardly arose from the lips of the congregation.&rdquo;'))
A(QK('&ldquo;he pledged himself, both to heaven and to her, that he would take God&rsquo;s Word as his only oracle&rdquo;',
     WIL + ', p. 146', 'At home, with Nancy', 'wil',
     'Her: Nancy Hurt, his second wife. He read by candle through the nights and concluded Calvinism rested on the notion &ldquo;that moral death destroys man&rsquo;s free agency.&rdquo; If a sinner can believe, there is nothing to wait for. Then the <i>Christian Baptist</i>, and Campbell at Flemingsburg, 1824.'))
A(QK('&ldquo;Brethren, with the Bible in my hand, if I were to die for it, I do not know what other question to ask him!&rdquo;',
     WIL + ', p. 194', 'Jacob Coons &middot; October 1825', 'wil',
     'Smith told Coons to &ldquo;go on in his own way, and say to the church whatever he pleased.&rdquo; Coons &ldquo;had seen no strange sights and had heard no strange sounds&rdquo;; he believed Jesus was the Christ and wished to obey him. The first free confession. But elsewhere Smith went along with the custom for three more years.'))
A(CARD('She laid the baby under the elder bushes<br>' + G('and weeded the corn alone.'),
  'Williams pp. 239&ndash;240. Another time her grain stood ripe with no reapers; she woke one moonlit night to find the field reaped and every sheaf shocked: young converts had come by night to do it. The cost of the work was paid at home.', 'Side path &middot; Nancy'))
A(QK('&ldquo;the torches and lanterns of the multitudes flared on the ghostly sycamores&rdquo;',
     WIL + ', p. 200', 'Night baptisms &middot; 1828', 'wil',
     '&ldquo;he did not think it right to postpone obedience.&rdquo; People were baptized the night they believed. Hold this picture: it is the first idea.'))
A(TALK('Slate Creek &middot; spring 1828', [
    ('Colonel Mason', '&ldquo;Mr. Smith, it is my wish to be a Christian, and I now present myself for that purpose.&rdquo;', 'wil'),
    ('Colonel Mason', '&ldquo;I believe, with all my heart, that Jesus is the Christ, the Son of God; and upon this simple declaration I wish to be immersed.&rdquo;', 'wil')],
  'Two clicks. Williams p. 218. Colonel John T. Mason, lawyer, father of a governor of Michigan. Two or three before him had told their experiences, as usual. Between his two lines: &ldquo;I could tell you much concerning the workings of my mind&hellip; but I do not believe that such a statement is divinely required as a condition of baptism.&rdquo; The layman went first.'))
A(QK('&ldquo;I thank you for this, Colonel Mason. I have long been convinced that there is nothing in the Book that requires a sinner to tell all the workings of his guilty conscience, before he can lawfully be baptized.&rdquo;',
     WIL + ', p. 218', 'Smith', 'wil',
     'He had long been convinced. It took a convert to make him act. Then he urged the crowd &ldquo;to wait no longer for miraculous visions or changes.&rdquo; A dozen or more were immersed in Slate Creek. &ldquo;From that day Smith never received an experience again&rdquo; (p. 219).'))
A(WITHBG(QK('&ldquo;he organized a church of one hundred members, and called it Liberty.&rdquo;',
     WIL + ', p. 219', 'On the banks of the Slate', 'wil',
     'The whole sentence: &ldquo;On the banks of the Slate, where he had liberated himself and so many of his brethren from the thraldom of an unauthorized custom, he organized a church of one hundred members, and called it Liberty.&rdquo; Today&rsquo;s title.', size='clamp(40px,8.4vmin,104px)'), 'bg-baptism.jpg', .32))

# ---------- VII. WALTER SCOTT ----------
A(PORTRAIT('walter-scott-oval.png', 'Walter Scott', 'Edinburgh-educated schoolmaster<br>Pittsburgh &middot; 1819',
  'Meanwhile, two hundred miles north. Scott (1796&ndash;1861), raised Presbyterian, came to America in 1818 and walked west. Engraving from Baxter (1874).', eyebrow='Meanwhile, on the Western Reserve', frame=False))
A(QK('&ldquo;a matter that no more admitted of a proxy than faith, repentance, or any other act of obedience&rdquo;',
     BAX + ', p. 38', 'Pittsburgh, 1819', 'bax',
     'Baxter on what Scott found, studying with George Forrester: baptism is &ldquo;a personal, and not a relative duty.&rdquo; His infant sprinkling had been done to him; &ldquo;he had not obeyed the command, &lsquo;be baptized.&rsquo;&rdquo; Forrester immersed him. Then a pamphlet from New York on baptism for remission, a truth its own authors did not practice.'))
A(CARD('Fifteen churches.<br>' + G('Thirty-four baptisms.'),
  'The Mahoning Baptist Association, eastern Ohio, 1827 (Baxter p. 89). In August it chose Scott, not even a member, as its evangelist. He left home &ldquo;dropping the bitterest tears he ever shed over his infant household&rdquo; (p. 102).', 'August 1827'))
A(LIST('Side path &middot; the five fingers', 'The order, as Scott found it', ['Faith', 'Repentance', 'Baptism', 'Remission of sins', 'The Holy Spirit', 'Eternal life'],
  'Side path. One click each. Autumn 1827. Hayden pp. 70&ndash;71: &ldquo;Scott was transported with the discovery.&rdquo; Worked out with local preachers (Bentley, Osborne): &ldquo;impossible to tell, whether Mr. Scott was leading them, or they him.&rdquo; He taught it to children on the five fingers of the left hand, &ldquo;so plain, that little boys could carry it home&rdquo; (Hayden p. 143).', size='clamp(30px,5.6vmin,70px)', gap='1vmin'))
A(QK('&ldquo;No one, however, came. The effort was a failure.&rdquo;',
     RICH + ', p. 209', 'The first attempt', 'rich2',
     'They were &ldquo;filled with amazement that any one should thus propose to dispense with all the usual processes to which &lsquo;mourners&rsquo; and penitents were subjected.&rdquo; Hayden: &ldquo;He felt the discouragement, and went on his knees to Jesus&rdquo; (p. 72).', size='clamp(44px,9vmin,112px)'))
A(QK('&ldquo;that at any hour when a sinner yields and obeys the Lord Jesus, that same hour will the Lord receive him into favor and forgive his sins&rdquo;',
     HAY + ', p. 74', 'New Lisbon, Ohio &middot; November 18, 1827', 'hay',
     'Hayden&rsquo;s statement of what Scott preached, from Matthew 16:16 and Acts 2:38. &ldquo;the promise of the gospel is his evidence and assurance of this salvation.&rdquo; Not a feeling: a promise.'))
A(TALK('William Amend', [
    ('Scott', '&ldquo;Is there any man present who will take God at his word, and be baptized for remission of sins?&rdquo;', 'bax'),
    ('Amend', '&ldquo;Glory to God! I have found the man whom I have long sought for.&rdquo;', 'bax')],
  'Two clicks. Amend&rsquo;s letter, 1833, in Baxter pp. 111&ndash;113. A Presbyterian, he had read Acts 2 and waited for a preacher who would say it; his wife had told him, &ldquo;William, you will never find any one that will agree with you on that subject&rdquo; (Hayden p. 75). He came in fifteen minutes before the end. Scott: &ldquo;Who is this man?&rdquo; &ldquo;The confusion of all, the preacher not excepted, was indescribable.&rdquo;'))
A(PORTRAIT('wilcox-adamson-bentley.jpg', 'Adamson Bentley', 'Baptist preacher at Warren, Ohio',
  'He had first ordered the meetinghouse kept shut against Scott. Then twenty-nine were baptized in eight days. Drawing from Wilcox (1918).', eyebrow='Warren &middot; winter 1827&ndash;28', h='60vh'))
A(PORTRAIT('wilcox-adamson-bentley.jpg', 'Adamson Bentley', 'Baptist preacher at Warren, Ohio',
  'A Baptist father on the Western Reserve, a Calvinist of the Philadelphia Confession, his &ldquo;feelings and practice thus often getting the better of his theology&rdquo; (Baxter p. 136). We meet him again in Part V, Welcome. Drawing from Wilcox (1918).', eyebrow='A father in Ohio', h='60vh'))
A(QK('&ldquo;to take my little children on my knee, and to look upon them as they played in harmless innocence about me, and wonder which of them was to be finally and forever lost!&rdquo;',
     'Adamson Bentley, as Baxter gives it &middot; ' + BAX + ', p. 137', 'Adamson Bentley, before', 'bax',
     'Baptist preacher at Warren, Ohio, remembering his Calvinist years: &ldquo;I used,&rdquo; said he, &ldquo;to take&hellip;&rdquo; He goes on: &ldquo;It can not be that God has been so good to me as to elect all my children&hellip; Some of these little ones are, then, of the non-elect.&rdquo;'))
A(QK('&ldquo;if I only knew which of my children were to dwell in everlasting burnings, Oh how kind and tender would I be to them, knowing that all the comfort they would ever experience would be here in this world!&rdquo;',
     'Adamson Bentley, as Baxter gives it &middot; ' + BAX + ', p. 137', 'Which of my children', 'bax',
     'The same speech, the next breath. Baxter: &ldquo;his paternal heart swelling with unutterable emotions.&rdquo; His release comes in Part V, Welcome, in the same speech: &ldquo;But now I see the gospel admits all to salvation!&rdquo;'))
A(QK('&ldquo;But now I see the gospel admits all to salvation! Now I can have hope of every one for eternal happiness!&rdquo;',
     'Adamson Bentley &middot; ' + BAX + ', p. 137', 'Bentley, after', 'bax', 'Release. The same father as in the first section.'))
A(QK('&ldquo;if the Lord, as they believed, had received them, why should the church reject whom he had accepted?&rdquo;',
     BAX + ', p. 162', 'Sharon, Ohio &middot; 1828', 'bax',
     'The Baptists refused Scott&rsquo;s converts: &ldquo;they had given in no experience.&rdquo; Thomas Campbell pleaded for three weeks.'))
A(QK('&ldquo;Brethren, I can not accept your offer; if you reject my brethren I must go with them, for they are better men than I am.&rdquo;',
     'Old John McCleary &middot; ' + BAX + ', p. 164', 'Sharon', 'bax',
     'Offered membership himself. Afterward, over the door: &ldquo;Let no Campbellite put his foot over this threshhold!&rdquo; The excluded met in a barn.'))
A(QK('&ldquo;Why have I been waiting so long? why has no one ever told me that before?&rdquo;',
     'A. S. Hayden, age fourteen, Austintown, March 1828 &middot; ' + HAY + ', p. 130', 'A boy hears Scott', 'hay',
     'Scott had preached that &ldquo;all things are now ready, and had been ready for eighteen hundred years.&rdquo; The boy grew up to write the history we are reading.', size='clamp(36px,7.4vmin,92px)'))
A(QK('&ldquo;Not far from one thousand new converts had been made&rdquo;',
     BAX + ', p. 188', 'Warren &middot; August 1828', 'bax',
     'More than the Association&rsquo;s whole membership at the start of the year. &ldquo;Nearly every convert became a preacher either in public or private&rdquo; (p. 183). Night baptisms &ldquo;by the blaze of torches or the moon&rsquo;s pale beams&rdquo; (p. 182).'))

# ---------- VIII. THE IDEA ----------
A(QK('&ldquo;as certain as I am that Jesus is the Messiah, so certain am I that all my former sins were remitted in immersion.&rdquo;',
     MH30 + ', p. 501', 'Alexander Campbell', 'mh30',
     'Assurance rests on God&rsquo;s promise, received in an act, not on the memory of a feeling.'))
A(QK('&ldquo;On testimony true and faithful, the ancients built; on inference the moderns rely.&rdquo;',
     MH30, 'Campbell', 'mh30',
     'The moderns inferred their pardon from their feelings: &ldquo;Their feelings were the premises, and their pardon is the conclusion.&rdquo; When the feeling faded, the doubts came back.', size='clamp(36px,7.4vmin,92px)'))
A(QK('&ldquo;it engages the will and affections of men, and puts it in their power to have an assurance of their salvation&rdquo;',
     CS + ', p. 205', 'Why a command is a kindness', 'cs',
     'The whole sentence: &ldquo;To present the gospel in the form of a command is an act of favour, because&hellip;&rdquo; A command gives you something to do. And p. 254: &ldquo;It is hard to make a slave feel and act as a freeman.&rdquo; God&rsquo;s pledge, and your yes.'))
A(QK('&ldquo;We must remember that we have no right, no law, nor precedent for putting off an applicant for one single day.&rdquo;',
     'Alexander Campbell &middot; ' + CB, 'No waiting', 'cb4',
     'Next sentence: &ldquo;The applicant may, and, indeed, ought, to solicit baptism the hour he believes.&rdquo; And: &ldquo;we are assured that all who believe what they confess, are born of God; but we are not sure that all who have felt as that candidate feels, are born of God.&rdquo;'))
A(QK('&ldquo;declaring that God was ready and willing to meet and receive the sinner the moment he was ready&rdquo;',
     'Baxter, of Scott&rsquo;s preaching &middot; ' + BAX + ', p. 142', 'Ready', 'bax',
     'Not hurry because God is strict. Now, because God is ready.'))
A(QK('&ldquo;But when he was yet a great way off, his father saw him, and had compassion, and ran, and fell on his neck, and kissed him.&rdquo;',
     'Luke 15:20 (KJV)', 'The father ran', 'none',
     'The God the mourner&rsquo;s bench had hidden. And the jailer, baptized &ldquo;the same hour of the night&rdquo; (Acts 16:33); the eunuch, &ldquo;what doth hinder me to be baptized?&rdquo; (Acts 8:36).'))
A(QK('&ldquo;It held the precise place that the anxious seat does now, as a public manifestation of their determination to be Christians.&rdquo;',
     'Charles Finney, <i>Lectures on Revivals of Religion</i> (1835), p. 248', 'A witness from outside: the anxious seat&rsquo;s great promoter', 'none',
     'Of baptism in the days of the apostles. Checked against the 1835 edition (archive.org), 2026-12-01; not in the local database. Scott reprinted it in 1841. Finney popularized the anxious seat; he did not invent it: the mourners&rsquo; bench was already &ldquo;the custom of the times&rdquo; when Stone preached at Concord, c. 1807, and Finney&rsquo;s ministry began in 1824.'))

# ---------- IX. HOMECOMING ----------
A(WITHBG(QK('&ldquo;Nevertheless I am baptized; but if I am baptized, it is promised me that I shall be saved and have eternal life, both in soul and body.&rdquo;',
     'Martin Luther, <i>Large Catechism</i> (1529), IV, &sect;44 (tr. Bente and Dau)', 'Luther', 'none',
     '&ldquo;when our sins and conscience oppress us, we strengthen ourselves and take comfort and say&rdquo;&hellip; For Luther, baptism was assurance. Two centuries of revival piety moved assurance from the font to the feelings; Smith and Scott moved it back, and made it the person&rsquo;s own act. Checked at bookofconcord.org, 2026-12-01. Behind it: Lucas Cranach the Elder, <i>Martin Luther</i> (1526), public domain.'), 'luther-cranach-1526.jpg', .32, 'center 28%'))
A(QK('&ldquo;I acknowledge one Baptism for the remission of sins.&rdquo;',
     'The Nicene Creed (381), as said at Orthodox baptisms &middot; Isabel Hapgood, <i>Service Book of the Holy Orthodox-Catholic Apostolic Church</i> (1906), p. 276', 'The whole church', 'hap',
     'Acts 2:38&rsquo;s own phrase, the text Scott preached at New Lisbon. Confessed by Orthodox, Catholic, Anglican and Lutheran Christians for sixteen centuries. Reaching for the original, we found ourselves holding the inheritance.', size='clamp(40px,8vmin,100px)'))

# ---------- X. A CURRENT VOICE ----------
A(QK('&ldquo;as we come up out of the waters of baptism with Jesus, we hear what he hears: &lsquo;This is my son, this is my daughter, this is the one who has the right to call me Father.&rsquo;&rdquo;',
     'Rowan Williams, <i>Being Christian</i> (2014), p. 6', 'A voice from outside our walls: Rowan Williams', 'none',
     'Archbishop of Canterbury, 2002&ndash;2012. Baptism as the Father&rsquo;s welcome spoken to you. Checked against the SPCK preview, 2026-12-01. Learning from Christians beyond our walls is itself our tradition (Lunenburg).'))

# ---------- XI. CANDOR ----------
A('<section class="slide room"><div class=eyebrow>The same immediacy, read two ways</div>'
  '<div class=litany style="text-align:left;gap:3vmin;max-width:88vw;margin-top:2vmin">'
  '<div class="no frag" style="font-size:clamp(34px,6.6vmin,84px);opacity:.7">Hurry, before it&rsquo;s too late.</div>'
  '<div class="no frag" style="font-size:clamp(34px,6.6vmin,84px)">Come: <span style="color:var(--gold)">he is already running.</span></div></div>'
  '<aside class=notes>Two clicks. Later, some of us preached the immediacy as danger, as if God were inflexible: what if you die on the way to the water? [Micah&rsquo;s anecdote.] Our predecessors meant the second. Same practice; opposite God.</aside></section>')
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
A(QK('&ldquo;still be waiting the Lord&rsquo;s time in all the wretchedness of hope deferred&rdquo;',
     WIL + ', p. 401', 'Stockton&rsquo;s Valley &middot; 1831', 'wil',
     'Why he went home: the thought that old friends &ldquo;might still be waiting&hellip;&rdquo; had cost him many a sleepless night. His old pastor closed a meetinghouse to him; Isaac Reneau, eleven years seeking, was baptized weeks later.'))
# Today's ideas (Micah, 2026-12-05): welcome, assurance, priesthood. Chapter 9's format: "Idea k of 3" where each lands, then all three.
IDEAS = [
    ('The immediacy of baptism<br>' + G('is the immediacy of God&rsquo;s welcome.'),
     'Not hurry because God is strict; now, because God is ready. The father who ran; Scott&rsquo;s &ldquo;that same hour&rdquo;; the torches at Slate Creek. No one is kept from what they can do.'),
    ('Baptism is God&rsquo;s assurance:<br>' + G('a promise to act on, not a feeling to wait for.'),
     'Campbell: &ldquo;as certain as I am that Jesus is the Messiah, so certain am I that all my former sins were remitted in immersion.&rdquo; Luther: &ldquo;Nevertheless I am baptized.&rdquo; The Creed: one baptism for the remission of sins.'),
    ('Baptism<br>' + G('confers priesthood.'),
     'Campbell: the water is the priest&rsquo;s washing; the baptized are &ldquo;kings and priests to God,&rdquo; with a right to break the loaf. God takes your yes, however small, and makes it a priest&rsquo;s.'),
]
def IDEA(k):
    h, n = IDEAS[k - 1]
    return ('<section class="slide idea room"><div class=eyebrow>Idea %d of %d</div><h2 style="max-width:none">%s</h2><aside class=notes>%s</aside></section>' % (k, len(IDEAS), h, n))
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
A(QK('&ldquo;the design of baptism &hellip; the practical value of which even its authors did not seem to realize&rdquo;',
     BAX + ', p. 47', 'What they missed', 'bax',
     'Baxter on the pamphlet, in full: it set forth &ldquo;the teaching of the Scripture with regard to the design of baptism, which had been almost entirely lost sight of, and the practical value of which even its authors did not seem to realize.&rdquo; It held &ldquo;the germs&rdquo; of what Scott later preached, and of Campbell&rsquo;s <i>Extra on Remission</i> (1830). Campbell read it too, soon after Scott. All of them, the authors included, saw it at first &ldquo;as the man whom Jesus healed of blindness at first saw the passers by&mdash;men as trees walking.&rdquo;'))
A(QK('&ldquo;he found the practice of the church far in the rear of what he had been led to expect from the publication&rdquo;',
     BAX + ', p. 54', 'Scott goes to see', 'bax',
     'He stayed three months: &ldquo;a sad disappointment.&rdquo; Nor did they seem disposed &ldquo;to fall in with his views.&rdquo;'))
A(QK('&ldquo;all who felt as did the multitude who on Pentecost cried out, &lsquo;Men and brethren, what shall we do?&rsquo; &hellip; might, like them, &lsquo;gladly receive the Word,&rsquo; and feel an assurance that the promise was fulfilled to the joy of their hearts.&rdquo;',
     BAX + ', pp. 123&ndash;124', 'The practical use', 'bax',
     'Baxter: &ldquo;One of the great elements restored by Scott was, that&hellip;&rdquo; The doctrine had been a description; Scott made it an invitation. His own phrase: &ldquo;a new advocacy, namely, immediate obedience.&rdquo;'))
A(QK('&ldquo;True, when I was immersed, I submitted to it simply as a command of God, without knowing the blessings connected with it.&rdquo;',
     'John Smith, recalling 1804 &middot; ' + WIL + ', p. 294', 'Smith, looking back', 'wil',
     'He went into the water in 1804 not knowing what God was giving him. New York had the meaning without the practice; Smith had the practice without the meaning. Scott joined the two.'))
A(QK('&ldquo;Now all christians being made priests to God, and made to worship in the place where the Jewish priests stood&rdquo;',
     CB28, 'The priest&rsquo;s washing', 'cb5',
     'Campbell reads baptism as the laver: the basin between the altar and the holy place, where the priests washed before going in. Immersion &ldquo;stands in the same place in the christian temple&rdquo; (Hebrews 10:22, &ldquo;our bodies washed with pure water&rdquo;). The water is a priest&rsquo;s washing.'))
A(QK('&ldquo;so soon as they have believingly been immersed into the name of the Lord Jesus for the remission of their sins, they are all made sons and daughters, kings and priests to God&rdquo;',
     'Alexander Campbell, <i>Millennial Harbinger</i> (1830), p. 368', 'Kings and priests', 'mh30',
     'He goes on: they &ldquo;have a right to meet in his name to break the loaf of blessing&hellip; without the intervention of a mediator, priest, or prophet, consecrated by human hands.&rdquo; Sons and daughters: the ideal voiced, not yet extended to women at the table.'))
A(QK('&ldquo;Nearly every convert became a preacher either in public or private&rdquo;',
     BAX + ', p. 183', 'The Western Reserve, 1828', 'bax',
     'The feeble step became a priest&rsquo;s step. Ordinary people, waiting a year before, now teaching, exhorting, baptizing.', size='clamp(40px,8vmin,100px)'))

def SECT(n, title, sub, note):
    return ('<section class="slide breath sect"><div class=eyebrow>%s</div><h1>%s</h1><div class=table-line></div>'
            '<h2 style="max-width:none;color:var(--gold);font-style:italic;font-size:clamp(32px,6.2vmin,78px);margin-top:3vmin">%s</h2><aside class=notes>%s</aside></section>' % (n, title, sub, note))


# ---------- ADDED 2026-12-03 (Micah: "Agency -> Priesthood"; lean on Campbell's baptism as priesthood; personal implications at the end) ----------
# ---------- ADDED 2026-12-05 (Micah: seven sections; Scott at the bench; the waiting) ----------
A(QK('&ldquo;Cases are numerous and painful in which after years of agonizing self-abasement, the load of conscious sins still lies on the heart.&rdquo;',
     HAY + ', p. 68', 'Years', 'hay',
     'Hayden goes on: many &ldquo;seek on in silent, despairing darkness; not a few throw themselves into the vortex of infidelity, while some lose their reason in the fruitless search for the evidence that God has spoken peace to their souls.&rdquo;'))
A(QK('&ldquo;O Lord! here are sinners desiring to be converted; Lord, they can not convert themselves; O Lord, we can not convert them. No one, O Lord, can convert them but thyself;&rdquo; &hellip; &ldquo;and now, Lord, why don&rsquo;t you do it?&rdquo;',
     'A minister praying over the mourners, as Baxter heard him &middot; ' + BAX + ', p. 19', 'A prayer at the altar', 'bax',
     'Baxter saw it himself at a revival: &ldquo;the penitents were evidently willing to be saved, but the blessing they were seeking, and which their spiritual guides taught them to expect, was denied.&rdquo; Between the two parts: &ldquo;and then, changing his tone of voice, added.&rdquo; Baxter: such endings were uncommon, but the feeling behind them &ldquo;was almost universal.&rdquo;'))
A(QK('&ldquo;Is there any virtue in a mourning bench or anxious seat? Yes. It will make boards for floors; but it is better for burning. Ought it to be burnt then? Yes,&mdash;it ought to be burnt.&rdquo;',
     'Walter Scott, editor &middot; <i>The Evangelist</i>, April 1834', 'Scott&rsquo;s verdict', 'ev34',
     'Signed &ldquo;Ed.&rdquo;: Scott, who edited <i>The Evangelist</i>. Six years after New Lisbon.'))
A(QK('&ldquo;there were thousands as sincere and earnest as himself who were yet under the bondage of the system from which he had been emancipated&rdquo;',
     BAX + ', p. 46', 'Pittsburgh, 1820', 'bax',
     'Baxter: &ldquo;He now began to feel more deeply than ever that&hellip;&rdquo; and he wished them to enjoy &ldquo;the freedom those enjoy whom the truth makes free.&rdquo; The schoolroom became burdensome. Then the pamphlet from New York.'))
A(QK('&ldquo;Yet who in those days, having discovered this established scriptural connection, had ventured to apply this truth to the relief of mourning sinners?&rdquo;',
     HAY + ', p. 69', 'Who had ventured?', 'hay',
     'Hayden&rsquo;s question, before the meeting at Braceville, Ohio, in 1827: after the services Scott, Adamson Bentley, William Osborne and Atwater walked out together, and Osborne asked Scott &ldquo;if he had ever thought that baptism in the name of the Lord was for the remission of sins?&rdquo; &ldquo;Theory before practice: yet practice is often tardy and tremulous.&rdquo;'))

def QLIST(eyebrow, items, cite, note, size='clamp(28px,5vmin,62px)', title=''):
    # quoted items, one per click: (label, words, key)
    rows = ''.join('<div class="frag" style="text-align:left;margin:0 0 2.4vmin"><span style="color:var(--gold);font-size:%s;display:inline-block;min-width:5.2em">%s</span>'
                   '<p class=bigquote style="display:inline;font-size:%s;line-height:1.3"><span class=q data-chk="%s">%s</span></p></div>' % (size, l, size, k, w) for l, w, k in items)
    t = '<h2 style="max-width:none;margin-bottom:3vmin">%s</h2>' % title if title else ''
    return ('<section class="slide"><div class=eyebrow>%s</div>%s<div style="max-width:88vw">%s</div><div class=cite style="margin-top:2vmin">%s</div>'
            '<aside class=notes>%s</aside></section>' % (eyebrow, t, rows, cite, note))
A(QLIST('The tabernacle, as Campbell read it', [
    ('Altar', '&ldquo;Faith in the sacrifice of Christ, the antitype of the altar&rdquo;', 'cb5'),
    ('Laver', '&ldquo;Immersion, or the bath of regeneration, the antitype of the loutron, or the bath of purification&rdquo;', 'cb5'),
    ('Holy place', '&ldquo;Prayer, praise, and vocal worship, the antitype of the priests approaching the holiest of all&rdquo;', 'cb5')],
  CB28, 'Three clicks. In the tabernacle the priests passed the altar, washed at the laver (a basin of water), and went into the holy place. Campbell: Christian immersion &ldquo;stands in the same place in the christian temple&rdquo; that the laver stood in the Jewish one. Baptism is the priest&rsquo;s washing before going in.'))
A(QK('&ldquo;The people worshipped in the outer court, the priests officiated, at the same time, in the holy place&mdash;but we christians stand not in the outer court, but in the sanctuary.&rdquo;',
     CB28 + ' (his paraphrase of Hebrews 10)', 'Not in the outer court', 'cb5',
     'Campbell&rsquo;s paraphrase of Paul: the baptized, &ldquo;having had our bodies washed in clean water, in the bath of regeneration, we are now to draw near, with a true heart, in the full assurance of faith.&rdquo; Priesthood and assurance in one sentence (Hebrews 10:22).'))
A(QK('&ldquo;they have a right to meet in his name to break the loaf of blessing, to drink the cup of blessing, without the intervention of a mediator, priest, or prophet, consecrated by human hands.&rdquo;',
     'Alexander Campbell, <i>Millennial Harbinger</i> (1830), p. 368', 'What the priests may do', 'mh30',
     'The same paragraph as &ldquo;kings and priests.&rdquo; Back to Chapter 6: who keeps the table. The baptized need no one consecrated between them and the loaf.'))
A(QK('&ldquo;By Baptism they share in the priesthood of Christ, in his prophetic and royal mission.&rdquo;',
     '<i>Catechism of the Catholic Church</i>, &sect;1268', 'The whole church says it too', 'none',
     'Also: &ldquo;Baptism gives a share in the common priesthood of all believers.&rdquo; Luther, 1520: whatever issues from baptism may boast that it is consecrated priest. Checked at vatican.va (database, One Baptism note 03). The difference: Rome keeps the altar for the ordained; we opened it.'))
A(SECT('Part VIII', 'Choosing the Moment', 'Young and old', 'Personal implications. Talk it out. If baptism is the believer&rsquo;s own act, then the person chooses the moment, and receives a commission with it.'))
A(TALK('Hiram, Ohio &middot; 1828', [
    ('An old soldier, 84', '&ldquo;Sir, shall I receive a penny? it is the eleventh hour.&rdquo;', 'bax'),
    ('Scott', '&ldquo;the Lord commands it, and you shall receive a penny.&rdquo;', 'bax')],
  'Two clicks. Baxter p. 148: a Revolutionary War colonel. He is quoting Jesus&rsquo;s parable of the workers in the vineyard (Matthew 20:1&ndash;16). The workers hired at the eleventh hour, the last hour of the working day, were paid the same as those who worked all day: &ldquo;they received every man a penny&rdquo; (20:9, KJV; a penny = a denarius, a full day&rsquo;s wage). He is asking: am I too old? Is it too late for me to receive the full welcome? Scott: yes, the full wage.'))
A(QK('&ldquo;Why have I been waiting so long? why has no one ever told me that before?&rdquo;',
     'A. S. Hayden, age fourteen, 1828 &middot; ' + HAY + ', p. 130', 'Young', 'hay',
     'Again, from Part V. Fourteen, and already feeling he had waited too long.', size='clamp(36px,7.4vmin,92px)'))
A(LIST('The through-line', 'The movement would not&hellip;', [
    '&hellip;fence the table.', '&hellip;fence baptism.', '&hellip;believe in a God who ' + G('fenced his mercies.')],
  'Three clicks. Micah&rsquo;s summary of Parts I and II. The table: Cane Ridge, Glasgow, Brush Run. Baptism: Slate Creek and New Lisbon. And the third holds both of this morning&rsquo;s cannots: a decree that might damn a child, a door that kept the willing waiting. Next: what they found instead.',
  'clamp(38px,7vmin,90px)', '3vmin'))
A(LIST('Choosing the moment', 'For us', [
    'When a child asks to be baptized, do we say <span style="color:var(--gold)">&ldquo;wait&rdquo;?</span>',
    'When someone old asks, do we make it <span style="color:var(--gold)">a small thing?</span>',
    'Whose decision is it, and how do we <span style="color:var(--gold)">honor it?</span>',
    'What commission do we lay on <span style="color:var(--gold)">the newly baptized?</span>'],
  'One click each. Talk it out. The person&rsquo;s own act, in relationship to God, received by the church as the making of a priest. What would that look like here: in how we answer a child, how we baptize an old man, what we say to someone coming up out of the water?', size='clamp(28px,5.2vmin,64px)'))


# ---------- ADDED 2026-12-03 (Micah: the bench churches fenced baptism, and the whole church, as the table had been fenced) ----------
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
     P('Which image depicts baptism?'), P('does the work.'), P('<h1>A Church Called Liberty</h1>'),
  SECT('Part I', 'Infant Damnation', 'Could God damn a child?', 'Seven parts this morning: infant damnation, waiting, the mourners&rsquo; bench, the discovery of baptism, welcome, assurance, priesthood. Then choosing the moment, and the close.'),
     P('Our first story'), ST('One evening, his wife Anna went out<br>' + G('to sing to a dying neighbor.'), 'Smith was away, riding out to preach. A dying neighbor sent for Anna. She took the baby; the older children stayed home with her brother and a younger sister.', 'January 7, 1815'), P('had a sweet voice'), P('fallen asleep in each other'), P('A father rides home'), P('Was it Eli?'), P('our babies are glorified'), ST('He had preached it himself.', 'Smith had been a Baptist preacher for years, a Calvinist of the Philadelphia Confession. Next: what he preached about children who die.', 'A Baptist preacher'), P('What he had preached'),
     P('reprobation choked him'), P('predestined her children'),
     P('ashes of her children'), 
     ST('Smith was not the only one.', 'Parents and young people across the frontier lay awake over the same doctrine. Some ministers dared to hope out loud, and were disciplined for it.', 'Not only Smith'), P('presumptuous charity'), P('A father in Ohio'), P('on my knee'), P('everlasting burnings'), ST('Riding home to Kentucky,<br>' + G('he began to doubt.'), 'Back to Smith. He took his two surviving children back to Kentucky.', 'Smith, after the fire'), P('could not accept the doctrine of Infant Damnation'), P('raccoons make their homes'), CAN(1),
  SECT('Part II', 'Waiting', 'Willing to come, and told to wait', 'Smith&rsquo;s own ten months, then the others who waited, some for years.'),
     P('nineteen years old'), ST('At nineteen, Smith wanted to come to Christ.<br>' + G('He was told to wait.'), 'Stockton&rsquo;s Valley, Kentucky, 1804. Ten months of waiting for a sign that he was one of the elect.', '1804'), ST('He prayed alone in a thicket,<br>' + G('waiting for a sign.'), 'Williams pp. 58&ndash;59: &ldquo;he fled like a stricken deer to a dense thicket of spice-wood that grew near the house; there, with his face in the dust&hellip; he besought his father&rsquo;s God to save him.&rdquo; No bench here: a Baptist boy alone in the woods. The same waiting.', 'Stockton&rsquo;s Valley &middot; 1804'), P('What he waited for'), ST('One morning he felt it.<br>' + G('The next morning it was gone.'), 'Next: Williams on the day after.', 'In the thicket'), P('The next morning'), P('I shall die and be lost forever'), P('one of the reprobate'), ST('To learn what the church wanted to hear,<br>' + G('he listened to others tell their experiences.'), 'Side path. Clear Fork church, a Saturday meeting.', 'Side path &middot; Clear Fork'), P('Clear Fork church'), P('Outside, at the crack in the logs'),
     ST('Some waited for years.', 'The numbers on the next slide, one name per click.', 'How long'), P('How long?'), P('twenty-six years; but'), P('Cases are numerous and painful'), P('according to the doctrine, the Lord was not'),
     ST('A young man at Cane Ridge<br>' + G('went looking for comfort in a book.'), 'Troubled by election, he asked a friend for help, and the friend handed him a book.', 'Cane Ridge, 1792'), P('David Purviance</h2>'), P('What he read'), P('I dashed the book'), P('James B. Finley</h2>'), P('If I am one of the elect'), CANNOT(1, 'The second time. Waiting for a decree no one could read: this cannot be.'),
  SECT('Part III', 'The Mourners&rsquo; Bench', 'Kept at the door', 'The practice that kept them waiting, and the church that turned them away.'),
     P('Many people wanted to come'), P('How the mourners&rsquo; bench worked'), P('Side path &middot; the trial of experience'), P('custom of the times'), P('A prayer at the altar'),
     P('the Anxious Seat of the Presbyterians'), P('Side path &middot; who was waiting'), P('Side path &middot; Wesley'), P('the anxious seat does now'), P('Scott&rsquo;s verdict'),
     ST('Even Barton Stone saw it,<br>' + G('and could not change it.'), 'Millersburg, Kentucky, about 1821, as Samuel Rogers remembered it.', 'Stone'), P('God is willing to pardon them'),
     ST('When Scott&rsquo;s converts asked to join,<br>' + G('the Baptists said no.'), 'Sharon, Ohio, 1828. They had believed and been baptized, but had told the church no experience.', 'Sharon, Ohio &middot; 1828'), P('why should the church reject'), ST('The church refused the new converts,<br>and moved to expel the men who stood with them.<br>' + G('One old man they wanted to keep.'), 'Sharon, Ohio, the June meeting, 1828. Thomas Campbell had pleaded with the church for three weeks. The case of the converts was decided &ldquo;not to receive them&rdquo;; then the men who favored the new teaching (George Bentley, the younger McCleary). They spared the elder McCleary &ldquo;on account of his age and the influence he possessed&rdquo;: &ldquo;we want you to stay with us: we have confidence in you yet&rdquo; (Baxter pp. 163&ndash;164). His answer is next.', 'Sharon, Ohio &middot; June 1828'), P('better men than I am'), 
     P('Now the water.'), P('The gates of admission'), P('fenced his mercies.'), CAN(2),
  SECT('Part IV', 'The Discovery of Baptism', 'Theory, then practice', 'Smith in Kentucky and Scott in Ohio, two hundred miles apart, in the same years.'),
     ST('One Sunday in 1822,<br>' + G('Smith stopped in the middle of his sermon.'), 'Spencer&rsquo;s Creek, Kentucky, March 1822. Seven years after the fire.', 'Kentucky'), P('we are all in the dark'), P('his only oracle'), ST('A young man asked to be baptized<br>' + G('with no vision to tell.'), 'Jacob Coons, October 1825. Smith told him to say whatever he pleased to the church.', '1825'), P('what other question to ask him'), P('without knowing the blessings'),
     P('Meanwhile, on the Western Reserve'), P('no more admitted of a proxy'), P('Pittsburgh, 1820'),
     ST('A small church in New York published a pamphlet:<br>' + G('baptism for the remission of sins.'), 'New York, 1820. A small congregation of Scotch Baptists, holding many of the Haldanes&rsquo; views (Chapter 5), &ldquo;in many respects, far in advance&rdquo; of the other churches (Baxter p. 46). The pamphlet reached Scott while he was teaching school in Pittsburgh.', 'New York &middot; 1820'), ST('Scott closed his school<br>' + G('and went to New York to learn from them.'), 'He had come to believe it from the New Testament himself. Here was a church that had said it in print.', 'Pittsburgh to New York'), P('Scott goes to see'), ST('For them, it was ' + G('only a theory.'), 'Baxter: &ldquo;We know of no more strongly marked instance of theory outrunning practice&rdquo; (p. 53). They believed baptism was for the remission of sins, and still made seekers wait; they could not see it as practical &ldquo;in the face of almost universal custom to the contrary.&rdquo;', 'What he found'), P('What they missed'), 
     P('Who had ventured?'), P('Thirty-four baptisms'), P('Side path &middot; the five fingers'), P('The effort was a failure'),
     ST('He tried again at New Lisbon.<br>' + G('This time, someone came.'), 'New Lisbon, Ohio, November 18, 1827.', 'New Lisbon &middot; 1827'), P('that same hour will the Lord receive him'),
     ST('What New York had missed:<br>' + G('the practical use.'), 'The pamphlet described what baptism meant. Scott offered it, that same hour, to the person asking what to do.', 'The practical use'), P('gladly receive the Word'),
     P('one thousand new converts'),
  SECT('Part V', 'Welcome', 'That same hour', 'The people who had waited, and the welcome they found.'),
     ST('At New Lisbon, a man had waited years<br>' + G('for a preacher who would say it.'), 'William Amend, a Presbyterian. He had read Acts 2 for himself.', 'New Lisbon &middot; November 18, 1827'), P('take God at his word'),
     ST('In Warren, the preacher who had shut his doors to Scott<br>' + G('heard him, and was set free.'), 'Adamson Bentley, the father from Part I.', 'Warren'), P('kept shut against Scott'), P('Release. The same father'), P('A boy hears Scott'),
     ST('Back in Kentucky,<br>' + G('Smith stopped making people wait.'), 'From 1828 he baptized people the night they believed.', 'Kentucky &middot; 1828'), P('ghostly sycamores'), ST('At Slate Creek, a lawyer asked to be baptized<br>' + G('without telling his experience.'), 'Colonel John T. Mason, spring 1828.', 'Slate Creek'), P('it is my wish to be a Christian'), P('I thank you for this, Colonel Mason'), P('called it Liberty'),
     P('<div class=eyebrow>No waiting</div>'), P('ready and willing to meet and receive'), P('a great way off'), IDEA(1),
  SECT('Part VI', 'Assurance', 'A promise, not a feeling', 'Not a new doctrine: a lost one found. Luther had it; the Creed confesses it.'),
     P('Nevertheless I am baptized'), P('all my former sins were remitted'), P('the ancients built'), P('engages the will and affections'), P('one Baptism for the remission'), IDEA(2),
  SECT('Part VII', 'Priesthood', 'Made priests to God', 'Campbell&rsquo;s explanation of baptism: it makes the believer a priest.'),
     P('The priest&rsquo;s washing'), P('The tabernacle, as Campbell read it'), P('Not in the outer court'), P('kings and priests to God'), P('What the priests may do'),
     ST('And the new converts<br>' + G('acted like priests.'), 'The Western Reserve, 1828.', 'What happened'), P('Nearly every convert became a preacher'), P('Side path &middot; Nancy'),
     P('The whole church says it too'), P('the right to call me Father'), IDEA(3), 
     P('The same immediacy, read two ways'), P('Side path &middot; Lunenburg'), P('Her question'), P('His answer'), P('Not even immersion'), P('Him that loveth most'), P('The image of Christ'), P('innocent when it is involuntary'),
  P('Choosing the Moment</h1>'), ST('In 1831, Smith went home<br>' + G('to the valley where he had waited.'), 'Stockton&rsquo;s Valley, Kentucky, where he had waited ten months in 1804.', 'Stockton&rsquo;s Valley'), P('wretchedness of hope deferred'), ST('Old and young came forward.', 'Two of them, next.', 'Choosing the moment'), P('Sir, shall I receive a penny'), P('<div class=eyebrow>Young</div>'), P('For us</h2>'),
     P('Today&rsquo;s ideas'), P('for discussion &middot; Chapter 10'), P('stone-campbell</span>'), BLACK]
_d = [re.sub(r'<[^>]+>', ' ', x)[:70] for i, x in enumerate(S) if any(x is y for y in S[:i])]
assert not _d, _d
_left = [x for x in _ALL if all(x is not y for y in S)]
assert not _left, ['unplaced: ' + re.sub(r'<[^>]+>', ' ', x)[:80] for x in _left]
