#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Headless check of voice rotation (Settings tab, js/voices.js rotationVoice).

    python3 web/tests/make_fixture.py <work>/fixture-v4 --voices
    python3 web/tests/e2e_voice_rotation.py <work>/fixture-v4

Audio is muted by the browser flag, never audible. Serves on 127.0.0.1; exit 1 on any failure.
"""
import functools
import http.server
import os
import sys
import threading

from playwright.sync_api import sync_playwright

results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail and not ok else ''))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def serve(root):
    http.server.ThreadingHTTPServer.request_queue_size = 128
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Quiet, directory=root))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


SCARCITY = 'economics/m01-foundations/l01-scarcity-and-choice'   # Nova and Tone
LIFE = 'biology/m01-cells/l01-what-is-life'                      # Nova and Tone
SUPPLY = 'economics/m02-markets/l01-supply-and-demand'           # Tone only


def voice_on(page, base, key, play=True):
    page.goto(base + '#/l/' + key)
    page.wait_for_selector('.voice-select, .player')
    page.wait_for_timeout(600)
    if play:
        page.locator('.play-btn').click()
        page.wait_for_timeout(700)
        page.locator('.play-btn').click()
    return page.locator('.voice-select').input_value() if page.locator('.voice-select').count() else None


def stored(page):
    return page.evaluate("JSON.parse(localStorage.getItem('sm.prefs.v1') || '{}')")


def run(browser, width, base):
    tag = str(width)
    ctx = browser.new_context(viewport={'width': width, 'height': 900})
    ctx.route('**/api/**', lambda r: r.fulfill(status=404, body=''))
    page = ctx.new_page()
    errors = []
    page.on('pageerror', lambda e: errors.append(str(e)))
    page.goto(base + '#/account')
    page.wait_for_selector('#pref-voice-mode')
    page.select_option('#pref-voice-mode', 'list')
    check(f'{tag}: choosing "in order" ticks every voice', stored(page).get('voiceList') == ['nova', 'tone'], str(stored(page)))
    page.locator('#voice-up-tone').click()
    check(f'{tag}: the arrow reorders the voices', stored(page).get('voiceList') == ['tone', 'nova'], str(stored(page)))
    check(f'{tag}: focus stays on the moved voice', page.evaluate('document.activeElement.id') == 'voice-down-tone')
    first = voice_on(page, base, SCARCITY)
    second = voice_on(page, base, LIFE)
    third = voice_on(page, base, SCARCITY)
    check(f'{tag}: pages take turns in the chosen order', (first, second, third) == ('tone', 'nova', 'tone'), str((first, second, third)))
    page.reload()
    page.wait_for_selector('.voice-select')
    page.wait_for_timeout(600)
    check(f'{tag}: a page keeps its voice on reload', page.locator('.voice-select').input_value() == 'tone')
    check(f'{tag}: a page only one voice read uses that voice', voice_on(page, base, SUPPLY) == 'tone')

    page.goto(base + '#/account')
    page.wait_for_selector('#pref-voice-mode')
    page.select_option('#pref-voice-mode', 'random')
    seen = [voice_on(page, base, k) for k in (SCARCITY, LIFE, SCARCITY, LIFE)]
    check(f'{tag}: random never repeats a voice twice running', all(a != b for a, b in zip(seen, seen[1:])), str(seen))
    page.select_option('.voice-select', 'nova' if seen[-1] == 'tone' else 'tone')
    page.wait_for_timeout(500)
    check(f'{tag}: a pick in the player leaves the settings alone', stored(page).get('voiceMode') == 'random' and stored(page).get('voice') is None, str(stored(page)))

    page.goto(base + '#/account')
    page.wait_for_selector('#voice-on-nova')
    page.locator('#voice-on-nova').uncheck()
    check(f'{tag}: an unticked voice leaves the list', stored(page).get('voiceList') == ['tone'], str(stored(page)))
    check(f'{tag}: only the ticked voice is used', voice_on(page, base, SCARCITY) == 'tone' or voice_on(page, base, LIFE) == 'tone')
    check(f'{tag}: no sideways scroll', page.evaluate('document.documentElement.scrollWidth <= document.documentElement.clientWidth'))
    check(f'{tag}: no page errors', not errors, '; '.join(errors[:3]))
    ctx.close()


def main():
    srv, base = serve(os.path.abspath(os.path.expanduser(sys.argv[1])))
    with sync_playwright() as p:
        browser = p.chromium.launch(args=['--mute-audio'])
        for width in (1280, 390):
            run(browser, width, base)
        browser.close()
    srv.shutdown()
    failed = [n for n, ok in results if not ok]
    print(f'{len(results) - len(failed)}/{len(results)} passed')
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
