import re, sys, base64, os
# PART=2 builds Chapter 3, part two (decks/src/week3b/slides.py) with this same engine, styles and images.
PART = os.environ.get('PART', '1')
sys.path.insert(0, {'1': 'decks/src/week3', '2': 'decks/src/week3b', '4': 'decks/src/week4', '5': 'decks/src/week5', 'u': 'decks/src/unity', 'r5': 'decks/src/reserve5', 'wk': 'decks/src/weekly', 'pr': 'decks/src/priesthood', 'gv': 'decks/src/governance', 'sg': 'decks/src/singing', 'cs': 'decks/src/conscience', 'sc': 'decks/src/scripture', 'bp': 'decks/src/baptism', 'wr': 'decks/src/wright', 'as': 'decks/src/associations', '7': 'decks/src/week7', '8': 'decks/src/week8', '9': 'decks/src/week9', '10': 'decks/src/week10', '11': 'decks/src/week11', '12': 'decks/src/week12'}[PART])
from slides import S, PATDEFS, CHRISTENDOM_CSS

body='\n\n'.join(S)
EGG = 'eggslide' in body
if EGG:
    sys.path.insert(0, 'decks/src/elements')
    from egg_anim import EGG_ANIM_CSS, EGG_ANIM_JS
for _k,_f in (('IMG_STONE','stone.jpg'),('IMG_SIGNING','signing.jpg'),('IMG_STUMP','stump.jpg'),('IMG_TCAMPBELL','tcampbell.jpg'),('IMG_ACYOUNG','acyoung.jpg'),('IMG_ACOLD','acold.jpg'),('IMG_SHIP','ship.jpg'),('IMG_MAP','map_marked.jpg'),('IMG_TOKEN','token.jpg'),('IMG_GROVE','grove.jpg'),('IMG_WORMSPIC','luther.jpg'),('IMG_MARBURGPIC','marburg.jpg'),('IMG_MANZ','anabaptist_drowning.jpg'),('IMG_EGG','recap_egg.jpg'),('IMG_ACAMPBELL','acampbell.jpg'),('IMG_BRUSHRUN','brushrun.jpg'),('IMG_DNA','dna_cover.jpg'),('IMG_LWT','lwt_title.jpg'),('IMG_O_WEYDEN','../chapter6/images/weyden.jpg'),('IMG_O_POUSSIN','../chapter6/images/poussin.jpg'),('IMG_O_LEO','../chapter6/images/leo13.jpg'),('IMG_O_BCP','../chapter6/images/bcp1662.jpg'),('IMG_O_EJECT','../chapter6/images/ejection.jpg'),('IMG_O_HERBERT','../chapter6/images/herbert.jpg'),('IMG_O_CRANACH','../chapter6/images/cranach1526.jpg'),('IMG_O_DIDACHE','../chapter6/images/didache.jpg'),('IMG_O_HOLMES_WHIPPING','../chapter6/images/holmes_whipping.jpg'),('IMG_O_BAPTIST_MEETING_ARREST','../chapter6/images/baptist_meeting_arrest.jpg'),('IMG_O_HUTCHINSON_TRIAL','../chapter6/images/hutchinson_trial.jpg'),('IMG_O_ROGER_WILLIAMS_DEPARTURE','../chapter6/images/roger_williams_departure.jpg'),('IMG_O_DYER_EXECUTION','../chapter6/images/dyer_execution.jpg'),('IMG_O_QUAKER_NORTON_SENTENCED','../chapter6/images/quaker_norton_sentenced.jpg'),('IMG_O_VIRGINIA_PURITAN_MEETING_BROKEN','../chapter6/images/virginia_puritan_meeting_broken.jpg'),('IMG_O_BUNYAN_JAIL','../chapter6/images/bunyan_jail.jpg'),('IMG_O_ARREST_NONCONFORMISTS_1660S','../chapter6/images/arrest_nonconformists_1660s.jpg'),('IMG_O_ARREST_NONCONFORMISTS_1600S','../chapter6/images/arrest_nonconformists_1600s.jpg'),('IMG_O_PRYNNE_PILLORY','../chapter6/images/prynne_pillory.jpg'),('IMG_O_GEDDES_ST_GILES','../chapter6/images/geddes_st_giles.jpg'),('IMG_O_CAMERON_DRAGOONS','../chapter6/images/cameron_dragoons.jpg'),('IMG_O_LAUD_HOUSE_PLUNDERED','../chapter6/images/laud_house_plundered.jpg'),('IMG_O_ANABAPTISTS_CHAINED','../chapter6/images/anabaptists_chained.jpg'),('IMG_O_DIRK_WILLEMS','../chapter6/images/dirk_willems.jpg'),('IMG_O_DORT_SYNOD','../chapter6/images/dort_synod.jpg'),('IMG_O_MARBURG2','../chapter6/images/marburg.jpg'),('IMG_O_MANZ2','../chapter6/images/manz_drowning.jpg'),('IMG_O_BROWNLOW','../chapter6/images/brownlow_cover.jpg'),('IMG_O_HAGIASOPHIA','../chapter6/images/hagia_sophia_hildebrandt.jpg'),('IMG_O_LUCARIS','../chapter6/images/lucaris_1632.jpg'),('IMG_O_EWING','../chapter6/images/ewing_kay_1797.jpg'),('IMG_O_JHALDANE','../chapter6/images/haldane_kay_1801.jpg'),('IMG_O_VATICAN2','../chapter6/images/vatican2.jpg'),('IMG_O_TRENT_SESSION','../chapter6/images/trent_session.jpg'),('IMG_O_LUTHER_BULL','../chapter6/images/luther_bull.jpg'),('IMG_O_HUS_DEGRADED','../chapter6/images/hus_degraded.jpg'),('IMG_O_DEGRADATION_BISHOP_PICART','../chapter6/images/degradation_bishop_picart.jpg'),('IMG_O_REMONSTRANTS_EXPELLED_1619','../chapter6/images/remonstrants_expelled_1619.jpg'),('IMG_O_HUNGARIAN_PASTORS_BISHOPS_COURT','../chapter6/images/hungarian_pastors_bishops_court.jpg'),('IMG_O_HUNGARIAN_PASTOR_EJECTED','../chapter6/images/hungarian_pastor_ejected.jpg'),('IMG_O_DISRUPTION_DEED_OF_DEMISSION','../chapter6/images/disruption_deed_of_demission.jpg'),('IMG_O_DISRUPTION_PROCESSION','../chapter6/images/disruption_procession.jpg'),('IMG_O_DISRUPTION_LEAVING_MANSE','../chapter6/images/disruption_leaving_manse.jpg')):
    _dirs = {'4': ['decks/src/week4/'], '5': ['decks/src/week5/', 'decks/src/week2/'], 'r5': ['decks/src/week5/', 'decks/src/week2/'], '8': ['decks/src/week2/', 'decks/src/week4/'], '9': ['decks/src/week2/', 'decks/src/week4/'], '10': ['decks/src/week2/', 'decks/src/week4/'], '11': ['decks/src/week2/', 'decks/src/week4/'], '12': ['decks/src/week2/', 'decks/src/week4/']}.get(PART, []) + ['decks/src/week3/']   # a chapter's own images first
    _p = next((d+_f for d in _dirs if os.path.exists(d+_f)), 'decks/src/week3/'+_f)
    if _k in body and not os.path.exists(_p): continue   # an image not yet downloaded: leave the placeholder
    if _k.startswith('IMG_O_') and _k in body: body=body.replace(_k, 'src/chapter6/images/'+os.path.basename(_f)); continue   # Chapter 6 candidate images: linked, not embedded (keeps the deck small enough for GitHub Pages)
    if _k in body: body=body.replace(_k, 'data:image/jpeg;base64,'+__import__('base64').b64encode(open(_p,'rb').read()).decode())
