#!/usr/bin/env python3
# Edit mode: change a chapter's slide text by clicking on it in the page.
#   python3 decks/edit.py 11        -> opens http://localhost:8011/decks/chapter11.html
# In the page: Esc (or e) starts editing the slide on screen; Esc again saves; the deck rebuilds and reloads.
# How it works and what it will not do: decks/EDIT_MODE.md.
#
# Two locks keep every other deck safe:
#   1. Only the chapter's own slide file can be written (CHAPTERS below). Taught chapters are not listed, and
#      text that lives in another chapter's file (a borrowed slide) is never changed; it goes to the review list.
#   2. After each save the server rebuilds and asks git what changed. If anything outside the chapter's own
#      files changed, every file is put back and nothing is committed.
# Quotations are never changed here: an edit inside a quotation goes to the review list (EDITS_PENDING.md),
# to be checked against its source (the quote standard) before it reaches a slide.
import argparse, datetime, hashlib, html as H, http.server, json, os, re, subprocess, sys, threading, webbrowser

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)

# Lock 1. Only chapters not yet taught. Add a chapter here when its deck is started; take it out once it is taught.
CHAPTERS = {
    '11': {'src': 'decks/src/week11/slides.py', 'build': ['decks/src/week11map/build.py'],
           'out': 'decks/chapter11.html', 'queue': 'decks/src/week11/EDITS_PENDING.md', 'also': [],
           # Micah's local research copy (gitignored, never pushed), also editable: same slides, plus Benedict's text (Micah, 2026-12-12)
           'research': 'decks/chapter11-research.html'},
    '12': {'src': 'decks/src/week12/slides.py', 'build': ['decks/src/week12/build_sources.py', 'decks/src/week12map/build.py'],
           'out': 'decks/chapter12.html', 'queue': 'decks/src/week12/EDITS_PENDING.md', 'also': ['decks/src/week12/sources/']},
}
CLIENT = 'decks/src/edit/edit.js'

# ---------- the slide file as the page shows it ----------
ENT = re.compile(r'&(#\d+|#x[0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*);')
def decode(src):
    """the text with entities read as the characters they show; spans[k] = the source span of character k"""
    out, spans, i = [], [], 0
    while i < len(src):
        m = ENT.match(src, i) if src[i] == '&' else None
        if m:
            ch = H.unescape(m.group(0))
            if len(ch) == 1 and ch != m.group(0):
                out.append(norm(ch)); spans.append((i, m.end())); i = m.end(); continue
        out.append(norm(src[i])); spans.append((i, i + 1)); i += 1
    return ''.join(out), spans
def norm(t): return t.replace(' ', ' ')
def hits(hay, w):
    r, i = [], hay.find(w)
    while i >= 0: r.append(i); i = hay.find(w, i + 1)
    return r

def changed_part(old, new):
    p = 0
    while p < min(len(old), len(new)) and old[p] == new[p]: p += 1
    s = 0
    while s < min(len(old), len(new)) - p and old[-1 - s] == new[-1 - s]: s += 1
    return p, s

def string_ranges(src):
    """the source spans of the file's string literals: slide text lives there, never in comments or code"""
    import io, tokenize
    starts = [0]
    for line in src.splitlines(keepends=True): starts.append(starts[-1] + len(line))
    kinds = {tokenize.STRING} | ({tokenize.FSTRING_MIDDLE} if hasattr(tokenize, 'FSTRING_MIDDLE') else set())
    out = []
    for t in tokenize.generate_tokens(io.StringIO(src).readline):
        if t.type in kinds:
            out.append((starts[t.start[0] - 1] + t.start[1], starts[t.end[0] - 1] + t.end[1]))
    return out

def locate(text, old, new, ctx=(), instr=lambda a, b: True, pick=None):
    """where in the decoded file the change goes: (start, end) of the old changed part, or a reason it cannot be placed,
    or ('choose', [starts]) when it is in more than one place and the slide's other words do not settle which.
    Only text inside string literals counts. Starts with the whole old text as context and trims both ends (a helper
    may add a bullet or a label around it), keeping at least 6 characters of context, until it is found."""
    p, s = changed_part(old, new)
    L = len(old); a, b = p, L - s
    lo, hi = 0, L
    while True:
        w = old[lo:hi]
        h = [x for x in hits(text, w) if instr(x, x + len(w))] if hi > lo else []
        if len(h) == 1: return h[0] + (a - lo), h[0] + (b - lo)
        if len(h) > 1:
            starts = [x + (a - lo) for x in h]
            if pick in starts: return pick, pick + (b - a)
            # the slide's other words: the occurrence nearest them, if one is clearly nearest
            near = [y for c in ctx if len(c) >= 12 and c not in old and old not in c
                    for y in hits(text, c) if instr(y, y + len(c))]
            if near:
                d = [min(abs(y - x) for y in near) for x in h]
                best = min(d)
                if d.count(best) == 1 and best < 6000:
                    x = h[d.index(best)]; return x + (a - lo), x + (b - lo)
            return ('choose', starts)
        if (lo, hi) == (a, b) or (a - lo) + (hi - b) <= 6: return None
        lo, hi = min(a, lo + 1), max(b, hi - 1)

