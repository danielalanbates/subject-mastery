// Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
// help@batesai.org · https://batesai.org
//
// Narration voices (CONTRACT v4). A page can be recorded by several voices:
//   lesson.narrations = [{ id, voice, audio, durationSec }]   first = the page's default
//   catalog.voices    = [{ id, voice, name, gender, accent, style, engineName, credit, … }]
// The listener's choice is prefs.voice (a voice id, or null for "automatic"). A page the
// chosen voice has not recorded yet plays its default narration instead, so a new voice can
// roll out page by page. Data from before v4 (only `audio` and `voice`) still works.
// Rotation (prefs.voiceMode 'list' or 'random' with prefs.voiceList): each new page takes the next
// of the listener's voices in their order, or a random one; a page keeps the voice it played with.
// Pure functions plus two small localStorage helpers; no DOM.

const VOICE_ID_RE = /^[a-z0-9]+(-[a-z0-9]+)*$/;
const VOICE_TAG_RE = /^[a-z0-9]+:[A-Za-z0-9_.-]{1,64}$/;
const AUDIO_PATH_RE = /^[A-Za-z0-9._/-]+$/;

export function isVoiceId(v) {
  return typeof v === 'string' && v.length <= 32 && VOICE_ID_RE.test(v);
}

export function isVoiceTag(v) {
  return typeof v === 'string' && VOICE_TAG_RE.test(v);
}

/** Only a plain relative path (no scheme, no leading slash, no ..); the same rule as data.js safeAudioPath. */
function safePath(p) {
  if (typeof p !== 'string' || !p) return null;
  if (!AUDIO_PATH_RE.test(p) || p.startsWith('/') || p.split('/').includes('..')) return null;
  return p;
}