css=open('decks/src/week3/engine.css').read()
css+= ('\n  /* ---- Week 3 type scale (inherited from Week 2) ---- */\n'
       '  #deck .slide h1{font-size:clamp(52px,11vmin,140px);line-height:1.05}\n'
       '  #deck .slide h2{font-size:clamp(36px,7vmin,90px);line-height:1.12;max-width:22ch}\n'
       '  #deck .slide.sect h2{font-size:clamp(52px,11vmin,130px)}\n'
       '  #deck .slide .sub{font-size:clamp(22px,3.6vmin,44px);max-width:34ch;line-height:1.35}\n'
       '  #deck .slide .eyebrow{font-size:clamp(16px,2.6vmin,30px)}\n'
       + CHRISTENDOM_CSS +
       '  /* ---- the full flow diagram slide ---- */\n'
       '  #deck .flowslide{padding:2vmin 3vmin 6vmin;justify-content:center}#deck .flowslide .eyebrow{margin-bottom:1vmin}\n'
       '  #deck .flowslide svg{width:min(96vw,145vh);height:auto;display:block}\n'
       '  .flowslide .rib{fill:rgba(237,228,211,.13);stroke:rgba(237,228,211,.55);stroke-width:1.2;stroke-linejoin:round}\n'
       '  .flowslide .rib.dying{fill:url(#fade);stroke:none}\n'
       '  .flowslide .breach{fill:var(--ground);stroke:var(--gold-dim);stroke-width:1.5;stroke-dasharray:4 5}\n'
       '  .flowslide .fork{stroke:var(--gold);stroke-width:2.5;stroke-linecap:round}\n'
       '  .flowslide .node{fill:var(--ground);stroke:var(--gold);stroke-width:2.5}.flowslide .node.heal{fill:var(--gold-dim);stroke:var(--gold-dim)}\n'
       '  .flowslide .fx{font-family:"IM Fell English",Georgia,serif;font-size:28px;fill:var(--smoke)}\n'
       '  .flowslide .flab{font-size:19px;fill:var(--bone-dim);paint-order:stroke;stroke:var(--ground);stroke-width:8px;stroke-linejoin:round}\n'
       '  .flowslide .flab .yr{font-family:"IM Fell English SC",Georgia,serif;font-size:21px;letter-spacing:.14em;fill:var(--gold)}\n'
       '  .flowslide .flab .ttl{font-family:"IM Fell English",Georgia,serif;font-style:italic;font-size:27px;fill:var(--bone)}\n'
       '  .flowslide .flab .fsub{font-family:Spectral,Georgia,serif;font-size:19px;fill:var(--bone-dim)}\n'
       '  .flowslide .leaf{font-family:"IM Fell English",Georgia,serif;font-size:18px;fill:var(--bone)}.flowslide .leaf.dim{fill:var(--smoke);font-style:italic;font-size:17px}\n'
       '  .flowslide .trunk{font-family:"IM Fell English SC",Georgia,serif;font-size:19px;letter-spacing:.18em;fill:var(--smoke)}\n')

