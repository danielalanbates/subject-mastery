#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Headless check of the autoplay subject order (Account settings, js/subject-order.js).

    python3 web/tests/make_fixture.py <work>/fixture-order --voices
    python3 web/tests/e2e_subject_order.py <work>/fixture-order <work>/screens-order

Checks, desktop 1280 and phone 390 for the settings card: choose subjects, arrange them with the
arrows, remove one, survive a reload, "Play in this order" starts the first listed subject where it
was left, and a finished subject (Already Known on its last page) carries on into the next listed
subject. Also: with no order set, the same last page returns to the subject's page as before, and
an unlisted subject joins the order when Autoplay is on
and stays put when it is off. Audio is muted and never audible (null sink).
Serves on 127.0.0.1 on a random port; exit 1 on any failure.
"""
import functools
import http.server
import json
import os
import sys
import threading

from playwright.sync_api import sync_playwright

ARGS = [a for a in sys.argv[1:] if not a.startswith('--')]
ROOT = os.path.abspath(os.path.expanduser(ARGS[0]))
SHOTS = os.path.abspath(os.path.expanduser(ARGS[1]))
os.makedirs(SHOTS, exist_ok=True)
results = []


def check(name, ok, detail=''):
    results.append((name, bool(ok)))
    print(('PASS ' if ok else 'FAIL ') + name + (f'  [{detail}]' if detail and not ok else ''))


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


# The default listen backlog (5) drops connections when Chrome loads the ES modules in parallel,
# which made reloads come up empty on some runs. A larger backlog keeps the fixture reliable.
http.server.ThreadingHTTPServer.request_queue_size = 128


def serve(root):
    handler = functools.partial(Quiet, directory=root)
    srv = http.server.ThreadingHTTPServer(('127.0.0.1', 0), handler)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f'http://127.0.0.1:{srv.server_address[1]}/'


def text_keys(root, subject_id):
    """Lesson keys with text, in path order, read from the fixture's subject data."""
    with open(os.path.join(root, 'data', 'subjects', subject_id + '.json'), encoding='utf-8') as f:
        data = json.load(f)
    keys = []

    def walk(node):
        for m in node.get('modules', []) or []:
            for lesson in m.get('lessons', []) or []:
                if lesson.get('hasText'):
                    keys.append(lesson['key'])
            walk(m)
    walk(data)
    return keys


TRACK = """() => {
  // Remember every Audio element the player creates, so the test can finish the live one.
  const made = [];
  const Real = window.Audio;
  window.Audio = function (...args) { const a = new Real(...args); made.push(a); return a; };
  window.Audio.prototype = Real.prototype;
  window.__smAudio = () => made.filter((a) => a.getAttribute('src')).pop() || null;
}"""


def finish_recording(page):
    """Fire 'ended' on the live recording, as a browser does when a page's audio runs out."""
    page.wait_for_function("() => { const a = window.__smAudio && window.__smAudio(); return !!a && !!a.getAttribute('src'); }")
    page.evaluate("() => window.__smAudio().dispatchEvent(new Event('ended'))")
    page.wait_for_timeout(600)


def guard_api(ctx):
    ctx.route('**/api/**', lambda route: route.fulfill(status=200, content_type='application/json', body='{"signedIn":false}')
              if route.request.url.endswith('/api/subjectmastery/me') and route.request.method == 'GET' else route.fulfill(status=403, body='blocked by test'))


def prefs(page):
    return page.evaluate("JSON.parse(localStorage.getItem('sm.prefs.v1') || '{}')")


def order_of(page):
    return prefs(page).get('subjectOrder', [])


def order_items(page):
    return page.locator('ol.order-list > li .group-title').all_inner_texts()


def hash_of(page):
    return page.evaluate('location.hash')


def settle(page):
    page.wait_for_timeout(250)


