// Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
// help@batesai.org · https://batesai.org
// Unit tests for the autoplay subject order (js/subject-order.js) and its preference
// (js/prefs.js `subjectOrder`) — run with: node --test 'web/tests/*.test.mjs'
import test from 'node:test';
import assert from 'node:assert/strict';
import {
  normalizeSubjectOrder, toggleSubject, moveSubject, nextSubjectInOrder, inSubjectOrder, resumeInOrder, turnOrder, MAX_SUBJECT_ORDER,
} from '../js/subject-order.js';
import { indexSubject } from '../js/tree.js';
import { normalizePrefs, DEFAULT_PREFS } from '../js/prefs.js';

function subject(id, title, lessons) {
  return indexSubject({
    id, title, color: '#2f855a',
    modules: [{ id: 'm01-start', title: 'Start', lessons: lessons.map((k) => ({ id: k, title: k, minutes: 5, hasAudio: true, hasText: true })) }],
  });
}
const BIO = subject('biology', 'Biology', ['l01-cells', 'l02-genes']);
const ECON = subject('economics', 'Economics', ['l01-supply', 'l02-demand']);
const CHEM = subject('chemistry', 'Chemistry', ['l01-atoms']);
const INDEXES = new Map([BIO, ECON, CHEM].map((i) => [i.id, i]));
const load = async (id) => { if (!INDEXES.has(id)) throw new Error('no ' + id); return INDEXES.get(id); };

test('normalizeSubjectOrder keeps the learner order, drops duplicates, bad ids and non-arrays', () => {
  assert.deepEqual(normalizeSubjectOrder(['economics', 'biology', 'economics']), ['economics', 'biology']);
  assert.deepEqual(normalizeSubjectOrder(['Bad Id', '../x', 42, null, 'chemistry']), ['chemistry']);
  assert.deepEqual(normalizeSubjectOrder('biology'), []);
  assert.deepEqual(normalizeSubjectOrder(undefined), []);
  const many = Array.from({ length: MAX_SUBJECT_ORDER + 10 }, (_, i) => `s${i}`);
  assert.equal(normalizeSubjectOrder(many).length, MAX_SUBJECT_ORDER);
});

test('toggleSubject appends a new subject and removes a listed one', () => {
  let o = toggleSubject([], 'biology');
  o = toggleSubject(o, 'economics');
  assert.deepEqual(o, ['biology', 'economics']);
  assert.deepEqual(toggleSubject(o, 'biology'), ['economics']);
  assert.deepEqual(toggleSubject(o, 'Not Valid'), o, 'invalid ids are ignored');
});

test('moveSubject swaps with the neighbour and ignores the edges', () => {
  const o = ['biology', 'economics', 'chemistry'];
  assert.deepEqual(moveSubject(o, 'economics', -1), ['economics', 'biology', 'chemistry']);
  assert.deepEqual(moveSubject(o, 'economics', 1), ['biology', 'chemistry', 'economics']);
  assert.deepEqual(moveSubject(o, 'biology', -1), o, 'first cannot move earlier');
  assert.deepEqual(moveSubject(o, 'chemistry', 1), o, 'last cannot move later');
  assert.deepEqual(moveSubject(o, 'physics', 1), o, 'unlisted subject is unchanged');
  assert.notEqual(moveSubject(o, 'biology', 1), o, 'returns a new array');
});

test('nextSubjectInOrder and inSubjectOrder follow the list', () => {
  const o = ['biology', 'economics'];
  assert.equal(nextSubjectInOrder(o, 'biology'), 'economics');
  assert.equal(nextSubjectInOrder(o, 'economics'), null, 'last has no successor');
  assert.equal(nextSubjectInOrder(o, 'chemistry'), null, 'unlisted has no successor');
  assert.equal(inSubjectOrder(o, 'biology'), true);
  assert.equal(inSubjectOrder(o, 'chemistry'), false);
});

test('resumeInOrder starts at the first listed subject with something left, skipping finished ones', async () => {
  const order = ['biology', 'economics', 'chemistry'];
  const progress = { 'biology/m01-start/l01-cells': { status: 'completed' }, 'biology/m01-start/l02-genes': { status: 'known' } };
  const first = await resumeInOrder(order, 0, { load, progress });
  assert.deepEqual(first, { subjectId: 'economics', title: 'Economics', key: 'economics/m01-start/l01-supply' });

  const fromChem = await resumeInOrder(order, 2, { load, progress });
  assert.equal(fromChem.subjectId, 'chemistry');
  assert.equal(fromChem.key, 'chemistry/m01-start/l01-atoms');
});

test('resumeInOrder resumes mid-subject where the learner left off', async () => {
  const progress = { 'economics/m01-start/l01-supply': { status: 'in_progress', position: 42 } };
  const r = await resumeInOrder(['economics'], 0, { load, progress });
  assert.equal(r.key, 'economics/m01-start/l01-supply', 'in progress is not done, so it is the resume point');
});

test('resumeInOrder returns null when everything listed is done or unavailable', async () => {
  const progress = {
    'biology/m01-start/l01-cells': { status: 'completed' }, 'biology/m01-start/l02-genes': { status: 'completed' },
    'economics/m01-start/l01-supply': { status: 'known' }, 'economics/m01-start/l02-demand': { status: 'known' },
  };
  assert.equal(await resumeInOrder(['biology', 'economics', 'missing'], 0, { load, progress }), null);
  assert.equal(await resumeInOrder([], 0, { load, progress }), null);
});

test('the subject order preference is normalized and defaults to off', () => {
  assert.deepEqual(DEFAULT_PREFS.subjectOrder, []);
  assert.deepEqual(normalizePrefs(null).subjectOrder, []);
  assert.deepEqual(normalizePrefs({ subjectOrder: ['chemistry', 'biology', 'chemistry', 7] }).subjectOrder, ['chemistry', 'biology']);
  assert.deepEqual(normalizePrefs({ subjectOrder: 'biology' }).subjectOrder, []);
  // A fresh object each time: callers cannot change the defaults by editing the result.
  normalizePrefs(null).subjectOrder.push('biology');
  assert.deepEqual(normalizePrefs(null).subjectOrder, []);
});

test('turnOrder: autoplay takes turns, starting after the current subject and ending with it', () => {
  // Biology is first: the next turn goes to Economics, then Chemistry, then back to Biology.
  assert.deepEqual(turnOrder(['biology', 'economics', 'chemistry'], 'biology'), ['economics', 'chemistry', 'biology']);
  assert.deepEqual(turnOrder(['biology', 'economics', 'chemistry'], 'economics'), ['chemistry', 'biology', 'economics']);
  // The last subject wraps to the first.
  assert.deepEqual(turnOrder(['biology', 'economics', 'chemistry'], 'chemistry'), ['biology', 'economics', 'chemistry']);
  // One listed subject: its own turn comes round again.
  assert.deepEqual(turnOrder(['biology'], 'biology'), ['biology']);
  // A subject that is not listed gets the whole order unchanged.
  assert.deepEqual(turnOrder(['biology', 'economics'], 'history'), ['biology', 'economics']);
  assert.deepEqual(turnOrder([], 'biology'), []);
  // A fresh array: the input is never changed.
  const order = ['biology', 'economics'];
  turnOrder(order, 'biology').push('x');
  assert.deepEqual(order, ['biology', 'economics']);
});