# one shared gradient for the dying fork ribbons
defs = '<defs><linearGradient id="forkfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ede4d3" stop-opacity=".13"/><stop offset="1" stop-color="#ede4d3" stop-opacity="0"/></linearGradient></defs>'
body = body.replace('xmlns="http://www.w3.org/2000/svg"><path class="rib"', 'xmlns="http://www.w3.org/2000/svg">' + defs + '<path class="rib"')

css += ('\n  /* ---- quote litanies (evils, reception) ---- */\n'
        '  #deck .slide .litany{gap:2.2vmin;margin-top:2vmin;max-width:90vw}\n'
        '  #deck .slide .litany .no{font-family:"IM Fell English",Georgia,serif;font-size:clamp(24px,4.3vmin,54px);line-height:1.28;color:var(--bone)}\n'
        '  #deck .slide .litany .no b{color:var(--gold);font-weight:400}\n'
        '  #deck .slide .eyebrow{max-width:70ch;line-height:1.4}\n')

def b64(p):
    with open(p,'rb') as f: return 'data:image/jpeg;base64,'+base64.b64encode(f.read()).decode()
css += '\n  .bgimg.lutherbg{background-image:url("%s");background-position:center 30%%}\n' % b64('decks/src/week3/luther.jpg')
css += '  .slide.bleed .frag.sub{color:var(--bone)}\n'
css += '  #deck .dimbg .bg::after{content:"";position:absolute;inset:0;background:rgba(14,11,9,.78)}\n  #deck .dimbg .bigquote{text-shadow:0 1px 6px rgba(0,0,0,.9)}\n'
css += '  #deck .wormsfull .bigquote{line-height:1.2;font-size:clamp(30px,6.4vmin,78px);max-width:46ch}\n'
css += '  #deck .slide .sub.punch{font-family:"IM Fell English",Georgia,serif;font-style:normal;font-size:clamp(30px,5.4vmin,68px);line-height:1.2;color:var(--gold);max-width:none;margin-top:2.4vmin}\n'
css += '  #deck .rejslide{justify-content:center;gap:0}#deck .rejslide img{display:block;max-height:60vh;max-width:84vw;border-radius:.4vmin;box-shadow:0 1vmin 4vmin rgba(0,0,0,.6)}\n  #deck .rejslide figcaption{font-family:"IM Fell English SC",Georgia,serif;font-size:clamp(11px,1.5vmin,17px);letter-spacing:.1em;color:var(--smoke);margin-top:1vmin;text-align:center}\n  #deck .rejslide h2{max-width:none;margin-top:2.6vmin}\n'
css += '  #deck .slide h2.url{max-width:none;margin-left:auto;margin-right:auto;text-align:center}#deck .siteslide .small{max-width:none}\n'
css += ('  /* ---- larger type, 2026-10-11 ---- */\n'
        '  #deck .slide h2{font-size:clamp(40px,8vmin,104px)}\n'
        '  #deck .slide .sub{font-size:clamp(24px,4.3vmin,52px);max-width:38ch}\n'
        '  #deck .slide .eyebrow{font-size:clamp(17px,3vmin,36px)}\n'
        '  #deck .slide .bigquote.long{font-size:clamp(34px,7.2vmin,88px);max-width:38ch}\n'
        '  #deck .slide .bigquote.xlong{font-size:clamp(26px,5.2vmin,62px);max-width:48ch}\n'
        '  #deck .slide .cite{font-size:clamp(20px,3.3vmin,38px)}\n'
        '  #deck .slide .litany .no{font-size:clamp(26px,5vmin,62px)}\n'
        '  #deck .slide .small{font-size:clamp(19px,3vmin,34px)}\n'
        '  #deck .rejslide figcaption{font-size:clamp(13px,2vmin,24px)}\n'
        '  #deck .slide .litany.tbl .no{font-size:clamp(22px,4.3vmin,54px)}\n'
        '  #deck .slide.wormsfull .bigquote{font-size:clamp(32px,7vmin,86px);max-width:46ch}\n'
        '  #deck .slide .litany.bigl .no{font-size:clamp(30px,6.4vmin,80px);line-height:1.25}\n'
        '  #deck .slide .litany.ideasum .no{font-size:clamp(30px,6.2vmin,78px);line-height:1.2;position:relative;padding-left:1.6em}#deck .slide .litany.ideasum .no>span:first-child{position:absolute;left:0;top:0}\n'
        '  #deck .recapshots{flex-wrap:nowrap}#deck .recapshots .shot{width:min(34vmin,17vw)}#deck .recapshots .shot img{height:26vh!important}\n')
