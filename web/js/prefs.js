// Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
// help@batesai.org · https://batesai.org
//
// Player preferences, localStorage `sm.prefs.v1` (CONTRACT "Progress model").

import { safeLocalStorage } from './progress.js';
import { isVoiceId } from './voices.js';
import { normalizeSubjectOrder } from './subject-order.js';

export const PREFS_KEY = 'sm.prefs.v1';
export const RATES = Object.freeze([0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3]);
export const MIN_RATE = 0.75;
export const MAX_RATE = 3;
// voice: a narration voice id from catalog.voices, or null for automatic (each page's default voice).
// subjectOrder: subject ids that play one after another in this order (js/subject-order.js); [] = off.
export const DEFAULT_PREFS = Object.freeze({ rate: 1, autoplayNext: true, voice: null, subjectOrder: Object.freeze([]) });

export function normalizePrefs(p) {
  const out = { ...DEFAULT_PREFS, subjectOrder: [] };
  if (p && typeof p === 'object') {
    const r = Number(p.rate);
    if (Number.isFinite(r) && r >= MIN_RATE && r <= MAX_RATE) out.rate = r;
    if (typeof p.autoplayNext === 'boolean') out.autoplayNext = p.autoplayNext;
    if (isVoiceId(p.voice)) out.voice = p.voice;
    out.subjectOrder = normalizeSubjectOrder(p.subjectOrder);
  }
  return out;
}

export function createPrefs(storage = safeLocalStorage()) {
  let prefs = load();
  const listeners = new Set();
  function load() {
    try {
      const raw = storage && storage.getItem(PREFS_KEY);
      return normalizePrefs(raw ? JSON.parse(raw) : null);
    } catch {
      return { ...DEFAULT_PREFS, subjectOrder: [] };
    }
  }
  return {
    get: () => ({ ...prefs }),
    set(patch) {
      prefs = normalizePrefs({ ...prefs, ...patch });
      try { if (storage) storage.setItem(PREFS_KEY, JSON.stringify(prefs)); } catch { /* ignore */ }
      for (const fn of [...listeners]) fn({ ...prefs });
      return { ...prefs };
    },
    reload() { prefs = load(); for (const fn of [...listeners]) fn({ ...prefs }); },
    subscribe(fn) { listeners.add(fn); return () => listeners.delete(fn); },
  };
}