/** The voice id for a pre-v4 lesson, which names only its engine:model tag. */
export function legacyVoiceId(tag) {
  if (tag === 'piper:en_US-john-medium') return 'john';
  const slug = String(tag || '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 32).replace(/-+$/, '');
  return slug || 'recording';
}

/** A lesson's recordings, validated, default first. Entries the player cannot use are dropped. */
export function lessonNarrations(lesson) {
  const out = [];
  const seen = new Set();
  const add = (id, voice, audio, durationSec) => {
    const path = safePath(audio);
    if (!path || !isVoiceId(id) || seen.has(id)) return;
    seen.add(id);
    const d = Number(durationSec);
    out.push({ id, voice: isVoiceTag(voice) ? voice : '', audio: path, durationSec: Number.isFinite(d) && d > 0 ? d : 0 });
  };
  if (lesson && Array.isArray(lesson.narrations)) {
    for (const n of lesson.narrations) if (n && typeof n === 'object') add(n.id, n.voice, n.audio, n.durationSec);
  }
  if (!out.length && lesson && lesson.audio) add(legacyVoiceId(lesson.voice), lesson.voice, lesson.audio, lesson.durationSec);
  return out;
}

/** The listener's voice if it has recorded this page, otherwise the page's default. null when there is no recording. */
export function pickNarration(narrations, preferredId) {
  if (!Array.isArray(narrations) || !narrations.length) return null;
  return narrations.find((n) => n.id === preferredId) || narrations[0];
}

export const VOICE_MODES = Object.freeze(['one', 'list', 'random']);
export const MAX_VOICE_LIST = 20;

/** A clean, de-duplicated list of voice ids in the listener's order. */
export function normalizeVoiceList(list) {
  if (!Array.isArray(list)) return [];
  return [...new Set(list.filter(isVoiceId))].slice(0, MAX_VOICE_LIST);
}

/**
 * The voice a page plays under rotation, or null when rotation is off or no listed voice has
 * recorded it. `last` is `{ key, id }`, the page and voice last heard: that page keeps its voice.
 */
export function rotationVoice({ mode, list, narrations, lessonKey, last, rand = Math.random }) {
  if (mode !== 'list' && mode !== 'random') return null;
  const have = new Set((narrations || []).map((n) => n.id));
  if (last && last.key === lessonKey && have.has(last.id)) return last.id;
  const order = normalizeVoiceList(list);
  const usable = order.filter((id) => have.has(id));
  if (!usable.length) return null;
  if (mode === 'random') {
    const others = usable.length > 1 && last ? usable.filter((id) => id !== last.id) : usable;
    return others[Math.min(others.length - 1, Math.floor(rand() * others.length))];
  }
  const at = last ? order.indexOf(last.id) : -1;
  for (let step = 1; step <= order.length; step++) {
    const id = order[(at + step) % order.length];
    if (have.has(id)) return id;
  }
  return null;
}

export const VOICE_TURN_KEY = 'sm.voiceturn.v1';

/** Remembers, on this device, the last page and voice heard, so rotation carries on from it. */
export function createVoiceTurns(storage) {
  return {
    get() {
      try {
        const v = JSON.parse((storage && storage.getItem(VOICE_TURN_KEY)) || 'null');
        return v && typeof v.key === 'string' && isVoiceId(v.id) ? { key: v.key, id: v.id } : null;
      } catch {
        return null;
      }
    },
    set(key, id) {
      if (typeof key !== 'string' || !key || !isVoiceId(id)) return;
      try { if (storage) storage.setItem(VOICE_TURN_KEY, JSON.stringify({ key, id })); } catch { /* storage full or blocked */ }
    },
  };
}

const text = (v, max) => (typeof v === 'string' ? v.trim().slice(0, max) : '');
const httpsUrl = (v) => (typeof v === 'string' && /^https:\/\/[^\s"'<>]{1,300}$/.test(v) ? v : '');

/** catalog.voices, validated, in the catalog's (preference) order. */
export function catalogVoices(catalog) {
  const out = [];
  const seen = new Set();
  const list = catalog && Array.isArray(catalog.voices) ? catalog.voices : [];
  for (const v of list) {
    if (!v || typeof v !== 'object' || !isVoiceId(v.id) || seen.has(v.id)) continue;
    const name = text(v.name, 40);
    if (!name) continue;
    seen.add(v.id);
    out.push({
      id: v.id,
      voice: isVoiceTag(v.voice) ? v.voice : '',
      name,
      gender: text(v.gender, 20),
      accent: text(v.accent, 40),
      style: text(v.style, 80),
      engineName: text(v.engineName, 60),
      engineUrl: httpsUrl(v.engineUrl),
      engineLicence: text(v.engineLicence, 60),
      credit: text(v.credit, 300),
      licence: text(v.licence, 80),
      licenceUrl: httpsUrl(v.licenceUrl),
      recordings: Number.isInteger(v.recordings) && v.recordings >= 0 ? v.recordings : 0,
    });
  }
  return out;
}

/** "John · male, US English" — the short label for a voice in a picker. */
export function voiceLabel(v) {
  const bits = [v.gender, v.accent].filter(Boolean).join(', ');
  return bits ? `${v.name} · ${bits}` : v.name;
}

/**
 * Picker rows for one page: every catalog voice in order, then any recording whose voice the
 * catalog does not list. `available` is false when that voice has not recorded this page.
 */
export function voiceOptions(voices, narrations) {
  const have = new Map((narrations || []).map((n) => [n.id, n]));
  const rows = (voices || []).map((v) => ({ id: v.id, name: v.name, label: voiceLabel(v), available: have.has(v.id) }));
  const listed = new Set(rows.map((r) => r.id));
  for (const n of narrations || []) {
    if (!listed.has(n.id)) rows.push({ id: n.id, name: n.id, label: n.id, available: true });
  }
  return rows;
}

/** The display name of a narration's voice. */
export function narrationName(voices, narration) {
  if (!narration) return '';
  const v = (voices || []).find((x) => x.id === narration.id);
  return v ? v.name : narration.id;
}

/**
 * Voices read at different speeds, so a saved position (seconds) from one recording is mapped
 * to the same place in another by proportion. Unchanged when either length is unknown or the
 * two recordings are effectively the same length.
 */
export function scalePosition(position, savedDuration, duration) {
  const p = Number(position);
  const from = Number(savedDuration);
  const to = Number(duration);
  if (!Number.isFinite(p) || p <= 0) return 0;
  if (!Number.isFinite(from) || !Number.isFinite(to) || from <= 0 || to <= 0) return p;
  if (Math.abs(from - to) / to < 0.02) return Math.min(p, to);
  return Math.min(to, Math.max(0, (p / from) * to));
}

export const POSITION_LENGTHS_KEY = 'sm.poslen.v1';
const MAX_REMEMBERED = 200;

/**
 * Remembers, on this device only, how long the recording was when a page's position was last
 * saved (`{ "<lesson key>": seconds }`), so resuming with another voice lands in the same place.
 */
export function createPositionLengths(storage) {
  function load() {
    try {
      const raw = storage && storage.getItem(POSITION_LENGTHS_KEY);
      const obj = raw ? JSON.parse(raw) : null;
      return obj && typeof obj === 'object' && !Array.isArray(obj) ? obj : {};
    } catch {
      return {};
    }
  }
  return {
    get(key) {
      const d = Number(load()[key]);
      return Number.isFinite(d) && d > 0 ? d : 0;
    },
    set(key, durationSec) {
      const d = Number(durationSec);
      if (typeof key !== 'string' || !key || !Number.isFinite(d) || d <= 0) return;
      const all = load();
      if (Math.round(Number(all[key])) === Math.round(d)) return;
      delete all[key];
      all[key] = Math.round(d);
      const keys = Object.keys(all);
      for (const k of keys.slice(0, Math.max(0, keys.length - MAX_REMEMBERED))) delete all[k];
      try { if (storage) storage.setItem(POSITION_LENGTHS_KEY, JSON.stringify(all)); } catch { /* storage full or blocked */ }
    },
  };
}
