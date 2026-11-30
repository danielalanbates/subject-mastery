#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Narration voices on a real build or a running site (contract v4). Read-only.

    python3 web/tests/e2e_voices_site.py --dist <built site> [--shots DIR]
    python3 web/tests/e2e_voices_site.py --base-url https://batesai.org/subjectmastery/

Unlike e2e_voices.py (fixture, every edge case), this follows whatever the site publishes: it
reads data/catalog.json and the subject files, finds a page that two voices have recorded and,
if there is one, a page that only one has, and checks at 1280 and 390 that
  - every published recording named by a sample of pages exists and answers a byte range,
  - the Voice picker lists every catalog voice and starts on the page's default voice,
  - choosing another voice swaps the recording in place and keeps playing (it really advances),
  - the choice is remembered, and a page that voice has not recorded plays its default with a note,
  - the account page offers the Narration voice setting.
With a single published voice it checks that no picker is shown and the page still plays.
Accounts are never touched: /api/* is answered by the test. Chromium runs with a null audio
sink, so nothing reaches the speakers. Exit 1 on any failure.
"""
import argparse
import functools
import http.server
import json
import os
import sys
import threading
import urllib.request

from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
ap.add_argument('--base-url')
ap.add_argument('--dist')
ap.add_argument('--shots', default='')
ARGS = ap.parse_args()
results = []
UA = 'subject-mastery-voice-check/1.0'


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail and not ok else ''))


class StaticServer(http.server.ThreadingHTTPServer):
    request_queue_size = 128
    daemon_threads = True


class RangeHandler(http.server.SimpleHTTPRequestHandler):
    """Static files with byte ranges (media elements need 206 to seek)."""

    def log_message(self, *args):
        pass

    def handle(self):
        try:
            super().handle()
        except (BrokenPipeError, ConnectionResetError):
            pass

    def send_head(self):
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
            pass


def get(url, headers=None, timeout=40):
    req = urllib.request.Request(url, headers={'User-Agent': UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.headers, r.read()


def get_json(base, rel):
    return json.loads(get(base + rel)[2])


def lessons_of(node, out):
    for ls in node.get('lessons', []) or []:
        if ls.get('hasText'):
            out.append(ls['key'])
    for m in node.get('modules', []) or []:
        lessons_of(m, out)
    return out


TRACK = """() => {
  const made = [];
  const Real = window.Audio;
  window.Audio = function (...args) { const a = new Real(...args); made.push(a); return a; };
  window.Audio.prototype = Real.prototype;
  window.__smAudio = () => made.filter((a) => a.getAttribute('src')).pop() || null;
}"""


def audio(page):
    return page.evaluate("""() => { const a = window.__smAudio && window.__smAudio(); return a ? { src: a.src, t: a.currentTime, d: a.duration, paused: a.paused, muted: a.muted } : null; }""")


def main():
    srv = None
    if ARGS.base_url:
        base = ARGS.base_url.rstrip('/') + '/'
    else:
        root = os.path.abspath(os.path.expanduser(ARGS.dist))
        srv = StaticServer(('127.0.0.1', 0), functools.partial(RangeHandler, directory=root))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f'http://127.0.0.1:{srv.server_address[1]}/'
    try:
        catalog = get_json(base, 'data/catalog.json')
        voices = catalog.get('voices') or []
        names = {v['id']: v['name'] for v in voices}
        print(f'site: {base}  voices: ' + ', '.join(f"{v['name']} ({v.get('recordings')})" for v in voices))
        both = single = None   # a page two voices have read; a page only its default voice has
        sample = []
        for s in catalog['subjects']:
            if s['status'] != 'available':
                continue
            keys = lessons_of(get_json(base, f"data/subjects/{s['id']}.json"), [])
            for key in (keys[:1] + keys[len(keys) // 2:len(keys) // 2 + 1] + keys[-1:]):
                lesson = get_json(base, f'data/lessons/{key}.json')
                narr = lesson.get('narrations') or []
                sample.append((key, narr))
                if len(narr) >= 2 and not both:
                    both = (key, narr)
                if len(narr) == 1 and not single:
                    single = (key, narr)
        # every recording a sampled page names is really there, and seekable
        missing = []
        for key, narr in sample:
            for n in narr:
                try:
                    status, headers, body = get(base + n['audio'], {'Range': 'bytes=1000-1999'})
                    if status != 206 or len(body) != 1000 or 'audio/mpeg' not in headers.get('content-type', ''):
                        missing.append([n['audio'], status, len(body)])
                except Exception as e:  # noqa: BLE001
                    missing.append([n['audio'], str(e)[:80]])
        check(f'recordings: all {sum(len(n) for _, n in sample)} sampled recordings of {len(sample)} pages answer a byte range',
              not missing, json.dumps(missing[:5]))

        with sync_playwright() as pw:
            browser = pw.chromium.launch(headless=True, args=['--mute-audio', '--disable-audio-output',
                                                              '--autoplay-policy=no-user-gesture-required'])
            try:
                for width in (1280, 390):
                    tag = f'[{width}]'
                    ctx = browser.new_context(viewport={'width': width, 'height': 900})
                    ctx.route('**/api/**', lambda route: route.fulfill(status=200, content_type='application/json', body='{"signedIn":false}')
                              if route.request.url.endswith('/api/subjectmastery/me') and route.request.method == 'GET'
                              else route.fulfill(status=403, body='blocked by test'))
                    ctx.add_init_script(f'({TRACK})()')
                    page = ctx.new_page()
                    errors = []
                    page.on('pageerror', lambda e: errors.append(str(e)[:200]))

                    def open_lesson(key):
                        page.goto(base + '#/l/' + key)
                        page.wait_for_selector('.player')
                        page.wait_for_function("window.__smAudio() && window.__smAudio().duration > 0", timeout=30000)

                    if not both:
                        key, narr = single or (sample[0][0], sample[0][1])
                        open_lesson(key)
                        check(f'{tag} one published voice: no picker, and the page plays its recording',
                              page.locator('#voice-select').count() == (1 if len(voices) > 1 else 0) and audio(page)['src'].endswith(narr[0]['audio']),
                              json.dumps(audio(page)))
                        ctx.close()
                        continue

                    key, narr = both
                    first, second = narr[0], narr[1]
                    open_lesson(key)
                    opts = page.locator('#voice-select option').evaluate_all('els => els.map((o) => ({ value: o.value, text: o.textContent, disabled: o.disabled, selected: o.selected }))')
                    check(f'{tag} picker: lists every catalog voice ({", ".join(names.values())}) and starts on the page default, {names.get(first["id"], first["id"])}',
                          [o['value'] for o in opts] == [v['id'] for v in voices] and [o['value'] for o in opts if o['selected']] == [first['id']]
                          and not any(o['disabled'] for o in opts if o['value'] in (first['id'], second['id'])), json.dumps(opts))
                    st = audio(page)
                    check(f'{tag} default: plays {first["audio"].split("/")[2] if first["audio"].startswith("audio/v/") else "the legacy path"} for {key.split("/")[0]}',
                          st['src'].endswith(first['audio']) and abs(st['d'] - first['durationSec']) < 3, json.dumps(st))
                    credit = page.locator('.voice-credit').text_content()
                    check(f'{tag} credit names the voice', names.get(first['id'], '') in credit and credit.startswith('Narrated by'), credit)

                    page.click('.play-btn')
                    page.wait_for_function("!window.__smAudio().paused && window.__smAudio().currentTime > 2", timeout=20000)
                    page.evaluate("(d) => { window.__smAudio().currentTime = d * 0.5; }", first['durationSec'])
                    page.wait_for_function("(d) => Math.abs(window.__smAudio().currentTime - d * 0.5) < 3 && !window.__smAudio().paused", arg=first['durationSec'], timeout=20000)
                    page.select_option('#voice-select', second['id'])
                    page.wait_for_function("(src) => window.__smAudio().src.endsWith(src) && window.__smAudio().duration > 0 && !window.__smAudio().muted && window.__smAudio().currentTime > 1",
                                           arg=second['audio'], timeout=30000)
                    st = audio(page)
                    frac = st['t'] / st['d'] if st['d'] else 0
                    check(f'{tag} switch to {names.get(second["id"], second["id"])}: its recording, at the same point of the page (about halfway)',
                          0.42 <= frac <= 0.58 and not st['paused'], json.dumps(st))
                    try:
                        page.wait_for_function("(t0) => window.__smAudio().currentTime > t0 + 0.5", arg=st['t'], timeout=10000)
                        moving = True
                    except Exception:  # noqa: BLE001
                        moving = False
                    check(f'{tag} switch: keeps playing and really advances', moving, json.dumps(audio(page)))
                    check(f'{tag} switch: the choice is remembered',
                          page.evaluate("JSON.parse(localStorage.getItem('sm.prefs.v1') || '{}').voice") == second['id'])
                    page.click('.play-btn')
                    if ARGS.shots:
                        os.makedirs(ARGS.shots, exist_ok=True)
                        page.screenshot(path=os.path.join(ARGS.shots, f'voices_site_{width}.png'))
                    w = page.evaluate('[document.documentElement.scrollWidth, document.documentElement.clientWidth]')
                    check(f'{tag} layout: no sideways scroll', w[0] <= w[1], str(w))

                    if single:
                        skey, snarr = single
                        missing_voice = next((v['id'] for v in voices if v['id'] != snarr[0]['id']), None)
                        page.goto(base + 'favicon.svg')
                        page.evaluate("(v) => localStorage.setItem('sm.prefs.v1', JSON.stringify({ mode: 'both', rate: 1, autoplayNext: true, voice: v }))", missing_voice)
                        open_lesson(skey)
                        note = page.locator('.voice-note')
                        check(f'{tag} a page {names.get(missing_voice)} has not recorded plays {names.get(snarr[0]["id"])} and says so',
                              audio(page)['src'].endswith(snarr[0]['audio']) and note.is_visible()
                              and note.text_content() == f'{names.get(missing_voice)} has not recorded this page yet, so {names.get(snarr[0]["id"])} reads it.',
                              note.text_content())
                    page.goto(base + '#/account')
                    page.wait_for_selector('#pref-voice', timeout=15000)
                    labels = page.locator('#pref-voice option').evaluate_all('els => els.map((o) => o.value)')
                    check(f'{tag} account: Narration voice offers Automatic and every voice', labels == [''] + [v['id'] for v in voices], json.dumps(labels))
                    check(f'{tag} no script errors', not errors, json.dumps(errors[:3]))
                    ctx.close()
            finally:
                browser.close()
    finally:
        if srv:
            srv.shutdown()
            srv.server_close()
    failed = [n for n, ok in results if not ok]
    print(f'\n{len(results) - len(failed)} passed, {len(failed)} failed')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
