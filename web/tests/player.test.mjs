// Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
// help@batesai.org · https://batesai.org
// Unit tests for the audio engine's event subscriptions (js/player.js): unsubscribing
// after destroy() must not throw — the lesson screen unbinds its handlers on the
// recording-error path, after the engine has already cleared its emitter.
// Run with: node --test 'web/tests/*.test.mjs'
import test from 'node:test';
import assert from 'node:assert/strict';

class FakeAudio {
  constructor() {
    this.paused = true;
    this.currentTime = 0;
    this.duration = NaN;
    this.error = null;
    this.listeners = new Map();
  }
  addEventListener(evt, fn) {
    if (!this.listeners.has(evt)) this.listeners.set(evt, new Set());
    this.listeners.get(evt).add(fn);
  }
  play() { this.paused = false; }
  pause() { this.paused = true; }
  load() {}
  removeAttribute() {}
  fire(evt) { for (const fn of this.listeners.get(evt) || []) fn(); }
}

globalThis.Audio = FakeAudio;
const { createAudioEngine } = await import('../js/player.js');

test('player: unsubscribe stops events and is safe to call twice', () => {
  const eng = createAudioEngine('x.mp3');
  let calls = 0;
  const off = eng.on('state', () => { calls += 1; });
  eng.el.fire('play');
  assert.equal(calls, 1);
  off();
  off();
  eng.el.fire('pause');
  assert.equal(calls, 1);
});

test('player: unsubscribe after destroy does not throw (recording-error path)', () => {
  const eng = createAudioEngine('missing.mp3');
  const offs = [eng.on('state', () => {}), eng.on('error', () => {}), eng.on('time', () => {})];
  eng.destroy();
  for (const off of offs) assert.doesNotThrow(off);
});
