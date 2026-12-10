// Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
// help@batesai.org · https://batesai.org
//
// Subject order for autoplay (Account settings, pref `subjectOrder` in sm.prefs.v1).
// The learner picks the subjects that should play one after another and their order.
// A page in a listed subject autoplays its next page as usual; when that subject runs out,
// playback moves on to the resume point of the next listed subject (skipping subjects that
// are already known or have no recorded text). Pure list operations: no DOM, no storage.

import { isSlug, resumeKey } from './tree.js';

export const MAX_SUBJECT_ORDER = 50;

/** A clean, de-duplicated list of subject ids, in the learner's order. Unknown shapes are dropped. */
export function normalizeSubjectOrder(list) {
  if (!Array.isArray(list)) return [];
  const seen = new Set();
  const out = [];
  for (const s of list) {
    if (typeof s !== 'string' || !isSlug(s) || seen.has(s)) continue;
    seen.add(s);
    out.push(s);
    if (out.length >= MAX_SUBJECT_ORDER) break;
  }
  return out;
}

/** Include a subject (appended at the end) or leave it out again. */
export function toggleSubject(order, id) {
  if (order.includes(id)) return order.filter((s) => s !== id);
  if (order.length >= MAX_SUBJECT_ORDER || !isSlug(id)) return order.slice();
  return [...order, id];
}

/** Swap a listed subject with its neighbour: dir -1 moves it earlier, +1 later. Edges are no-ops. */
export function moveSubject(order, id, dir) {
  const i = order.indexOf(id);
  const j = i + (dir < 0 ? -1 : 1);
  if (i < 0 || j < 0 || j >= order.length) return order.slice();
  const out = order.slice();
  [out[i], out[j]] = [out[j], out[i]];
  return out;
}

/**
 * The subject that follows `subjectId` in the order, or null when it is last, not listed,
 * or the order is empty. Use resumeInOrder to skip subjects with nothing left to play.
 */
export function nextSubjectInOrder(order, subjectId) {
  const i = order.indexOf(subjectId);
  if (i < 0 || i + 1 >= order.length) return null;
  return order[i + 1];
}

export function inSubjectOrder(order, subjectId) {
  return order.includes(subjectId);
}

/**
 * First lesson to play from `order[startAt]` onwards: the resume point of the first subject
 * that still has a page neither completed nor known (CONTRACT v2 resume rule). Subjects that
 * fail to load are skipped. Returns { subjectId, title, key } or null.
 *   load(id)      -> Promise<subject index> (js/data.js getSubject)
 *   progress      -> the progress map (store.all())
 */
export async function resumeInOrder(order, startAt, { load, progress }) {
  for (let i = Math.max(0, startAt); i < order.length; i++) {
    let index;
    try {
      index = await load(order[i]);
    } catch {
      continue;
    }
    const key = resumeKey(index, index.id, progress);
    if (key) return { subjectId: order[i], title: index.title, key };
  }
  return null;
}
