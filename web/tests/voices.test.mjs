// Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
// help@batesai.org · https://batesai.org
// Unit tests for narration voices (CONTRACT v4): js/voices.js, the voice preference and the
// catalog-driven credits — run with: node --test 'web/tests/*.test.mjs'
import test from 'node:test';
import assert from 'node:assert/strict';
import {
  isVoiceId, legacyVoiceId, lessonNarrations, pickNarration, catalogVoices, voiceLabel, voiceOptions,
  narrationName, scalePosition, createPositionLengths, POSITION_LENGTHS_KEY,
} from '../js/voices.js';
import { normalizePrefs, createPrefs, DEFAULT_PREFS } from '../js/prefs.js';
import { voiceCredit, voiceLine } from '../js/credits.js';

const KEY = 'biology/m01-cells/l01-what-is-life';
const NOVA = { id: 'nova', voice: 'kokoro:af_nova', audio: `audio/v/nova/${KEY}.mp3`, durationSec: 300 };
const JOHN = { id: 'john', voice: 'piper:en_US-john-medium', audio: `audio/${KEY}.mp3`, durationSec: 420 };

function memoryStorage(initial = {}) {
  const m = new Map(Object.entries(initial));
  return { getItem: (k) => (m.has(k) ? m.get(k) : null), setItem: (k, v) => m.set(k, String(v)), removeItem: (k) => m.delete(k) };
}

test('voices: a page lists its recordings in order, default first', () => {
  const list = lessonNarrations({ audio: NOVA.audio, voice: NOVA.voice, durationSec: 300, narrations: [NOVA, JOHN] });
  assert.deepEqual(list, [NOVA, JOHN]);
  assert.equal(pickNarration(list, null), list[0], 'automatic = the page default');
  assert.equal(pickNarration(list, 'john'), list[1], 'the listener’s voice when it has recorded the page');
  assert.equal(pickNarration(list, 'someone-else'), list[0], 'otherwise the default');
  assert.equal(pickNarration([], 'john'), null);
  assert.equal(pickNarration(undefined, 'john'), null);
});

test('voices: data from before v4 (audio + voice only) still gives one recording', () => {
  const list = lessonNarrations({ audio: JOHN.audio, voice: JOHN.voice, durationSec: 420 });
  assert.deepEqual(list, [JOHN]);
  assert.equal(legacyVoiceId('piper:en_GB-cori-medium'), 'piper-en-gb-cori-medium');
  assert.equal(legacyVoiceId(''), 'recording');
  assert.equal(legacyVoiceId(null), 'recording');
  assert.ok(isVoiceId(legacyVoiceId('x:' + 'A'.repeat(80))));
  assert.deepEqual(lessonNarrations({ audio: null, voice: null, narrations: [] }), []);
  assert.deepEqual(lessonNarrations(null), []);
});

test('voices: unusable or unsafe recordings are dropped, never played', () => {
  const list = lessonNarrations({ narrations: [
    { id: 'evil', voice: 'x:y', audio: 'https://evil.example/a.mp3', durationSec: 10 },
    { id: 'up', voice: 'x:y', audio: 'audio/../../secret.mp3', durationSec: 10 },
    { id: 'abs', voice: 'x:y', audio: '/etc/passwd', durationSec: 10 },
    { id: 'Bad Id', voice: 'x:y', audio: 'audio/a.mp3', durationSec: 10 },
    { id: 'ok', voice: '<script>', audio: 'audio/v/ok/a.mp3', durationSec: 'NaN' },
    { id: 'ok', voice: 'x:y', audio: 'audio/v/ok/b.mp3', durationSec: 5 },
    null, 'junk', 7,
  ] });
  assert.deepEqual(list, [{ id: 'ok', voice: '', audio: 'audio/v/ok/a.mp3', durationSec: 0 }]);
  assert.equal(isVoiceId('nova'), true);
  assert.equal(isVoiceId('nova-2'), true);
  for (const bad of ['', 'Nova', 'a b', '-a', 'a-', 'a--b', 'x'.repeat(33), null, 5, {}]) assert.equal(isVoiceId(bad), false, String(bad));
});