def choice(src, spans, x, n):
    """one place an ambiguous text occurs: its line number and the line, for the page to show"""
    s0 = spans[x][0]
    line = src.count('\n', 0, s0) + 1
    ls = src.rfind('\n', 0, s0) + 1; le = src.find('\n', s0); le = len(src) if le < 0 else le
    t = H.unescape(re.sub(r'<[^>]+>', ' ', src[ls:le])).strip()
    return {'pick': x, 'line': line, 'snippet': re.sub(r'\s+', ' ', t)[:110]}

def inside_quote(old, new):
    p, s = changed_part(old, new)
    mid = old[p:len(old) - s] + new[p:len(new) - s]
    return '“' in mid or '”' in mid or old[:p].count('“') > old[:p].count('”')

ENC = {'’': '&rsquo;', '‘': '&lsquo;', '“': '&ldquo;', '”': '&rdquo;', '—': '&mdash;',
       '–': '&ndash;', '…': '&hellip;', "'": '&rsquo;', '"': '&quot;', ' ': ' ', '\n': ' '}
def as_shown(t):   # the text as the rebuilt page will show it (encode() turns ' into a curly apostrophe)
    return t.replace("'", '\u2019').replace('\u00a0', ' ').replace('\n', ' ')
def encode(t):
    t = t.replace('\\', '\\\\').replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')
    return ''.join(ENC.get(c, c) for c in t)

DEC = {}
def other_home(old):
    """the other slide file that holds this text, if any (a borrowed slide)"""
    w = max(re.split(r'\s{2,}|•', old), key=len).strip()[:60]
    if len(w) < 8: return None
    for dp, _, fs in os.walk('decks/src'):
        for f in fs:
            if f.endswith('.py'):
                p = os.path.join(dp, f)
                if p != CH['src'] and w in DEC.setdefault(p, decode(open(p, encoding='utf-8').read())[0]): return p
    return None

# ---------- lock 2: what git sees ----------
def snapshot():
    r = subprocess.run(['git', 'status', '--porcelain', '-uall', '-z'], capture_output=True, check=True).stdout.decode()
    snap = {}
    for e in r.split('\0'):
        if len(e) > 3:
            p = e[3:]
            snap[p] = hashlib.sha1(open(p, 'rb').read()).hexdigest() if os.path.isfile(p) else 'gone'
    return snap
def notes_path(): return os.path.join(os.path.dirname(CH['src']), 'NOTES_FOR_CLAUDE.md')
def allowed(p):
    return p in (CH['src'], CH['out'], CH['out'].replace('.html', '.json'), CH['queue'], notes_path()) or any(p.startswith(a) for a in CH['also'])

def keep(paths):
    return {p: open(p, 'rb').read() if os.path.exists(p) else None for p in paths}
def put_back(saved):
    for p, b in saved.items():
        if b is None:
            if os.path.exists(p): os.remove(p)
        else: open(p, 'wb').write(b)

def on_slide(n):
    h = open(CH['out'], encoding='utf-8').read()
    secs = re.findall(r'<section\b.*?</section>', h, flags=re.S)
    if not isinstance(n, int) or not 1 <= n <= len(secs): return ''
    return norm(H.unescape(re.sub(r'<[^>]+>', '', secs[n - 1])))

def build():
    for b in CH['build']:
        r = subprocess.run([sys.executable, b], capture_output=True, text=True, timeout=600)
        if r.returncode: return (r.stderr or r.stdout).strip().splitlines()[-6:]
    return None