if EGG: css += EGG_ANIM_CSS
if PART == '4':
    css += '  .bgimg.farmbg{background-image:url("%s");background-position:center 55%%}\n' % b64('decks/src/week4/farm.jpg')
    css += '  .bgimg.synodbg{background-image:url("%s");background-position:center 40%%}\n' % b64('decks/src/week4/synod.jpg')
    css += '  .bgimg.justicesbg{background-image:url("%s");background-position:center}\n' % b64('decks/src/week4/justices.jpg')
    css += '  #deck .slide:has(.justicesbg) .bg::after{background:rgba(14,11,9,.58)}\n  #deck .slide:has(.justicesbg) .bigquote{text-shadow:0 1px 8px rgba(0,0,0,.95),0 0 3vmin rgba(0,0,0,.8)}\n'
    css += '  .bgimg.roadbg4{background-image:url("%s");background-position:center 60%%}\n' % b64('decks/src/week4/road.jpg')
    css += '  .bgimg.househbg{background-image:url("%s");background-position:center 40%%;filter:sepia(.35) brightness(.75)}\n' % b64('decks/src/week4/meetinghouse.jpg')
    css += ('  .wmap.all .th{opacity:.85}\n'
            '  #deck .slide .wmap .ms-christ .th{font-size:clamp(22px,4vmin,48px)}#deck .slide .wmap .ms-pri .th{font-size:clamp(36px,7.4vmin,88px)}\n'
            '  #deck .slide .wmap .ms-sec .th,#deck .slide .wmap .ms-pra .th{font-size:clamp(16px,2.8vmin,32px)}#deck .slide .ideasmap .small{font-size:clamp(14px,2.1vmin,24px)}\n')
