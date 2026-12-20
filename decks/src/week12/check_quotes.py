# Check every on-screen quotation in Chapter 12 against its source text, with the quote standard's tool
# (agent-framework/tools/quote_check.py; agent-framework/QUOTES.md). Each quote slide carries data-chk=<key>.
#   python3 decks/src/week9/check_quotes.py [DB] [QUOTE_CHECK]
import html, os, re, subprocess, sys, importlib.util
H = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(H, '..', '..', '..'))
DB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, '..', 'stone-campbell-database')
QC = sys.argv[2] if len(sys.argv) > 2 else os.path.join(ROOT, '..', 'agent-framework', 'tools', 'quote_check.py')
X = os.path.join(DB, '91 Extracted Text'); P = os.path.join(X, 'Primary Periodicals'); U = os.path.join(X, 'Universalism Sources (2026-11-24)')
W = os.path.join(X, 'Worship Kept from the People (2026-12-02)'); T = os.path.join(H, 'texts')
SC = os.path.join(X, 'Story Candidates (2026-12-07)'); TD = os.path.join(SC, 'Three Democratizations')
SRC = {
    'hay': os.path.join(X, 'Early History of the Disciples in the Western Reserve (A. S. Hayden 1875).txt'),
    'lam1': os.path.join(X, 'Memoirs of Isaac Errett vol 1 (J. S. Lamar 1893).md'),
    'lam2': os.path.join(X, 'Memoirs of Isaac Errett vol 2 (J. S. Lamar 1893).md'),
    'davi': os.path.join(X, 'History of the Presbyterian Church in Kentucky (Robert Davidson 1847) RAW OCR.txt'),
    'keach': os.path.join(W, "Keach, The Breach Repaired in God's Worship (1691, EEBO-TCP A47407).txt"),
    'marl': os.path.join(W, 'Marlow, Prelimited Forms of Praising God (1691, EEBO-TCP B04474).txt'),
    'wd': os.path.join(T, 'westminster-1645-singing.txt'),
    'walt': os.path.join(T, 'walter-1721-preface.txt'),
    'pius': os.path.join(W, 'Pius X, Tra le sollecitudini (1903, English, Adoremus).txt'),
    'jew': os.path.join(TD, '12 Jewel to Peter Martyr 5 March 1560 (Zurich Letters 1st series p71).txt'),
    'tyn': os.path.join(TD, '02 Tyndale, Preface to the Five Books of Moses 1530 (Parker Soc Doctrinal Treatises p392-394).txt'),
    'inj': os.path.join(TD, '03 Royal Injunctions 1538, 1547, 1559 (Gee and Hardy 1896).txt'),
    'bcp': os.path.join(TD, '04 Book of Common Prayer 1549 - Preface and Matins rubrics (justus).txt'),
    'luth': os.path.join(TD, '07 Luther to Lang 1521 and to Spalatin 1523-24 (Smith and Jacobs vol 2).txt'),
    'wes': os.path.join(TD, '15 Wesley, Collection of Hymns 1780 Preface and Directions for Singing (Select Hymns 1770).txt'),
    'hatch': os.path.join(TD, '22 Hatch, Democratization of American Christianity 1989 - short excerpts (archive.org search-inside snippets).txt'),
    'king': os.path.join(TD, "24 King, Why We Can't Wait 1964 - freedom songs, ch 4 p 61 (excerpt).txt"),
    'reag': os.path.join(TD, '25 Reagon, Black Music in Our Hands 1977 (excerpt).txt'),
    'scr': os.path.join(TD, '27 Scripture - Eph 5.19, Col 3.16, 1 Cor 14.26 (KJV and ASV).txt'),
    'kw': os.path.join(SC, 'Hymn for the Kingswood Colliers (Wesley, Hymns and Sacred Poems 1740, pp. 104-107) excerpt.txt'),
    'scott39': os.path.join(SC, 'Walter Scott, Hymn Book Preface (1839).txt'),
    'ct25': os.path.join(SC, 'CT 2025 Lu Xiaomin Canaan Hymns (excerpts).txt'),
    'wil': os.path.join(X, 'Life of Elder John Smith (Williams 1870, archive.org text).md'),
    'ga09': os.path.join(P, 'Gospel Advocate', 'Gospel Advocate 1909.md'),
    'ga99': os.path.join(P, 'Gospel Advocate', 'Gospel Advocate 1899.md'),
    'ps100': os.path.join(TD, '34 Hawaiian Hymnal 1862 - All people that on earth do dwell, No 133, standard 19th-c form with doxology.txt'),
    'mh30': os.path.join(P, 'Millennial Harbinger', 'Millennial Harbinger 1830.md'),
    'mh44': os.path.join(P, 'Millennial Harbinger', 'Millennial Harbinger 1844.md'),
    'mh64': os.path.join(P, 'Millennial Harbinger', 'Millennial Harbinger 1864.md'),
    'cm28': os.path.join(P, 'Christian Messenger', 'Christian Messenger Volume 3 (1828).md'),
    'mh61': os.path.join(T, 'errett-mh1861-p559.txt'),
    'w07': os.path.join(T, 'watts1707.txt'),
    'w19': os.path.join(T, 'watts1719.txt'),
    'laod': os.path.join(T, 'laod15.txt'),
    'thur': os.path.join(T, 'thurston-elevation-1909.txt'),
    'ivi': os.path.join(T, 'ivimey-1814-vol2-maze-pond.txt'),
    'usccb': os.path.join(T, 'usccb-sing-to-the-lord-2007.txt'),
    # added for the rebuild to outline v4 (2026-12-14)
    'mald': os.path.join(T, 'maldon-c1538.txt'),
    'mh33': os.path.join(T, 'campbell-mh1833-p350.txt'),
    'jane': os.path.join(T, 'jane-mckeever-1854.txt'),
    'mh37': os.path.join(P, 'Millennial Harbinger', 'Millennial Harbinger 1837.md'),
    'sc': os.path.join(TD, '35 Vatican II, Sacrosanctum Concilium 1963 (vatican.va English).txt'),
    'rich': os.path.join(X, 'Memoirs of Alexander Campbell Volumes 1-2 (Richardson, archive.org memoirsofalexand12rich).txt'),
    'da': os.path.join(X, 'declaration-and-address-1809_fulltext.md'),
    'lw': os.path.join(X, 'last-will-and-testament-springfield-presbytery.md'),
    # added for the open questions (2026-12-15)
    'cb4': os.path.join(P, 'Christian Baptist', 'Christian Baptist Volume 4.md'),
    'conk': os.path.join(X, "Cane Ridge - America's Pentecost (Conkin).md"),
    'hay15': os.path.join(X, 'Eschatology Sources (2026-11-09)', 'haynes1915.md'),
    'jhg': os.path.join(X, 'Manifesto Evidence (2026-12-08)', 'garrison-1891', 'Garrison, Lessons from Our Past Experience (1891) ch17 - proofread against page images.md'),
    'fvp': os.path.join(P, 'Millennial Harbinger', 'Faith versus Philosophy Exchange (1857-1858).md'),
    'err': os.path.join(T, 'errett-our-position-young1904.txt'),
    'ga08': os.path.join(T, 'lipscomb-ga1908-p56.txt'),
    'ga07': os.path.join(T, 'lipscomb-ga1907-p457.txt'),
    'hol88': os.path.join(T, 'holman-ga1888-aug1.txt'),
    'hol88b': os.path.join(T, 'holman-ga1888-oct10.txt'),
    'sc92': os.path.join(T, 'lipscomb-ga1892-nov17-sand-creek.txt'),
    'dl88': os.path.join(T, 'lipscomb-ga1888-nov21.txt'),
    'cr44': os.path.join(X, 'Campbell-Rice Debate 1844 (debatebetweenrev00camp).txt'),
    'lima': os.path.join(T, 'lima-1982-excerpts.txt'),
    # added 2026-12-18 (the split research push)
    'ferg': os.path.join(X, 'The Encyclopedia of the Stone-Campbell Movement (Douglas A. Foster).md'),
    'ce07': os.path.join(P, 'Christian-Evangelist', 'Christian-Evangelist vol 44 1907 alt scan (archive.org christianevange44unse, OCR).txt'),
    'cas01': os.path.join(T, 'cassius-ce1901-p1301.txt'),
    'mcg98': os.path.join(T, 'mcgarvey-ga1898-p60.txt'),
    'cent09': os.path.join(X, 'Division Sources (2026-12-18)', 'Centennial Convention Report (Standard 1909, archive.org centennialconven0000disc, OCR).txt'),
    'conf00': os.path.join(T, 'confession-2000-stone-campbell-dialogue.txt'),
}
spec = importlib.util.spec_from_file_location('w12', os.path.join(H, 'slides.py')); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
bad = 0
def items(s):
    # a quote slide (data-chk on the section), or a paired slide (data-chk on each quotation)
    pairs = re.findall(r'<span class=q data-chk="([^"]+)">(.*?)</span></p>', s, re.S)
    if pairs: return pairs
    k = re.search(r'data-chk="([^"]+)"', s)
    if not k: return []
    return [(k.group(1), re.search(r'<span class=q>(.*?)</span></p>', s, re.S).group(1))]
for i, s in enumerate(m.S, 1):
  for k, q in items(s):
      q = html.unescape(re.sub(r'<[^>]+>', '', q)).strip().strip('“”"').replace('…', '...')
      if k not in SRC:
          print('%3d  SKIP  (borrowed slide, checked in its own chapter: %s)  %s' % (i, k, q[:60])); continue
      if k == 'none':
          print('%3d  SKIP  (checked by eye; see notes)  %s' % (i, q[:70])); continue
      r = subprocess.run([sys.executable, QC, q, SRC[k], '--context', '8'], capture_output=True, text=True)
      v = (r.stdout.strip().split('\n') or [''])[0].split(':')[0]
      ok = v in ('EXACT', 'ELLIPSIS')
      diff = [l.strip() for l in r.stdout.split('\n') if 'DIFFERENCE' in l]
      bad += not ok
      print('%3d  %-9s %-7s %s' % (i, v, k, q[:70]))
      for d in ([] if ok else diff): print('            ' + d[:150])
print('\n%d not exact' % bad)