test('voices: the catalog list is validated and keeps its order', () => {
  const voices = catalogVoices({ voices: [
    { id: 'nova', voice: 'kokoro:af_nova', name: ' Nova ', gender: 'female', accent: 'US English', style: 'Warm', engineName: 'Kokoro',
      engineUrl: 'https://example.org/kokoro', engineLicence: 'Apache-2.0', credit: 'A voice.', licence: 'Apache-2.0',
      licenceUrl: 'javascript:alert(1)', recordings: 12 },
    { id: 'john', voice: 'piper:en_US-john-medium', name: 'John', recordings: -4 },
    { id: 'john', voice: 'piper:other', name: 'Duplicate' },
    { id: 'NOPE', name: 'Bad id' }, { id: 'noname' }, null,
  ] });
  assert.deepEqual(voices.map((v) => v.id), ['nova', 'john']);
  assert.equal(voices[0].name, 'Nova');
  assert.equal(voices[0].licenceUrl, '', 'only https links are kept');
  assert.equal(voices[0].engineUrl, 'https://example.org/kokoro');
  assert.equal(voices[0].recordings, 12);
  assert.equal(voices[1].recordings, 0);
  assert.equal(voiceLabel(voices[0]), 'Nova · female, US English');
  assert.equal(voiceLabel(voices[1]), 'John');
  assert.deepEqual(catalogVoices({}), []);
  assert.deepEqual(catalogVoices(null), []);
  assert.deepEqual(catalogVoices({ voices: 'nope' }), []);
});

test('voices: the picker shows every catalog voice and marks the ones that have not read this page', () => {
  const voices = catalogVoices({ voices: [{ id: 'nova', name: 'Nova', gender: 'female' }, { id: 'john', name: 'John' }, { id: 'sky', name: 'Sky' }] });
  const rows = voiceOptions(voices, [JOHN, { id: 'guest', voice: '', audio: 'audio/v/guest/a.mp3', durationSec: 9 }]);
  assert.deepEqual(rows, [
    { id: 'nova', name: 'Nova', label: 'Nova · female', available: false },
    { id: 'john', name: 'John', label: 'John', available: true },
    { id: 'sky', name: 'Sky', label: 'Sky', available: false },
    { id: 'guest', name: 'guest', label: 'guest', available: true },
  ]);
  assert.equal(narrationName(voices, JOHN), 'John');
  assert.equal(narrationName(voices, { id: 'guest' }), 'guest');
  assert.equal(narrationName(voices, null), '');
  assert.deepEqual(voiceOptions([], []), []);
});

test('voices: a saved position maps to the same place in a faster or slower recording', () => {
  assert.equal(scalePosition(210, 420, 300), 150, 'halfway stays halfway');
  assert.equal(scalePosition(150, 300, 420), 210);
  assert.equal(scalePosition(100, 300, 303), 100, 'near-identical lengths: unchanged');
  assert.equal(scalePosition(100, 0, 300), 100, 'unknown saved length: unchanged');
  assert.equal(scalePosition(100, 300, 0), 100);
  assert.equal(scalePosition(1000, 300, 200), 200, 'never past the end');
  assert.equal(scalePosition(-5, 300, 200), 0);
  assert.equal(scalePosition('x', 300, 200), 0);
});

test('voices: recording lengths are remembered per page on this device, bounded', () => {
  const storage = memoryStorage();
  const mem = createPositionLengths(storage);
  assert.equal(mem.get(KEY), 0);
  mem.set(KEY, 419.6);
  assert.equal(mem.get(KEY), 420);
  mem.set(KEY, 0); mem.set('', 10); mem.set(KEY, NaN);
  assert.equal(mem.get(KEY), 420, 'bad values are ignored');
  for (let i = 0; i < 260; i++) mem.set(`s/m/l${i}`, 100 + i);
  const all = JSON.parse(storage.getItem(POSITION_LENGTHS_KEY));
  assert.equal(Object.keys(all).length, 200);
  assert.equal(mem.get(KEY), 0, 'the oldest entries are dropped first');
  assert.equal(mem.get('s/m/l259'), 359);
  assert.equal(createPositionLengths(memoryStorage({ [POSITION_LENGTHS_KEY]: 'not json' })).get(KEY), 0);
  assert.equal(createPositionLengths(memoryStorage({ [POSITION_LENGTHS_KEY]: '[1,2]' })).get(KEY), 0);
  const broken = { getItem() { throw new Error('blocked'); }, setItem() { throw new Error('blocked'); } };
  const safe = createPositionLengths(broken);
  safe.set(KEY, 10);
  assert.equal(safe.get(KEY), 0);
  assert.equal(createPositionLengths(null).get(KEY), 0);
});

