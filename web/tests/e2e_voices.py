#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Headless check of narration voices (CONTRACT v4) against the fixture site.

    python3 web/tests/make_fixture.py <work>/fixture-v4 --voices
    python3 web/tests/make_fixture.py <work>/fixture-v3
    python3 web/tests/e2e_voices.py <work>/fixture-v4 <work>/fixture-v3 <work>/screens-voices

Desktop 1280 and phone 390, Chromium (and WebKit when installed, `--webkit`): the Voice picker
on a page two voices have read, the default voice, changing voice in place at the same point of
the page, the remembered choice, a page the chosen voice has not read (default voice plus a
plain note), a page only one voice has read, a recording that will not load (the other voice
takes over), the Narration voice setting on the account page, About credits from the catalog,
and data from before v4 (no picker, still plays). Audio is muted by the browser flag, never
audible. Serves on 127.0.0.1 (random ports, stopped at the end). Exit 1 on any failure.
"""
import functools
import http.server
import json
import os
import sys
import threading

from playwright.sync_api import sync_playwright

ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
V4 = os.path.abspath(os.path.expanduser(ARGS[0]))
V3 = os.path.abspath(os.path.expanduser(ARGS[1]))
SHOTS = os.path.abspath(os.path.expanduser(ARGS[2]))
os.makedirs(SHOTS, exist_ok=True)

SCARCITY = 'economics/m01-foundations/l01-scarcity-and-choice'   # Nova 15 s (default) and Tone 20 s
SUPPLY = 'economics/m02-markets/l01-supply-and-demand'           # Tone only, 6 s
LIFE = 'biology/m01-cells/l01-what-is-life'                      # Nova and Tone
OPP = 'economics/m01-foundations/l02-opportunity-cost'           # no recording
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail and not ok else ''))


class StaticServer(http.server.ThreadingHTTPServer):
    request_queue_size = 128
    daemon_threads = True


class RangeHandler(http.server.SimpleHTTPRequestHandler):
    """Static files with byte ranges (media elements need 206 to seek) and an optional broken path."""
    broken = ()

    def log_message(self, *args):
        pass

    def handle(self):
        try:
            super().handle()
        except (BrokenPipeError, ConnectionResetError):
            pass

    def send_head(self):
        if any(b in self.path for b in self.broken):
            self.send_error(404)
            return None
        rng = self.headers.get('Range')
        path = self.translate_path(self.path)
        if not rng or not os.path.isfile(path) or not rng.startswith('bytes='):
            return super().send_head()
        size = os.path.getsize(path)
        a, _, b = rng[6:].partition('-')
        start = int(a) if a else max(0, size - int(b or 0))
        end = min(size - 1, int(b)) if a and b else size - 1
        if start > end or start >= size:
            self.send_error(416)
            return None
        f = open(path, 'rb')
        f.seek(start)
        self.send_response(206)
        self.send_header('Content-Type', self.guess_type(path))
        self.send_header('Content-Range', f'bytes {start}-{end}/{size}')
        self.send_header('Content-Length', str(end - start + 1))
        self.send_header('Accept-Ranges', 'bytes')
        self.end_headers()
        self._left = end - start + 1
        return f

    def copyfile(self, source, outputfile):
        left = getattr(self, '_left', None)
        if left is None:
            return super().copyfile(source, outputfile)
        self._left = None
        try:
            outputfile.write(source.read(left))
        except (BrokenPipeError, ConnectionResetError):
            pass   # the browser dropped a range request it no longer needs


def serve(root, broken=()):
    handler = functools.partial(type('H', (RangeHandler,), {'broken': tuple(broken)}), directory=root)
    srv = StaticServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


def attach(page, bucket, allow=()):
    page.on('console', lambda m: bucket.append(('console', m.text)) if m.type == 'error' and 'Failed to load resource' not in m.text and not any(a in m.text for a in allow) else None)
    page.on('pageerror', lambda e: bucket.append(('pageerror', str(e))))
    page.on('response', lambda r: bucket.append(('http404', r.url)) if r.status == 404 and not any(a in r.url for a in allow) else None)


def guard_api(ctx):
    ctx.route('**/api/**', lambda route: route.fulfill(status=200, content_type='application/json', body='{"signedIn":false}')
              if route.request.url.endswith('/api/subjectmastery/me') and route.request.method == 'GET' else route.fulfill(status=403, body='blocked by test'))


def audio_state(page):
    return page.evaluate("""() => { const a = window.__smAudio && window.__smAudio(); return a ? { src: a.src, t: a.currentTime, d: a.duration, paused: a.paused, muted: a.muted } : null; }""")


TRACK = """() => {
  // Remember every Audio element the player creates, so the test can read the live one.
  const made = [];
  const Real = window.Audio;
  window.Audio = function (...args) { const a = new Real(...args); made.push(a); return a; };
  window.Audio.prototype = Real.prototype;
  window.__smAudio = () => made.filter((a) => a.getAttribute('src')).pop() || null;
}"""


def open_lesson(page, base, key):
    page.goto(base + '#/l/' + key)
    page.wait_for_selector('.player')


def prefs(page):
    return page.evaluate("JSON.parse(localStorage.getItem('sm.prefs.v1') || '{}')")


def options(page):
    return page.locator('#voice-select option').evaluate_all('els => els.map((o) => ({ value: o.value, text: o.textContent, disabled: o.disabled, selected: o.selected }))')


def stray_text(page):
    """Words that only appear when a value was printed by mistake (Element.append(null), an object as text)."""
    return page.evaluate("document.body.innerText.match(/(null|undefined|\\[object [A-Za-z]+\\]|NaN)/g)")


def no_hscroll(page):
    w = page.evaluate('[document.documentElement.scrollWidth, document.documentElement.clientWidth]')
    return w[0] <= w[1], w


def run(browser, name, width, base, base_v3, base_broken):
    tag = f'{name} {width}'
    print(f'\n== {tag} ==')
    ctx = browser.new_context(viewport={'width': width, 'height': 900})
    guard_api(ctx)
    ctx.add_init_script(f'({TRACK})()')
    page = ctx.new_page()
    bucket = []
    attach(page, bucket)

    # --- a page two voices have read
    open_lesson(page, base, SCARCITY)
    page.wait_for_selector('#voice-select')
    opts = options(page)
    check(f'{tag} picker: both voices listed, the page default selected',
          [(o['value'], o['disabled'], o['selected']) for o in opts] == [('nova', False, True), ('tone', False, False)], json.dumps(opts))
    check(f'{tag} picker: labelled "Voice" and names the voice in words',
          page.get_by_label('Voice', exact=True).count() == 1 and opts[0]['text'] == 'Nova · female, US English', opts[0]['text'])
    page.wait_for_function("window.__smAudio() && window.__smAudio().duration > 0")
    st = audio_state(page)
    check(f'{tag} default: plays the first voice (Nova, 15 s)', st['src'].endswith('audio/v/nova/' + SCARCITY + '.mp3') and 14 < st['d'] < 16.5, json.dumps(st))
    credit = page.locator('.voice-credit').text_content()
    check(f'{tag} credit: names the engine and voice from the catalog', credit == 'Narrated by Fixture Engine · Nova voice (US English) · Credits', credit)
    check(f'{tag} note: hidden when the chosen voice reads the page', page.locator('.voice-note').is_hidden())
    ok, w = no_hscroll(page)
    check(f'{tag} layout: no sideways scroll with the picker', ok, str(w))
    page.screenshot(path=os.path.join(SHOTS, f'v01_picker_{name}_{width}.png'))
    check(f'{tag} picker: nothing printed by mistake (null, undefined, [object …], NaN)', not stray_text(page), json.dumps(stray_text(page)))

    # --- change voice mid-page: same place, new recording, choice remembered
    page.evaluate("window.__smAudio().currentTime = 7.5")   # halfway through Nova's 15 s
    page.wait_for_function("Math.abs(window.__smAudio().currentTime - 7.5) < 0.5")
    page.select_option('#voice-select', 'tone')
    page.wait_for_function("window.__smAudio().src.endsWith('audio/" + SCARCITY + ".mp3') && window.__smAudio().duration > 0 && window.__smAudio().currentTime > 1")
    st = audio_state(page)
    check(f'{tag} switch: Tone\'s recording (20 s) replaces Nova\'s', 19 < st['d'] < 21.5, json.dumps(st))
    check(f'{tag} switch: carries on from the same point of the page (halfway)', 8.0 <= st['t'] <= 10.6, json.dumps(st))
    check(f'{tag} switch: stays paused when it was paused, and is not left muted', st['paused'] and not st['muted'], json.dumps(st))
    check(f'{tag} switch: the choice is remembered', prefs(page).get('voice') == 'tone', json.dumps(prefs(page)))
    credit = page.locator('.voice-credit').text_content()
    check(f'{tag} switch: the credit follows the voice', credit == 'Narrated by Fixture Engine · Tone voice (US English) · Credits', credit)

    # --- switching while playing keeps playing
    page.click('.play-btn')
    page.wait_for_function("!window.__smAudio().paused")
    page.select_option('#voice-select', 'nova')
    page.wait_for_function("window.__smAudio().src.includes('audio/v/nova/') && !window.__smAudio().paused && !window.__smAudio().muted && window.__smAudio().currentTime > 1")
    st = audio_state(page)
    check(f'{tag} switch while playing: keeps playing in the new voice, unmuted', not st['paused'] and not st['muted'] and st['t'] > 1, json.dumps(st))
    if name == 'chromium':   # the null sink gives Chromium a clock; WebKit needs a running audio device
        try:
            page.wait_for_function("(t0) => window.__smAudio().currentTime > t0 + 0.3", arg=st['t'], timeout=6000)
            moving = True
        except Exception:
            moving = False
        check(f'{tag} switch while playing: the new recording is actually advancing', moving, json.dumps([st['t'], audio_state(page)['t']]))
    page.click('.play-btn')
    page.wait_for_function("window.__smAudio().paused")
    page.select_option('#voice-select', 'tone')
    page.wait_for_function("window.__smAudio().src.endsWith('audio/" + SCARCITY + ".mp3')")

    # --- the remembered voice is used on the next page that has it
    open_lesson(page, base, LIFE)
    page.wait_for_function("window.__smAudio() && window.__smAudio().duration > 0")
    st = audio_state(page)
    check(f'{tag} remembered: another page opens in the chosen voice', st['src'].endswith('audio/' + LIFE + '.mp3'), json.dumps(st))
    check(f'{tag} remembered: the picker shows it selected', page.locator('#voice-select').input_value() == 'tone')

    # --- a page the chosen voice has not read: default voice plus a plain note
    page.goto(base + 'favicon.svg')   # leave the app, so it reads the stored choice afresh
    page.evaluate("localStorage.setItem('sm.prefs.v1', JSON.stringify({ ...JSON.parse(localStorage.getItem('sm.prefs.v1')), voice: 'nova' }))")
    open_lesson(page, base, SUPPLY)
    page.wait_for_function("window.__smAudio() && window.__smAudio().duration > 0")
    st = audio_state(page)
    opts = options(page)
    check(f'{tag} not recorded: the page plays its default voice', st['src'].endswith('audio/' + SUPPLY + '.mp3'), json.dumps(st))
    check(f'{tag} not recorded: the missing voice is listed but cannot be picked',
          [(o['value'], o['disabled']) for o in opts] == [('nova', True), ('tone', False)] and 'not recorded for this page yet' in opts[0]['text'], json.dumps(opts))
    note = page.locator('.voice-note')
    check(f'{tag} not recorded: a note says which voice reads instead',
          note.is_visible() and note.text_content() == 'Nova has not recorded this page yet, so Tone reads it.', note.text_content())
    check(f'{tag} not recorded: the preference is kept for other pages', prefs(page).get('voice') == 'nova')
    page.screenshot(path=os.path.join(SHOTS, f'v02_fallback_{name}_{width}.png'))
    check(f'{tag} fallback: nothing printed by mistake (null, undefined, [object …], NaN)', not stray_text(page), json.dumps(stray_text(page)))

    # --- no recording at all: no picker, no credit
    open_lesson(page, base, OPP)
    check(f'{tag} no recording: no picker and no credit line', page.locator('#voice-select').count() == 0 and page.locator('.voice-credit').is_hidden())

    # --- resume in a different voice lands on the same place
    page.goto(base + 'favicon.svg')
    page.evaluate("""([k]) => {
      localStorage.setItem('sm.progress.v1', JSON.stringify({ [k]: { status: 'in_progress', position: 12, updatedAt: Date.now() } }));
      localStorage.setItem('sm.poslen.v1', JSON.stringify({ [k]: 20 }));
      localStorage.setItem('sm.prefs.v1', JSON.stringify({ mode: 'both', rate: 1, autoplayNext: true, voice: 'nova' }));
    }""", [SCARCITY])
    open_lesson(page, base, SCARCITY)
    page.wait_for_function("window.__smAudio() && window.__smAudio().duration > 0 && window.__smAudio().currentTime > 1")
    st = audio_state(page)
    # 12 s of Tone's 20 s is 60%; 60% of Nova's 15 s is 9 s; the player backs up 2 s.
    check(f'{tag} resume: a position saved in Tone maps to the same place in Nova', 6.2 <= st['t'] <= 8.0, json.dumps(st))
    check(f'{tag} resume: the note gives the mapped time', '0:09' in page.locator('.resume-note').text_content(), page.locator('.resume-note').text_content())

    # --- account page: Narration voice setting
    page.goto(base + '#/account')
    page.wait_for_selector('#pref-voice')
    sel = page.locator('#pref-voice')
    labels = sel.locator('option').evaluate_all('els => els.map((o) => o.textContent)')
    check(f'{tag} account: Narration voice lists Automatic and every voice',
          labels == ['Automatic (each page’s best voice)', 'Nova · female, US English', 'Tone · male, US English'] and sel.input_value() == 'nova', json.dumps(labels))
    check(f'{tag} account: the setting has a visible label', page.get_by_label('Narration voice').count() == 1)
    sel.select_option('')
    check(f'{tag} account: Automatic clears the choice', prefs(page).get('voice') is None, json.dumps(prefs(page)))
    ok, w = no_hscroll(page)
    check(f'{tag} account: no sideways scroll', ok, str(w))
    page.screenshot(path=os.path.join(SHOTS, f'v03_account_{name}_{width}.png'))
    check(f'{tag} account: nothing printed by mistake (null, undefined, [object …], NaN)', not stray_text(page), json.dumps(stray_text(page)))

    # --- About: credits from the catalog
    page.goto(base + '#/about?credits')
    page.wait_for_selector('.credit[data-voice="fixture:nova"]')
    credits = page.locator('.credit').evaluate_all('els => els.map((e) => [e.dataset.voice, e.textContent])')
    check(f'{tag} about: both voices credited in catalog order', [c[0] for c in credits] == ['fixture:nova', 'fixture:sine'], json.dumps(credits))
    check(f'{tag} about: engine, credit and licence shown',
          'Fixture Engine' in credits[0][1] and 'Apache-2.0' in credits[0][1] and 'A quiet sine tone standing in for a voice.' in credits[0][1] and 'CC0' in credits[0][1], credits[0][1])
    links = page.locator('.credit[data-voice="fixture:nova"] a').evaluate_all('els => els.map((a) => a.href)')
    check(f'{tag} about: engine and licence link out over https', links == ['https://example.org/engine', 'https://example.org/licence'], json.dumps(links))
    page.screenshot(path=os.path.join(SHOTS, f'v04_about_{name}_{width}.png'))
    check(f'{tag} about: nothing printed by mistake (null, undefined, [object …], NaN)', not stray_text(page), json.dumps(stray_text(page)))
    check(f'{tag} no console errors, page errors or 404s', not bucket, json.dumps(bucket[:5]))

    # --- a recording that will not load: the other voice takes over
    page2 = ctx.new_page()
    bucket2 = []
    attach(page2, bucket2, allow=('audio/v/nova/',))
    page2.goto(base_broken + 'favicon.svg')
    page2.evaluate("localStorage.setItem('sm.prefs.v1', JSON.stringify({ mode: 'both', rate: 1, autoplayNext: true, voice: 'nova' }))")
    open_lesson(page2, base_broken, SCARCITY)
    page2.wait_for_function("window.__smAudio() && window.__smAudio().src.endsWith('audio/" + SCARCITY + ".mp3') && window.__smAudio().duration > 0", timeout=8000)
    opts = options(page2)
    check(f'{tag} broken recording: the other voice plays the page', audio_state(page2)['src'].endswith('audio/' + SCARCITY + '.mp3'))
    check(f'{tag} broken recording: the failed voice is no longer offered here',
          [(o['value'], o['disabled'], o['selected']) for o in opts] == [('nova', True, False), ('tone', False, True)], json.dumps(opts))
    check(f'{tag} broken recording: no built-in voice note (a real recording is playing)', page2.locator('.source-note').is_hidden())
    check(f'{tag} broken recording: no script errors', not bucket2, json.dumps(bucket2[:5]))
    page2.close()

    # --- data from before v4: no picker, still plays, credited from the built-in map
    page3 = ctx.new_page()
    bucket3 = []
    attach(page3, bucket3)
    open_lesson(page3, base_v3, SCARCITY)
    page3.wait_for_function("window.__smAudio() && window.__smAudio().duration > 0")
    st = audio_state(page3)
    check(f'{tag} pre-v4 data: plays the single recording', st['src'].endswith('audio/' + SCARCITY + '.mp3') and 19 < st['d'] < 21.5, json.dumps(st))
    check(f'{tag} pre-v4 data: no picker', page3.locator('#voice-select').count() == 0)
    check(f'{tag} pre-v4 data: credit line still shown', page3.locator('.voice-credit').text_content() == 'Narrated by voice fixture:sine · Credits', page3.locator('.voice-credit').text_content())
    page3.goto(base_v3 + '#/account')
    page3.wait_for_selector('#pref-rate')
    page3.wait_for_timeout(300)
    check(f'{tag} pre-v4 data: no Narration voice setting with a single voice', page3.locator('#pref-voice').count() == 0)
    page3.goto(base_v3 + '#/about?credits')
    page3.wait_for_selector('.credit')
    check(f'{tag} pre-v4 data: About still lists the voice in use', page3.locator('.credit').first.get_attribute('data-voice') == 'fixture:sine')
    check(f'{tag} pre-v4 data: no script errors', not bucket3, json.dumps(bucket3[:5]))
    page3.close()
    ctx.close()


def main():
    srv, base = serve(V4)
    srv3, base3 = serve(V3)
    srvb, baseb = serve(V4, broken=('audio/v/nova/',))
    try:
        with sync_playwright() as pw:
            # --disable-audio-output: a null audio sink with its own clock, so nothing reaches the speakers and
            # playback advances even when the Mac's audio device is not running.
            engines = [('chromium', pw.chromium, {'args': ['--mute-audio', '--disable-audio-output', '--autoplay-policy=no-user-gesture-required']})]
            if '--webkit' in sys.argv:
                engines.append(('webkit', pw.webkit, {}))
            for name, kind, opts in engines:
                browser = kind.launch(headless=True, **opts)
                try:
                    for width in (1280, 390):
                        run(browser, name, width, base, base3, baseb)
                finally:
                    browser.close()
    finally:
        for s in (srv, srv3, srvb):
            s.shutdown()
            s.server_close()
    failed = [n for n, ok in results if not ok]
    print(f'\n{len(results) - len(failed)} passed, {len(failed)} failed')
    for n in failed:
        print('  FAILED:', n)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
