// Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
// help@batesai.org · https://batesai.org
//
// Autoplay settings, shown on the Study Plan tab (#/plan): the "Autoplay the next page"
// switch and the subject order for autoplay (js/subject-order.js, pref `subjectOrder`).
// Moved here from Account on 2026-12-10; the player reads the same preferences either way.

import { h, clear } from '../dom.js';
import { button, iconButton, toggle } from '../components.js';
import { toggleSubject, moveSubject } from '../subject-order.js';

export function renderAutoplaySettings(ctx) {
  const el = h('section', { class: 'card autoplay-settings', 'aria-labelledby': 'autoplay-h' });
  const toggleSlot = h('div', { class: 'autoplay-toggle' });
  const orderSlot = h('div', { class: 'autoplay-order' });
  el.append(h('h2', { id: 'autoplay-h' }, 'Autoplay'), toggleSlot, orderSlot);

  // null while the catalog loads; [{ id, title }] afterwards (available subjects only).
  let subjects = null;
  let pendingFocus = null; // data-focus value to put keyboard focus back on after a redraw

  function drawToggle() {
    clear(toggleSlot);
    toggleSlot.append(toggle('Autoplay the next page', ctx.prefs.get().autoplayNext, (v) => ctx.prefs.set({ autoplayNext: v }),
      { hint: 'When a page finishes, the next one starts on its own.' }));
  }

  function setOrder(next, focusKey) {
    pendingFocus = focusKey;
    ctx.prefs.set({ subjectOrder: next });
  }

  function drawOrder() {
    clear(orderSlot);
    const order = ctx.prefs.get().subjectOrder;
    const titleOf = new Map((subjects || []).map((s) => [s.id, s.title]));
    const body = [];
    if (subjects === null) {
      body.push(h('p', { class: 'muted', role: 'status' }, 'Loading subjects…'));
    } else if (!subjects.length) {
      body.push(h('p', { class: 'muted' }, 'No subjects are ready yet.'));
    } else {
      body.push(h('fieldset', { class: 'field' },
        h('legend', null, 'Subjects, taking turns'),
        h('div', { class: 'checks' }, subjects.map((s) => h('label', { class: 'check' },
          h('input', { type: 'checkbox', id: `order-on-${s.id}`, 'data-focus': `on:${s.id}`, checked: order.includes(s.id) ? true : null,
            onChange: () => setOrder(toggleSubject(ctx.prefs.get().subjectOrder, s.id), `on:${s.id}`) }),
          h('span', null, s.title))))));
      if (order.length) {
        body.push(h('ol', { class: 'plan-groups order-list', 'aria-label': 'Play order' }, order.map((id, i) => {
          const title = titleOf.get(id) || id;
          const up = iconButton('up', `Play ${title} earlier`, { 'data-focus': `up:${id}`, disabled: i === 0 ? true : null,
            onClick: () => setOrder(moveSubject(ctx.prefs.get().subjectOrder, id, -1), `up:${id}`) });
          const down = iconButton('down', `Play ${title} later`, { 'data-focus': `down:${id}`, disabled: i === order.length - 1 ? true : null,
            onClick: () => setOrder(moveSubject(ctx.prefs.get().subjectOrder, id, 1), `down:${id}`) });
          const remove = iconButton('minus', `Remove ${title} from the order`, { 'data-focus': `remove:${id}`,
            onClick: () => setOrder(toggleSubject(ctx.prefs.get().subjectOrder, id), null) });
          return h('li', { class: 'plan-group' },
            h('span', { class: 'order-num', 'aria-hidden': 'true' }, String(i + 1)),
            h('div', { class: 'group-text' }, h('p', { class: 'group-title' }, title)),
            h('div', { class: 'group-tools' }, up, down, remove));
        })));
      } else {
        body.push(h('p', { class: 'muted small' }, 'No subjects chosen. Pages play as they always have.'));
      }
      body.push(h('div', { class: 'row gap wrap-row' },
        button('Play in this order', { kind: 'primary', iconName: 'play', disabled: order.length ? null : true,
          onClick: () => ctx.playSubjectOrder() })));
    }
    orderSlot.append(
      h('h3', { id: 'order-h' }, 'Subject order for autoplay'),
      h('p', { class: 'muted' }, 'Choose the subjects and arrange them. When a lesson finishes, autoplay moves to the next listed subject, so each subject plays one lesson per turn, even if you started in a subject that is not listed. To stay in one subject, clear the list. Pages in these subjects autoplay even when Autoplay is off above. Each subject starts where you left off, and pages you have already completed or marked known are skipped.'),
      ...body);
    if (pendingFocus) {
      const key = pendingFocus;
      pendingFocus = null;
      // A moved subject whose arrow is now disabled (it reached the edge) keeps focus on the other arrow.
      const [dir, sid] = key.split(':');
      const other = dir === 'up' ? `down:${sid}` : dir === 'down' ? `up:${sid}` : null;
      for (const want of [key, other]) {
        const target = want && [...orderSlot.querySelectorAll('[data-focus]')].find((el) => el.dataset.focus === want);
        if (target && !target.disabled) { target.focus(); break; }
      }
    }
  }

  drawToggle();
  drawOrder();
  ctx.catalog().then((c) => {
    subjects = (c.subjects || []).filter((s) => s.status === 'available').map((s) => ({ id: s.id, title: s.title }));
    drawOrder();
  }).catch(() => { subjects = []; drawOrder(); });
  const unsub = [ctx.prefs.subscribe(() => { drawToggle(); drawOrder(); })];
  return { el, cleanup: () => unsub.forEach((u) => u()) };
}