if PART in ('5', 'r5'):
    css += '  .bgimg.wreckbg5{background-image:url("%s");background-position:center 45%%}\n' % b64('decks/src/week2/wreck.jpg')
    css += '  .bgimg.grovebg5{background-image:url("%s");background-position:center 35%%}\n' % b64('decks/src/week3/grove.jpg')
    css += '  .bgimg.synodbg5{background-image:url("%s");background-position:center 40%%}\n' % b64('decks/src/week4/synod.jpg')
    css += '  .bgimg.brushbg{background-image:url("%s");background-position:center 45%%}\n' % b64('decks/src/week5/brushrun.jpg')
    css += '  .slide.bleed .bg .bgimg.tokenbg5{background-image:url("%s");background-position:right center;background-size:contain;background-color:#14110d;filter:brightness(1.05) contrast(1.05)}\n' % b64('decks/src/week2/token.jpg')
    css += '  .bgimg.islaybg{background-image:url("%s");background-position:center 60%%}\n' % b64('decks/src/week2/indaal.jpg')
css += '  #deck .litany .lcite{display:block;font-family:"IM Fell English SC",Georgia,serif;font-style:normal;font-size:.55em;letter-spacing:.1em;color:var(--smoke);margin-top:.3vmin}\n'
import os
if os.path.exists('decks/src/week3/marburg.jpg'):
    css += '  .bgimg.marburgbg{background-image:url("%s");background-position:center 20%%}\n' % b64('decks/src/week3/marburg.jpg')
    css += '  #deck .slide:has(.marburgbg) .credit{background:rgba(14,11,9,.72);padding:.35em .6em;border-radius:.3em}\n'
else:
    css += '  #deck .slide:has(.marburgbg) .credit{display:none}\n'
    print('note: decks/src/week3/marburg.jpg missing; the Marburg slide builds without its painting')

js=open('decks/src/week3/engine.js').read()
K = {'1': 'w3', '2': 'w3b', '4': 'w4', '5': 'w5', 'u': 'wu', 'r5': 'wr5', 'wk': 'wwk', 'pr': 'wpr', 'gv': 'wgv', 'sg': 'wsg', 'cs': 'wcs', 'sc': 'wsc', 'bp': 'wbp', 'wr': 'wwf', 'as': 'was', '7': 'w7', '8': 'w8', '9': 'w9', '10': 'w10', '11': 'w11', '12': 'w12'}[PART]
js=js.replace("'w1cur'","'%scur'" % K).replace("'w1mode'","'%smode'" % K).replace("'w1strip'","'%sstrip'" % K)
js=js.replace("'w1presenter'","'%spresenter'" % K)
js=js.replace("||'read')","||'present')")

