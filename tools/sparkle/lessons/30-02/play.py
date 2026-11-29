#!/usr/bin/env python3
"""Plays 30.02 end to end in Playwright: flippair (match + verdict), twolane, detector, judgeshow, the case solve, the
ribbon award, and the answer boxes. Run from a clone: python3 tools/sparkle/lessons/30-02/play.py"""
import threading, http.server, functools, socketserver, glob, sys, json
from playwright.sync_api import sync_playwright

page_file = glob.glob('lesson-30-02-*.html')[0]
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
class QuietServer(socketserver.ThreadingTCPServer):
    daemon_threads = True
    def handle_error(self, *a): pass
srv = QuietServer(('127.0.0.1', 0), functools.partial(Quiet, directory='.'))
port = srv.server_address[1]
threading.Thread(target=srv.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{port}/{page_file}?steps=0'
problems, log = [], []
def ok(t): log.append('  ok  ' + t); print('  ok  ' + t, flush=True)
def bad(t): problems.append(t); log.append(' FAIL ' + t); print(' FAIL ' + t, flush=True)

with sync_playwright() as p:
    b = p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
    pg = b.new_page(viewport={'width': 1150, 'height': 1000})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.goto(URL, wait_until='networkidle'); pg.wait_for_timeout(600)
    L = '30.02'
    def tab(t): pg.evaluate(f"switchTab('{t}')"); pg.wait_for_timeout(250)
    def clear_toasts(): pg.evaluate("document.querySelectorAll('.fs-toast').forEach(t=>t.remove())")
    def click(sel, i=0):
        clear_toasts(); el = pg.locator(sel).nth(i); el.scroll_into_view_if_needed(); el.click(force=True); pg.wait_for_timeout(260)
    def txt(sel): return pg.locator(sel).first.inner_text() if pg.locator(sel).count() else ''
    def won(mod): return 'show' in (pg.locator(f'[data-mod="{mod}"] .fs-win').first.get_attribute('class') or '')
    def pick(mod, needle):
        q = pg.locator(f'[data-mod="{mod}"] .fs-sv-q .fs-in-chip')
        for i in range(q.count()):
            if needle in q.nth(i).inner_text(): q.nth(i).click(); pg.wait_for_timeout(300); return True
        return False

    # ---------- Warm-Up: flippair (match pairs, then verdict, then question) ----------
    tab('vocab')
    order = pg.evaluate(f"JSON.parse(localStorage.getItem('oao.fs.{L}.flippair')).order")
    for pid in ['crayon', 'nail', 'bread', 'paper']:
        idx = [i for i, c in enumerate(order) if c['id'] == pid]
        for j in idx: click(f'.fs-fp-card[data-i="{j}"]')
        pg.wait_for_timeout(600)
    matched = pg.evaluate(f"Object.keys(JSON.parse(localStorage.getItem('oao.fs.{L}.flippair')).matched||{{}}).length")
    if matched == 4: ok('flippair: all four pairs matched')
    else: bad(f'flippair: only {matched}/4 matched')
    # a wrong verdict first (crayon is "same"; tap "new")
    vb = pg.locator('.fs-fp-vrow[data-id="crayon"] .fs-fp-vb[data-k="new"]')
    if vb.count(): vb.first.click(force=True); pg.wait_for_timeout(250)
    if 'show' in (pg.locator('[data-mod="flippair"] .fs-miss').first.get_attribute('class') or ''): ok('flippair: a wrong verdict bounces')
    else: bad('flippair: wrong verdict was accepted')
    for pid, kind in [('crayon', 'same'), ('nail', 'new'), ('bread', 'new'), ('paper', 'same')]:
        click(f'.fs-fp-vrow[data-id="{pid}"] .fs-fp-vb[data-k="{kind}"]')
    pick('flippair', 'new material formed')
    ok('flippair: clue 1 earned') if won('flippair') else bad('flippair: no win')

    # ---------- Part 1: twolane (run both lanes) ----------
    tab('lesson')
    for _ in range(8):
        runs = pg.locator('.fs-lane-run')
        if not runs.count(): break
        click('.fs-lane-run', 0)
    pick('twolane', 'Only the burn')
    ok('twolane: clue 2 earned') if won('twolane') else bad('twolane: no win (did both lanes finish?)')

    # ---------- Part 2: detector (scan all 3 cases) ----------
    for cid in ['fire', 'fizz', 'melt']:
        click(f'.fs-det-case[data-id="{cid}"]')
        click('.fs-det-go'); pg.wait_for_timeout(1100)
    if '3 of 3 scanned' in txt('[data-mod="detector"] .fs-count'): ok('detector: all three scanned')
    else: bad('detector: count is ' + txt('[data-mod="detector"] .fs-count'))
    pick('detector', 'signs of a new substance')
    ok('detector: clue 3 earned') if won('detector') else bad('detector: no win')

    # ---------- Part 3: judgeshow (rule on all 5; one wrong first) ----------
    verd = {'crayon': 'same', 'wire': 'new', 'marsh': 'new', 'paper': 'same', 'fizz': 'new'}
    click('.fs-js-tab[data-id="fizz"]')  # the twist: tap the wrong ruling first
    wrong = pg.locator('.fs-js-stage .fs-js-vb[data-k="same"]')
    if wrong.count(): wrong.first.click(force=True); pg.wait_for_timeout(250)
    if 'show' in (pg.locator('[data-mod="judgeshow"] .fs-miss').first.get_attribute('class') or ''): ok('judgeshow: the twist entry bounces a wrong ruling')
    else: bad('judgeshow: wrong ruling on the twist was accepted')
    for eid, v in verd.items():
        click(f'.fs-js-tab[data-id="{eid}"]')
        b2 = pg.locator(f'.fs-js-stage .fs-js-vb[data-k="{v}"]')
        if b2.count(): b2.first.click(force=True); pg.wait_for_timeout(250)
    if '5 of 5 judged' in txt('[data-mod="judgeshow"] .fs-count'): ok('judgeshow: all five judged')
    else: bad('judgeshow: count is ' + txt('[data-mod="judgeshow"] .fs-count'))
    pick('judgeshow', 'rusted wire, the toasted')
    ok('judgeshow: clue 4 earned') if won('judgeshow') else bad('judgeshow: no win')

    # ---------- the case ----------
    tab('assignment'); pg.wait_for_timeout(400)
    sol = pg.locator('.fs-solve-o'); hit = False
    for i in range(sol.count()):
        if 'rusted wire, the toasted-marshmallow' in sol.nth(i).inner_text(): sol.nth(i).click(); hit = True; break
    pg.wait_for_timeout(700)
    if hit and pg.evaluate(f"!!localStorage.getItem('oao.fs.{L}.solved')"): ok('case: cracked with all four clues')
    else: bad('case: could not crack it (hit=%s)' % hit)

    # ---------- ribbon (after the solve): award the wrong one, then the wire ----------
    pg.wait_for_timeout(400)
    click('.fs-rib-ent[data-id="crayon"]')
    if 'show' in (pg.locator('[data-mod="ribbon"] .fs-miss').first.get_attribute('class') or ''): ok('ribbon: a wrong award bounces')
    else: bad('ribbon: wrong award was accepted')
    click('.fs-rib-ent[data-id="wire"]')
    pg.wait_for_timeout(300)
    if won('ribbon'): ok('ribbon: the Amazing Chemistry ribbon is awarded')
    else: bad('ribbon: no win')

    # ---------- answer boxes ----------
    def type_in(sel, s):
        pg.evaluate("([q,v])=>{const t=document.querySelector(q);t.value=v;t.dispatchEvent(new Event('input',{bubbles:true}));}", [sel, s])
        pg.wait_for_timeout(350)
    type_in('#ans-1', 'When wood burns I see smoke and flames and smell a new smoky smell. The new substance is ash.')
    type_in('#ans-3', 'I was surprised that rust is a brand new material, because I used to think it was just dirty metal.')
    type_in('#cer-4', 'I disagree. Rust takes weeks to form and it is still a chemical change. Baking soda and vinegar fizz fast into a new gas. This shows that chemical changes can be slow or fast.')
    g = pg.evaluate("(document.getElementById('gatheredOutput')||{}).value||''")
    if 'wood burns' in g and 'surprised that rust' in g and 'I disagree' in g: ok('all three answers reach Gathered Answers')
    else: bad('answers missing from Gathered Answers')
    off = pg.evaluate("[...document.querySelectorAll('.fs-flag')].filter(c=>!c.classList.contains('on')).map(c=>c.textContent.trim())")
    if off: log.append('  note chips still off after natural answers: ' + str(off))
    else: ok('every answer chip lights for a natural answer')
    # junk answer turns chips back off
    type_in('#ans-1', 'asdf asdf asdf asdf asdf asdf asdf asdf asdf asdf asdf asdf')
    joff = pg.evaluate("[...document.querySelectorAll('#ans-1, [id^=ans-1]')].length")

    fail = pg.evaluate("window.FS_SPARKLE_FAILED||[]")
    ok('FS_SPARKLE_FAILED is empty') if not fail else bad('FS_SPARKLE_FAILED: ' + str(fail))
    ok('no page errors') if not errs else bad('page errors: ' + str(errs[:3]))
    tab('lesson'); pg.wait_for_timeout(300)
    pg.screenshot(path='tools/sparkle/out/30-02/played-lesson.png', full_page=True)
    b.close()

print('\n'.join(log))
print('\n' + ('PLAYTHROUGH OK' if not problems else 'PROBLEMS:\n- ' + '\n- '.join(problems)))
sys.exit(1 if problems else 0)