def queue(slide, title, items):
    if not items: return
    new = not os.path.exists(CH['queue'])
    with open(CH['queue'], 'a', encoding='utf-8') as f:
        if new:
            f.write('# Edits waiting for review (Chapter %s)\n\nMade in the page (decks/edit.py) and not applied: quotations, '
                    'and text the server could not place safely. Apply by hand (check quotations against their source), '
                    'then delete the entry.\n' % ARGS.chapter)
        for e, why in items:
            f.write('\n## Slide %s: %s\n\n%s, %s. Why not applied: %s.\n\n- Was: %s\n- Now: %s\n'
                    % (slide, title, datetime.datetime.now().strftime('%Y-%m-%d %H:%M'), 'notes' if e.get('notes') else 'slide text',
                       why, e['old'].strip(), e['new'].strip()))

# ---------- notes to Claude: requests in words ("make this text larger"), for a Claude session to carry out ----------
NOTE_HEAD = ('# Notes for Claude (Chapter %s)\n\n'
             'Written in the page (edit mode, "Note to Claude"). For a Claude session working on this chapter: carry out each '
             'open note, following CLAUDE.md (quotations still follow the quote standard; ask Micah when a note is unclear), '
             'then mark it done in place, keeping it: `- [x] ... (done YYYY-MM-DD, commit abc1234: what you did)`. '
             'Slide numbers are as they were when the note was written; the title and the selected words find the slide if it moved.\n')
OPEN = re.compile(r'^- \[ \] \*\*Slide (\d+)\*\*(.*)$', re.M)
def open_notes():
    p = notes_path()
    return [{'slide': int(m.group(1)), 'line': ('Slide ' + m.group(1) + m.group(2)).replace('**', '')}
            for m in OPEN.finditer(open(p, encoding='utf-8').read())] if os.path.exists(p) else []
def add_note(req):
    text = re.sub(r'\s*\n\s*', ' / ', (req.get('text') or '').strip())[:3000]
    if not text: return {'error': 'The note is empty.'}
    slide, title = req.get('slide'), re.sub(r'\s+', ' ', req.get('title') or '').strip()[:80]
    sel = re.sub(r'\s+', ' ', req.get('sel') or '').strip()[:300]
    p = notes_path()
    dirty = os.path.exists(p) and subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', p]).returncode != 0
    with open(p, 'a', encoding='utf-8') as f:
        if f.tell() == 0: f.write(NOTE_HEAD % ARGS.chapter + '\n')
        f.write('- [ ] **Slide %s** · %s · %s%s: %s\n' % (slide, title or '(untitled)', datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
                                                        ' · about “%s”' % sel if sel else '', text))
    res = {'ok': True, 'notes': open_notes()}
    if ARGS.no_commit: res['commit'] = 'not committed (--no-commit)'
    elif dirty: res['commit'] = 'saved, not committed: the notes file had other uncommitted changes'
    else:
        subprocess.run(['git', 'add', '--', p], check=True)
        r = subprocess.run(['git', 'commit', '-q', '-m', 'Chapter %s: note to Claude on slide %s (%s)' % (ARGS.chapter, slide, text[:60]), '--', p],
                           capture_output=True, text=True)
        res['commit'] = 'committed' if r.returncode == 0 else 'saved, commit failed: ' + (r.stderr or r.stdout).strip()[:200]
    return res

