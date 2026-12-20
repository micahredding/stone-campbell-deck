# The map-deck builder shared by the chapters: a chapter's slides (built by the Chapter 3 engine with
# PART set) arranged as a spine with side paths, plus whole source documents with every quoted passage
# marked. Each chapter's own build.py holds only its configuration and calls build(cfg).
#   cfg: part, key ('w4'), chapter ('Chapter 4'), title (the engine's <title> text), out, source, built_by,
#        side, sections, docs(between, clean) -> [doc...], short, doc_doors, doc_order(vis, keys) -> [doc index...]
# How the map works, and how to extend it: decks/src/week4map/README.md.
import os, re, json

def build(cfg):
    SIDE, SECTIONS = cfg['side'], cfg['sections']
    os.environ['PART'] = cfg['part']
    src = open('decks/src/week3/build.py').read()
    for line in ("open(out,'w').write(html)", 'print("wrote", out)'):
        assert line in src, line
        src = src.replace(line, 'pass')
    ns = {'__name__': '__main__'}
    exec(compile(src, 'decks/src/week3/build.py', 'exec'), ns)
    html, S, js = ns['html'], ns['S'], ns['js']

    assert all(s.count('class="slide') == 1 for s in S), 'one section per slide expected'
    for i, s in enumerate(S):   # an unclosed tag swallows every later slide, so stop the build instead
        for t in ('section', 'aside'):
            assert s.count('<' + t) == s.count('</' + t + '>'), 'slide %d: unclosed <%s>: %s' % (i + 1, t, re.sub(r'<[^>]+>', ' ', s)[:80])
    assert html.count('<section') == len(S)
    if cfg.get('keep'):   # one deck from a slice of the chapter's slides (e.g. one class session): cfg['keep'](S) -> (first, last), inclusive
        i0, i1 = cfg['keep'](S)
        spans = [m.span() for m in re.finditer(r'<section\b.*?</section>', html, flags=re.S)]   # the slides in page order
        assert len(spans) == len(S)
        for p, q in reversed(spans[:i0] + spans[i1 + 1:]):
            html = html[:p] + html[q:]
        S = S[i0:i1 + 1]
        assert html.count('<section') == len(S)

    if cfg.get('omit'):   # drop single slides by anchor (e.g. a taught deck without its "next week" slide)
        spans = [m.span() for m in re.finditer(r'<section\b.*?</section>', html, flags=re.S)]
        assert len(spans) == len(S)
        gone = [i for i, s in enumerate(S) if any(a in s for a in cfg['omit'])]
        assert len(gone) == len(cfg['omit']), gone
        for k in reversed(gone):
            p, q = spans[k]; html = html[:p] + html[q:]
        S = [s for i, s in enumerate(S) if i not in gone]
        assert html.count('<section') == len(S)

    def find(anchor, after=-1):
        hits = [i for i, s in enumerate(S) if anchor in s and i > after]
        assert hits, 'anchor not found: %r' % anchor
        return hits[0]

    def title(i):
        t = re.sub(r'<aside.*?</aside>', '', S[i], flags=re.S)
        t = re.sub(r'<(style|script)\b.*?</\1>', '', t, flags=re.S)   # CSS in a slide is not its title
        t = re.sub(r'<[^>]+>', ' ', t)
        t = re.sub(r'&(rsquo|lsquo);', "'", t); t = re.sub(r'&(ldquo|rdquo);', '"', t)
        t = re.sub(r'&hellip;', '...', t); t = re.sub(r'&mdash;|&ndash;', '-', t); t = re.sub(r'&\w+;|&#\d+;', ' ', t)
        return re.sub(r'\s+', ' ', t).strip()[:90] or '(black)'

    side_of = [None] * len(S)
    branches = []
    for k, (label, a, b) in enumerate(SIDE):
        i = find(a); j = find(b, i - 1)
        assert j >= i, label
        for x in range(i, j + 1):
            assert side_of[x] is None, 'side paths overlap at slide %d' % x
            side_of[x] = k
        fork = i - 1
        while side_of[fork] is not None: fork -= 1     # the spine slide this hangs from
        branches.append({'label': label, 'fork': fork, 'slides': list(range(i, j + 1))})
    spine = [i for i in range(len(S)) if side_of[i] is None]
    if cfg.get('drop_side'):   # a deck without its side paths (the public copy of a taught chapter): drop them, keep the spine
        drop = {i for i in range(len(S)) if side_of[i] is not None}
        spans = [m.span() for m in re.finditer(r'<section\b.*?</section>', html, flags=re.S)]
        assert len(spans) == len(S)
        for k in sorted(drop, reverse=True):
            p, q = spans[k]; html = html[:p] + html[q:]
        S = [x for i, x in enumerate(S) if i not in drop]
        side_of, branches, spine = [None] * len(S), [], list(range(len(S)))
    if cfg.get('cut'):   # drop a run of spine slides (a taught copy that skipped a stretch): cfg['cut'](S) -> (first, last), inclusive; needs drop_side
        assert cfg.get('drop_side'), 'cut needs drop_side'
        i0, i1 = cfg['cut'](S)
        spans = [m.span() for m in re.finditer(r'<section\b.*?</section>', html, flags=re.S)]
        assert len(spans) == len(S) and 0 <= i0 <= i1 < len(S)
        for p, q in reversed(spans[i0:i1 + 1]):
            html = html[:p] + html[q:]
        S = S[:i0] + S[i1 + 1:]
        assert html.count('<section') == len(S)
        side_of, branches, spine = [None] * len(S), [], list(range(len(S)))
    sections = []
    for label, a in SECTIONS:
        i = find(a)
        assert side_of[i] is None, label
        sections.append({'label': label, 'at': spine.index(i)})


    # ---------- the whole documents, with every quoted passage marked ----------
    # Texts come from the class site (stone-campbell-site/src/documents), the same full texts the
    # deck's quotes were checked against. Each quoted run on a slide is found in its source and
    # wrapped in <mark data-s="slide slide…">; anything that cannot be found is reported below.
    import html as H
    SITE = os.environ.get('SITE', os.path.expanduser('~/projects/stone-campbell-site')) + '/src/documents/'
    def between(path, a, b):
        t = open(SITE + path).read(); i = t.index(a); return t[i:t.index(b, i)]
    def clean(h):
        h = re.sub(r'<aside\b.*?</aside>', '', h, flags=re.S)
        h = re.sub(r'<div class="reading-pull">.*?</div>', '', h, flags=re.S)
        h = re.sub(r'<span[^>]*page-anchor[^>]*></span>', '', h)
        h = re.sub(r'<!--.*?-->', '', h, flags=re.S)
        h = re.sub(r'\s(id|style)="[^"]*"', '', h)
        return h
    DOCS = cfg['docs'](between, clean)
    SHORT, DOC_DOORS = cfg['short'], cfg['doc_doors']

    def norm_map(pieces):
        """normalized letters/digits of all text pieces, with each char's (piece, offset)"""
        n, m = [], []
        for pi, (kind, t) in enumerate(pieces):
            if kind != 'text': continue
            for ci, c in enumerate(t):
                c = c.lower()
                if c.isalnum(): n.append(c); m.append((pi, ci))
        return ''.join(n), m
    def nz(t): return ''.join(c.lower() for c in t if c.isalnum())

    for d in DOCS:
        d['pieces'] = [('tag', x) if x.startswith('<') else ('text', H.unescape(x)) for x in re.split(r'(<[^>]+>)', d['html']) if x]
        d['norm'], d['map'] = norm_map(d['pieces'])
        d['labels'] = {}          # (piece, offset) -> set of slides

    def segments(s):
        vis = re.sub(r'<aside class=notes>.*?</aside>', '', s, flags=re.S)
        out = []
        for q in re.findall(r'&ldquo;(.*?)&rdquo;', vis, flags=re.S):
            q = H.unescape(re.sub(r'<[^>]+>', '', q))
            out += [x for x in re.split(r'…|\.\.\.|\[[^\]]*\]', q) if len(nz(x)) >= 16]
        return out
    def locate(d, seg):
        t = nz(seg); i = d['norm'].find(t)
        if i >= 0: return i, i + len(t)
        for oa in (0, 14, 28):                       # fuzzy: two windows found in order, at about the right distance;
            for ob in (0, 14, 28):                   # shifted inward to step over an OCR slip near either end
                a, b = t[oa:oa + 24], t[len(t) - ob - 24:len(t) - ob]
                if len(a) < 24 or len(b) < 24: continue
                i = d['norm'].find(a)
                while i >= 0:
                    j = d['norm'].find(b, i)
                    if j >= 0 and abs((j + len(b) + ob) - (i - oa) - len(t)) < len(t) * .15: return max(0, i - oa), j + len(b) + ob
                    i = d['norm'].find(a, i + 1)
        return None
    slide_doc, missed, quotes = {}, [], []
    for si, s in enumerate(S):
        vis = re.sub(r'<aside class=notes>.*?</aside>', '', s, flags=re.S)
        K = [d['key'] for d in DOCS]
        order = cfg['doc_order'](vis, K)
        for seg in segments(s):
            for di in order:
                r = locate(DOCS[di], seg)
                if r:
                    for k in range(*r): DOCS[di]['labels'].setdefault(DOCS[di]['map'][k], set()).add(si)
                    quotes.append({'slide': si, 'doc': DOCS[di]['key'], 'text': seg.strip()})
                    slide_doc.setdefault(si, di); break
            else:
                missed.append((si, seg))

    def render_doc(d):
        """emit the document with marks; a space or punctuation mark between two runs quoted by the
        same slides joins them, even across a tag (We <em>will</em>, that…), so a quote reads as one"""
        import bisect
        pos = d['map']
        def lab_at(k): return frozenset(d['labels'].get(pos[k], ())) if 0 <= k < len(pos) else frozenset()
        out = []
        for pi, (kind, t) in enumerate(d['pieces']):
            if kind == 'tag': out.append(t); continue
            run, lab = [], None
            def flush():
                if not run: return
                txt = H.escape(''.join(run), quote=False)
                out.append('<mark data-s="%s">%s</mark>' % (' '.join(map(str, sorted(lab))), txt) if lab else txt)
            for ci, c in enumerate(t):
                if c.isalnum(): l = frozenset(d['labels'].get((pi, ci), ()))
                else:
                    k = bisect.bisect_left(pos, (pi, ci))          # next letter after this char
                    a, b = lab_at(k - 1), lab_at(k)
                    l = a if (a and a == b) else frozenset()
                if l != lab: flush(); run, lab = [], l
                run.append(c)
            flush()
        return ''.join(out)
    docs_out = [{'title': d['title'], 'sub': d['sub'], 'short': SHORT[d['key']], 'html': render_doc(d)} for d in DOCS]
    doc_doors = []
    for label, a, di in DOC_DOORS:
        f = find(a); assert side_of[f] is None, label
        doc_doors.append({'label': label, 'fork': f, 'doc': di})

    link_doors = []   # cfg['link_doors']: (fork anchor, side-path label): open that side path from another spine slide too
    for a, lab in cfg.get('link_doors', []):
        f = find(a); assert side_of[f] is None, lab
        link_doors.append({'fork': f, 'b': [x['label'] for x in branches].index(lab)})
    MAP = {'spine': spine, 'branches': branches, 'sections': sections,
           'titles': [title(i) for i in range(len(S))],
           'docs': docs_out, 'slideDoc': slide_doc, 'docDoors': doc_doors, 'linkDoors': link_doors}

    mjs = open('decks/src/week4map/engine-map.js').read().replace('/*MAP*/null', json.dumps(MAP))
    mjs = mjs.replace("'w4m", "'%sm" % cfg['key']).replace('Chapter 4 &middot; the map', cfg['chapter'] + ' &middot; the map')
    assert js in html
    html = html.replace(js, mjs)
    html = html.replace(cfg['title'] + '</title>', cfg.get('page_title', cfg['title'] + cfg.get('title_extra', '')) + ' &middot; map</title>')
    html = html.replace('</style>', open('decks/src/week4map/map.css').read() + '</style>')
    html = re.sub(r'<div id=hint>.*?</div>',
                  '<div id=hint>&rarr; / space next &middot; &darr; or 1&ndash;3 take a side path &middot; &uarr; back to the spine &middot; z the quote in its document &middot; m map &middot; f fullscreen &middot; p presenter</div>'
                  '<div id=doors></div><div id=crumb></div><div id=ctx></div><div id=map></div><div id=docv></div>', html, flags=re.S)

    out = cfg['out']
    open(out, 'w').write(html)
    # sidecar: the deck's structure for other tools, without the slide or document HTML
    side = {'deck': out, 'source': cfg['source'], 'built_by': cfg['built_by'],
            'slides': [{'index': i, 'n': i + 1, 'title': MAP['titles'][i],
                        'path': 'spine' if side_of[i] is None else SIDE[side_of[i]][0],
                        'doc': DOCS[slide_doc[i]]['key'] if i in slide_doc else None} for i in range(len(S))],
            'spine': spine, 'branches': branches, 'sections': sections,
            'docs': [{'index': k, 'key': d['key'], 'title': re.sub(r'<[^>]+>', '', H.unescape(d['title'])), 'short': H.unescape(SHORT[d['key']])} for k, d in enumerate(DOCS)],
            'doc_doors': doc_doors, 'quotes': quotes,
            'unmatched': [{'slide': si, 'text': seg.strip()} for si, seg in missed]}
    open(out.replace('.html', '.json'), 'w').write(json.dumps(side, indent=1, ensure_ascii=False))
    print('wrote', out)
    print('spine', len(spine), 'slides;', len(branches), 'side paths:',
          ', '.join('%s (%d, off slide %d)' % (b['label'], len(b['slides']), b['fork'] + 1) for b in branches))
    print('quote slides linked to a document:', len(slide_doc), '·', ', '.join('%d→%s' % (k + 1, DOCS[v]['key']) for k, v in sorted(slide_doc.items())))
    for si, seg in missed: print('  NOT FOUND in source, slide %d: %s' % (si + 1, seg.strip()[:100]))