test('prefs: the narration voice is remembered; junk falls back to automatic', () => {
  assert.equal(normalizePrefs({ rate: 3 }).rate, 3, 'speed goes up to 3x');
  assert.equal(normalizePrefs({ rate: 3.5 }).rate, 1, 'above 3x falls back to normal speed');
  assert.equal(normalizePrefs({ rate: 0.5 }).rate, 1, 'below 0.75x falls back to normal speed');
  assert.equal(DEFAULT_PREFS.voice, null);
  assert.equal(normalizePrefs({ voice: 'nova' }).voice, 'nova');
  for (const bad of ['Nova!', '', 7, {}, '../x', 'x'.repeat(40)]) assert.equal(normalizePrefs({ voice: bad }).voice, null, String(bad));
  assert.deepEqual(normalizePrefs({ mode: 'audio', rate: 1.5, autoplayNext: false }), { rate: 1.5, autoplayNext: false, voice: null, subjectOrder: [], voiceMode: 'one', voiceList: [] }); // unknown mode key is ignored
  const storage = memoryStorage();
  const prefs = createPrefs(storage);
  prefs.set({ voice: 'john' });
  assert.equal(createPrefs(storage).get().voice, 'john');
  prefs.set({ voice: null });
  assert.equal(createPrefs(storage).get().voice, null, 'null returns to automatic');
});

test('credits: a catalog voice is credited from the catalog; others fall back to the built-in map', () => {
  const voices = catalogVoices({ voices: [{ id: 'nova', voice: 'kokoro:af_nova', name: 'Nova', accent: 'US English', engineName: 'Kokoro',
    engineUrl: 'https://example.org/k', engineLicence: 'Apache-2.0', credit: 'Voice pack by its authors.', licence: 'Apache-2.0', licenceUrl: 'https://example.org/l' }] });
  const c = voiceCredit('kokoro:af_nova', voices);
  assert.deepEqual(c, { id: 'kokoro:af_nova', known: true, name: 'Nova', accent: 'US English', engine: 'Kokoro', engineUrl: 'https://example.org/k',
    engineLicence: 'Apache-2.0', dataset: 'Voice pack by its authors.', licence: 'Apache-2.0', url: 'https://example.org/l' });
  assert.equal(voiceLine('kokoro:af_nova', voices), 'Narrated by Kokoro · Nova voice (US English)');
  assert.equal(voiceLine('piper:en_US-john-medium', voices), 'Narrated by Piper TTS · John voice (US English)', 'not in the catalog: the map');
  assert.equal(voiceCredit('kokoro:af_nova').known, false, 'without a catalog an unknown voice shows its id');
  assert.equal(voiceLine('kokoro:af_nova'), 'Narrated by voice kokoro:af_nova');
  assert.equal(voiceCredit('kokoro:af_nova', 'junk').known, false);
});

import { rotationVoice, normalizeVoiceList } from '../js/voices.js';

const have = [{ id: 'hadley' }, { id: 'trevor' }, { id: 'harper' }];

test('rotation: list order takes turns, skips unrecorded voices and keeps a page on its voice', () => {
  const list = ['trevor', 'easton', 'harper'];
  const at = (lessonKey, last) => rotationVoice({ mode: 'list', list, narrations: have, lessonKey, last });
  assert.equal(at('a', null), 'trevor');
  assert.equal(at('b', { key: 'a', id: 'trevor' }), 'harper');
  assert.equal(at('c', { key: 'b', id: 'harper' }), 'trevor');
  assert.equal(at('b', { key: 'b', id: 'harper' }), 'harper');
});

test('rotation: random picks from the list and not the same voice twice running', () => {
  for (const r of [0, 0.5, 0.999]) {
    const id = rotationVoice({ mode: 'random', list: ['hadley', 'trevor'], narrations: have, lessonKey: 'b', last: { key: 'a', id: 'hadley' }, rand: () => r });
    assert.equal(id, 'trevor');
  }
});

test('rotation: off, or nothing usable, gives null', () => {
  assert.equal(rotationVoice({ mode: 'one', list: ['hadley'], narrations: have, lessonKey: 'a' }), null);
  assert.equal(rotationVoice({ mode: 'list', list: ['john'], narrations: have, lessonKey: 'a' }), null);
  assert.equal(rotationVoice({ mode: 'random', list: [], narrations: have, lessonKey: 'a' }), null);
});

test('voice rotation preferences are validated', () => {
  assert.deepEqual(normalizeVoiceList(['trevor', 'trevor', '../x', 3]), ['trevor']);
  assert.equal(normalizePrefs({ voiceMode: 'shuffle' }).voiceMode, 'one');
  assert.deepEqual(normalizePrefs({ voiceMode: 'random', voiceList: ['harper'] }).voiceList, ['harper']);
});