LOCK = threading.Lock()
def save(req):
    slide, title = req.get('slide'), (req.get('title') or '')[:80]
    src = open(CH['src'], encoding='utf-8').read()
    text, spans = decode(src)
    rng = string_ranges(src)
    def instr(da, db):
        if db <= da or db > len(spans): return False
        s0, s1 = spans[da][0], spans[db - 1][1]
        return any(r0 <= s0 and s1 <= r1 for r0, r1 in rng)
    plan, held, ask = [], [], []
    ctx = [norm(c) for c in req.get('ctx', []) if len(c.strip()) >= 12]
    borrowed = None
    if ctx and not any(c in text for c in ctx):   # none of this slide's words are in this chapter's file: a borrowed slide
        borrowed = next((h for h in map(other_home, sorted(ctx, key=len, reverse=True)) if h), 'another file')
    for e in req.get('edits', []):
        old, new = norm(e.get('old', '')), norm(e.get('new', ''))
        if old == new: continue
        if borrowed:
            held.append((e, 'this slide comes from %s (another chapter&rsquo;s file), which edit mode never changes; to change it here, ask for the slide to be copied into this chapter' % borrowed)); continue
        if e.get('qzone') or inside_quote(old, new):
            held.append((e, 'a quotation; check it against its source first')); continue
        if '%' in new and '%' not in old:
            held.append((e, 'a % sign can break the slide code')); continue
        r = locate(text, old, new, ctx, instr, e.get('pick'))
        if isinstance(r, tuple) and r[0] == 'choose':   # ask in the page which one (not queued: the page waits for the answer)
            ask.append({'edit': e, 'text': e['new'][:80], 'choices': [choice(src, spans, x, len(old)) for x in r[1]]}); continue
        if not isinstance(r, tuple):
            home = None if r else other_home(old)
            held.append((e, r or ('it lives in %s, another chapter&rsquo;s file, which edit mode never changes' % home if home
                                  else 'not found as written in the slide file (a helper builds it)'))); continue
        p, s = changed_part(old, new)
        a, b = r
        s0 = spans[a][0] if a < len(spans) else len(src)
        s1 = spans[b - 1][1] if b > a else s0
        plan.append((s0, s1, encode(new[p:len(new) - s]), dict(e, _w=as_shown(new[max(0, p - 12):len(new) - s + 12]))))
    plan.sort(key=lambda x: x[0], reverse=True)
    ok, last = [], None
    for s0, s1, t, e in plan:
        if last is not None and s1 > last: held.append((e, 'overlaps another edit on this slide')); continue
        ok.append((s0, s1, t)); last = s0
    for s0, s1, t in ok: src = src[:s0] + t + src[s1:]

    msg = {'saved': len(ok), 'held': [{'text': e['new'][:80], 'why': w} for e, w in held], 'ask': ask, 'reload': False}
    if not ok:
        queue(slide, title, held); return msg
    try: compile(src, CH['src'], 'exec')
    except SyntaxError as x:
        queue(slide, title, held + [(e, 'the change broke the slide code (%s)' % x.msg) for *_, e in plan])
        return dict(msg, saved=0, error='The change would break the slide file. Nothing saved; it is on the review list.')
    dirty = subprocess.run(['git', 'diff', '--quiet', 'HEAD', '--', CH['src']]).returncode != 0
    before = snapshot()
    saved = keep([CH['src'], CH['out'], CH['out'].replace('.html', '.json'), CH['queue']] +
                 [os.path.join(a, f) for a in CH['also'] if os.path.isdir(a) for f in os.listdir(a)])
    open(CH['src'], 'w', encoding='utf-8').write(src)
    err = build()
    if err:
        put_back(saved)
        hint = (' This slide’s words are used as an anchor in the chapter’s map build; give the slide a data-a marker '
                '(see decks/EDIT_MODE.md) and edit again.' if any('anchor not found' in x for x in err) else '')
        return dict(msg, saved=0, error='The build failed; nothing saved.' + hint + ' ' + ' / '.join(err))
    shown = on_slide(slide)   # the new words must now be on that slide, or the edit landed somewhere else
    missing = [e for s0, s1, t, e in plan if (s0, s1, t) in ok and e['_w'].strip() and e['_w'] not in shown]
    if missing:
        put_back(saved)
        queue(slide, title, held + [(e, 'it could not be placed on this slide with certainty') for *_, e in plan])
        return dict(msg, saved=0, held=msg['held'] + [{'text': e['new'][:80], 'why': 'it could not be placed on this slide with certainty'} for e in missing],
                    error='Nothing saved; the edits are on the review list.')
    queue(slide, title, held)
    after = snapshot()
    bad = sorted(p for p in set(before) | set(after) if before.get(p, 'clean') != after.get(p, 'clean') and not allowed(p))
    if bad:   # lock 2
        put_back(saved)
        return dict(msg, saved=0, error='Lock 2: the rebuild also changed %s. Your edit is undone and nothing is committed; those files are left for you to look at (another session may be working on them).' % ', '.join(bad[:5]))
    msg['reload'] = True
    if ARGS.no_commit: msg['commit'] = 'not committed (--no-commit)'
    elif dirty: msg['commit'] = 'saved, not committed: %s had other uncommitted changes' % CH['src']
    else:
        paths = [p for p in (CH['src'], CH['out'], CH['out'].replace('.html', '.json'), CH['queue']) if os.path.exists(p)]
        subprocess.run(['git', 'add', '--'] + paths, check=True)
        r = subprocess.run(['git', 'commit', '-q', '-m', 'Chapter %s: text edited in the page, slide %s (%s)' % (ARGS.chapter, slide, re.sub(r'\s+', ' ', title)[:60]),
                            '--'] + paths, capture_output=True, text=True)
        msg['commit'] = 'committed' if r.returncode == 0 else 'saved, commit failed: ' + (r.stderr or r.stdout).strip()[:200]
    return msg