html=('<!doctype html><html><head><meta charset=utf8>'
 '<meta name=viewport content="width=device-width,initial-scale=1">'
 '<title>Our Wild Democracy &middot; ' + {'1': 'Chapter 3 &middot; The Declaration and Address', '2': 'Chapter 3 &middot; The Declaration and Address, part two', '4': 'Chapter 4 &middot; The Last Will and Testament', '5': 'Chapter 5 &middot; Wherever Two or Three Are Gathered', 'u': 'Union, All His Life', 'r5': 'The Synod and the Reply (Chapter 5 reserve)', 'wk': 'Every Lord&rsquo;s Day', 'pr': 'The Priesthood of All Believers', 'gv': 'The Assembly Governs', 'sg': 'The Whole Church Sings', 'cs': 'Whose Conscience?', 'sc': 'The Bible in Every Hand', 'bp': 'One Baptism', 'wr': 'Wright and the Founders', 'as': 'Joined, Refused, Dissolved', '7': 'Chapter 7 &middot; Living into God&rsquo;s Future', '8': 'Chapter 8 &middot; The Handshake at Lexington', '9': 'Chapter 9 &middot; The Tale of a Young Universalist', '10': 'Chapter 10 &middot; A Church Called Liberty', '11': 'Chapter 11 &middot; Restoration and Science', '12': 'Chapter 12 &middot; The People&rsquo;s Song'}[PART] + '</title>'
 '<link rel=stylesheet href="https://fonts.googleapis.com/css2?family=IM+Fell+English:ital@0;1&family=IM+Fell+English+SC&family=Spectral:ital,wght@0,300;0,400;0,500;1,300;1,400&display=swap">'
 '<style>\n/* ============================================================\n'
 '   THE DECLARATION AND ADDRESS — Week 3 deck\n'
 '   Engine, palette and type inherited from the Week 2 deck.\n'
 '   Started 2026-10-06 with the Christendom sequence (issue / attempt / fork).\n'
 '   ============================================================ */\n'
 + css + '</style></head>\n<body>\n<svg width=0 height=0 style="position:absolute;visibility:visible" aria-hidden=true>' + PATDEFS + '</svg>\n<div id=deck>\n\n' + body +
 '\n\n</div>\n<div id=bar></div><div id=count></div>'
 '<div id=hint>&rarr; / space / click &middot; f fullscreen &middot; n read/present &middot; p presenter window &middot; s notes on THIS screen</div>'
 '<div id=mode></div><div id=strip></div><div id=pres></div>\n' + js + (EGG_ANIM_JS if EGG else '') + '</html>')

out={'1': 'decks/week3-declaration-address.html', '2': 'decks/week3b-declaration-address-part-two.html', '4': 'decks/week4-last-will.html', '5': 'decks/week5-brush-run.html', 'u': 'decks/union-all-his-life.html', 'r5': 'decks/reserve-synod-and-reply.html', 'wk': 'decks/every-lords-day.html', 'pr': 'decks/priesthood-of-all.html', 'gv': 'decks/the-assembly-governs.html', 'sg': 'decks/the-whole-church-sings.html', 'cs': 'decks/whose-conscience.html', 'sc': 'decks/the-bible-in-every-hand.html', 'bp': 'decks/one-baptism.html', 'wr': 'decks/wright-and-the-founders.html', 'as': 'decks/joined-refused-dissolved.html', '7': 'decks/chapter7-linear.html', '8': 'decks/chapter8-linear.html', '9': 'decks/chapter9-linear.html', '10': 'decks/chapter10-linear.html', '11': 'decks/chapter11-linear.html', '12': 'decks/chapter12-linear.html'}[PART]
open(out,'w').write(html)
print("wrote", out)
print("bytes:", len(html), "=", round(len(html)/1048576,2), "MB")
print("sections:", html.count('<section'))
print("frags:", html.count('class="failure frag')+html.count('class="frag healer')+html.count('class="sub frag'))