def run(browser, width, base, econ_keys, bio_keys):
    tag = f'{width}'
    ctx = browser.new_context(viewport={'width': width, 'height': 900})
    guard_api(ctx)
    ctx.add_init_script('(' + TRACK + ')()')
    page = ctx.new_page()
    errors = []
    page.on('console', lambda m: errors.append(m.text) if m.type == 'error' and 'Failed to load resource' not in m.text else None)
    page.on('pageerror', lambda e: errors.append(str(e)))

    # Fresh profile: no order, the card explains it and playing is off.
    page.goto(base + '#/plan')
    page.wait_for_selector('#order-on-economics')
    check(f'{tag}: settings card lists the available subjects', page.locator('#order-on-economics').count() == 1 and page.locator('#order-on-biology').count() == 1)
    check(f'{tag}: unlisted subjects are not offered as planned', page.locator('#order-on-world-history').count() == 0)
    check(f'{tag}: empty order shows the off note and disables Play', page.locator('ol.order-list').count() == 0 and page.get_by_role('button', name='Play in this order').is_disabled())
    if width == 390:
        w = page.evaluate('[document.documentElement.scrollWidth, document.documentElement.clientWidth]')
        check(f'{tag}: study plan page does not scroll sideways', w[0] <= w[1], str(w))
    page.locator('#order-h').scroll_into_view_if_needed()
    page.screenshot(path=os.path.join(SHOTS, f'order-empty-{tag}.png'), full_page=False)

    # Choose two subjects, in the order they were ticked.
    page.locator('#order-on-economics').check()
    settle(page)
    page.locator('#order-on-biology').check()
    settle(page)
    check(f'{tag}: ticking subjects appends them in that order', order_of(page) == ['economics', 'biology'], str(order_of(page)))
    check(f'{tag}: the play order lists them numbered', order_items(page) == ['Economics', 'Biology'], str(order_items(page)))

    # Move Biology to the front with its up arrow; focus stays on the arrow that was used.
    page.locator('[data-focus="up:biology"]').click()
    settle(page)
    check(f'{tag}: the up arrow moves a subject earlier', order_of(page) == ['biology', 'economics'], str(order_of(page)))
    check(f'{tag}: focus stays on the moved subject after a move (its up arrow is now at the edge)', page.evaluate("document.activeElement && document.activeElement.dataset.focus") == 'down:biology', page.evaluate("document.activeElement && document.activeElement.dataset.focus"))
    check(f'{tag}: the first subject cannot move earlier', page.locator('[data-focus="up:biology"]').is_disabled())
    page.screenshot(path=os.path.join(SHOTS, f'order-set-{tag}.png'), full_page=False)

    # Reload: the order survives and the boxes match it.
    page.reload()
    page.wait_for_selector('#order-on-economics')
    check(f'{tag}: the order survives a reload', order_of(page) == ['biology', 'economics'], str(order_of(page)))
    check(f'{tag}: the boxes match the saved order', page.locator('#order-on-biology').is_checked() and page.locator('#order-on-economics').is_checked())

    # Play in this order starts the first listed subject where it was left.
    page.get_by_role('button', name='Play in this order').click()
    page.wait_for_selector('.player')
    check(f'{tag}: Play in this order opens the first listed subject', hash_of(page) == '#/l/' + bio_keys[0], hash_of(page))
    page.wait_for_timeout(200)

    # Autoplay takes turns: one Biology lesson ends, then the next listed subject plays one lesson, then Biology again.
    page.goto(base + '#/l/' + bio_keys[0])
    page.wait_for_selector('.player')
    finish_recording(page)
    check(f'{tag}: autoplay moves to the next listed subject after one lesson', hash_of(page) == '#/l/' + econ_keys[0], hash_of(page))
    finish_recording(page)
    check(f'{tag}: autoplay then returns to the first subject for its next lesson', hash_of(page) == '#/l/' + bio_keys[1], hash_of(page))
    page.goto(base + '#/l/' + bio_keys[0])
    page.wait_for_selector('.player')

    # Finish Biology: Already Known on its last page carries on into Economics.
    last_bio = bio_keys[-1]
    page.goto(base + '#/l/' + last_bio)
    page.wait_for_selector('.player')
    page.get_by_role('button', name='Already Known').first.click()
    page.wait_for_timeout(600)
    # Economics' first lesson was completed by the turn-taking check above, so its resume point is the second.
    check(f'{tag}: a finished subject carries on into the next listed subject', hash_of(page) == '#/l/' + econ_keys[1], hash_of(page))
    toast = page.locator('.toast').all_inner_texts()
    check(f'{tag}: the handover says what comes next', any('Economics' in t for t in toast), str(toast))

    # The last subject in the order ends the run and goes back to its subject page.
    page.goto(base + '#/l/' + econ_keys[-1])
    page.wait_for_selector('.player')
    page.get_by_role('button', name='Already Known').first.click()
    page.wait_for_timeout(600)
    check(f'{tag}: the end of the order returns to the subject page', hash_of(page).startswith('#/s/'), hash_of(page))

    # Arrange the rest: remove Biology, the order is Economics alone.
    page.goto(base + '#/plan')
    page.wait_for_selector('#order-on-economics')
    page.locator('[data-focus="remove:biology"]').click()
    settle(page)
    check(f'{tag}: remove takes a subject out of the order', order_of(page) == ['economics'], str(order_of(page)))
    page.locator('#order-on-economics').uncheck()
    settle(page)
    check(f'{tag}: unticking the last subject empties the order', order_of(page) == [])

    # With no order, the last page of a subject goes back to the subject page, as before.
    page.goto(base + '#/l/' + last_bio)
    page.wait_for_selector('.player')
    page.get_by_role('button', name='Already Known').first.click()
    page.wait_for_timeout(600)
    check(f'{tag}: with no order, a finished subject returns to its page', hash_of(page).startswith('#/s/'), hash_of(page))

    # Autoplay off: a listed subject still plays its next page when a recording ends...
    page.goto(base + '#/plan')
    page.wait_for_selector('#order-on-economics')
    page.locator('#order-on-biology').check()
    settle(page)
    page.locator('label.switch', has_text='Autoplay the next page').click()
    settle(page)
    check(f'{tag}: Autoplay is off', prefs(page).get('autoplayNext') is False)
    page.goto(base + '#/l/' + bio_keys[0])
    page.wait_for_selector('.player')
    finish_recording(page)
    check(f'{tag}: listed subject autoplays with Autoplay off', hash_of(page) == '#/l/' + bio_keys[1], hash_of(page))

    # With Autoplay on, an unlisted subject hands over to the list (2026-12-11: it kept repeating its own subject).
    page.goto(base + '#/plan')
    page.wait_for_selector('#order-on-economics')
    page.locator('label.switch', has_text='Autoplay the next page').click()
    settle(page)
    check(f'{tag}: Autoplay is back on', prefs(page).get('autoplayNext') is True)
    page.locator('#order-on-biology').uncheck()
    page.locator('#order-on-economics').check()
    settle(page)
    page.goto(base + '#/l/' + bio_keys[0])
    page.wait_for_selector('.player')
    finish_recording(page)
    handed = hash_of(page)
    check(f'{tag}: unlisted subject hands over to the listed one', handed.startswith('#/l/economics/'), handed)
    page.goto(base + '#/plan')
    page.wait_for_selector('#order-on-economics')
    page.locator('#order-on-economics').uncheck()
    page.locator('#order-on-biology').check()
    page.locator('label.switch', has_text='Autoplay the next page').click()
    settle(page)

    # ...while an unlisted subject does not when Autoplay is off.
    page.goto(base + '#/plan')
    page.wait_for_selector('#order-on-economics')
    page.locator('#order-on-biology').uncheck()
    settle(page)
    page.goto(base + '#/l/' + bio_keys[0])
    page.wait_for_selector('.player')
    finish_recording(page)
    check(f'{tag}: unlisted subject stays put with Autoplay off', hash_of(page) == '#/l/' + bio_keys[0], hash_of(page))

    check(f'{tag}: no page errors', not errors, '; '.join(errors[:3]))
    ctx.close()


def main():
    srv, base = serve(ROOT)
    econ_keys = text_keys(ROOT, 'economics')
    bio_keys = text_keys(ROOT, 'biology')
    try:
        with sync_playwright() as pw:
            args = ['--mute-audio', '--disable-audio-output', '--autoplay-policy=no-user-gesture-required']
            try:
                browser = pw.chromium.launch(headless=True, args=args)
            except Exception:
                browser = pw.chromium.launch(headless=True, channel='chrome', args=args)   # installed Google Chrome
            try:
                for width in (1280, 390):
                    run(browser, width, base, econ_keys, bio_keys)
            finally:
                browser.close()
    finally:
        srv.shutdown()
        srv.server_close()
    failed = [n for n, ok in results if not ok]
    print(f'\n{len(results) - len(failed)} passed, {len(failed)} failed')
    for n in failed:
        print('  FAILED:', n)
    sys.exit(1 if failed else 0)


if __name__ == '__main__':
    main()