class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
    def end_headers(self):
        self.send_header('Cache-Control', 'no-store'); super().end_headers()
    def do_GET(self):
        path = self.path.split('?')[0].split('#')[0]
        if path == '/__edit/notes':
            body = json.dumps(open_notes()).encode()
            self.send_response(200); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body); return
        if path == '/':
            self.send_response(302); self.send_header('Location', '/' + CH['out']); self.end_headers(); return
        page = CH['out']
        if CH.get('research') and path == '/' + CH['research'] and os.path.exists(CH['research']): page = CH['research']
        if path in ('/' + page, '/__edit/edit.js'):
            if path == '/__edit/edit.js':
                body, ctype = open(CLIENT, 'rb').read(), 'text/javascript'
            else:
                h = open(page, encoding='utf-8').read()
                i = h.rfind('</html>'); i = len(h) if i < 0 else i
                h = h[:i] + '<script>window.EDIT_CHAPTER=%s</script><script src="/__edit/edit.js"></script>' % json.dumps(ARGS.chapter) + h[i:]
                body, ctype = h.encode('utf-8'), 'text/html; charset=utf-8'
            self.send_response(200); self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(body)))
            self.end_headers(); self.wfile.write(body); return
        return super().do_GET()
    def do_POST(self):
        origin = self.headers.get('Origin', '')
        if self.path not in ('/__edit/save', '/__edit/note') or origin not in ('http://localhost:%d' % ARGS.port, 'http://127.0.0.1:%d' % ARGS.port):
            self.send_error(403); return
        req = {}
        try:
            req = json.loads(self.rfile.read(int(self.headers.get('Content-Length', 0))))
            with LOCK: res = save(req) if self.path == '/__edit/save' else add_note(req)
        except Exception as x:
            res = {'saved': 0, 'held': [], 'error': 'Server error: %r' % x}
        print('slide %s: %s' % (req.get('slide', '?'), res), flush=True)
        body = json.dumps(res).encode()
        self.send_response(200); self.send_header('Content-Type', 'application/json'); self.send_header('Content-Length', str(len(body)))
        self.end_headers(); self.wfile.write(body)

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description='Edit a chapter deck’s text in the page.')
    ap.add_argument('chapter', choices=sorted(CHAPTERS), help='a chapter not yet taught')
    ap.add_argument('--port', type=int)
    ap.add_argument('--no-commit', action='store_true', help='save and rebuild, but leave committing to you')
    ap.add_argument('--no-build', action='store_true', help='skip the build at start')
    ap.add_argument('--no-open', action='store_true', help='do not open the browser')
    ap.add_argument('--research', action='store_true', help='open the local research copy (Chapter 11) instead of the deck')
    ARGS = ap.parse_args()
    ARGS.port = ARGS.port or 8000 + int(ARGS.chapter)
    CH = CHAPTERS[ARGS.chapter]
    if not ARGS.no_build:
        print('building Chapter %s…' % ARGS.chapter, flush=True)
        e = build()
        if e: sys.exit('build failed:\n' + '\n'.join(e))
    url = 'http://localhost:%d/%s' % (ARGS.port, CH['research'] if ARGS.research and CH.get('research') else CH['out'])
    try: srv = http.server.ThreadingHTTPServer(('127.0.0.1', ARGS.port), Handler)
    except OSError:   # the port is taken: if by an older edit server (say, one started before an update), replace it
        import signal, time
        pids = subprocess.run(['lsof', '-t', '-iTCP:%d' % ARGS.port, '-sTCP:LISTEN'], capture_output=True, text=True).stdout.split()
        old = [p for p in pids if 'decks/edit.py' in subprocess.run(['ps', '-o', 'command=', '-p', p], capture_output=True, text=True).stdout]
        if not pids or len(old) != len(pids):
            sys.exit('Port %d is in use by another program. Try: python3 decks/edit.py %s --port %d' % (ARGS.port, ARGS.chapter, ARGS.port + 100))
        for p in old: os.kill(int(p), signal.SIGTERM)
        print('Stopped the older edit server on port %d (PID %s); starting this one.' % (ARGS.port, ', '.join(old)), flush=True)
        for _ in range(50):
            time.sleep(.1)
            try: srv = http.server.ThreadingHTTPServer(('127.0.0.1', ARGS.port), Handler); break
            except OSError: pass
        else: sys.exit('The older edit server did not stop; close its terminal, then run this again.')
    print('Edit mode for Chapter %s: %s\nEsc (or e) on a slide to edit it; Esc again saves. Ctrl-C here to stop.' % (ARGS.chapter, url), flush=True)
    if not ARGS.no_open: webbrowser.open(url)
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
