// Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
// help@batesai.org · https://batesai.org
//
// Topic group (#/t/<category-slug>): every subject in one catalog category,
// rendered with the existing subject cards, plus the category's planned
// subjects as coming soon. The group is found from the catalog at runtime, so
// a category that no longer exists (or never did) is a 404.

import { h, clear, formatMinutes, plural, redrawKeepingFocus } from '../dom.js';
import { icon } from '../icons.js';
import { breadcrumbs, errorState, progressBar, exactPct, monogram } from '../components.js';
import { href } from '../router.js';
import { getAllSubjects } from '../data.js';
import { groupByCategory, topicKnowledge } from '../tree.js';
import { subjectCard } from './catalog.js';
import { renderNotFound } from './notfound.js';

export async function renderTopicGroup(ctx, route) {
  let catalog;
  try {
    catalog = await ctx.catalog();
  } catch {
    const el = h('div', { class: 'wrap' }, errorState('The subject list could not be loaded. Check your connection and try again.', {
      onRetry: () => ctx.navigate('#/'),
      backHref: null,
    }));
    return { el, title: 'Subjects' };
  }

  // First group with this slug wins when two categories slug the same way.
  const group = groupByCategory(catalog.subjects).find((g) => g.slug === route.slug);
  if (!group) return renderNotFound(ctx, route);

  const available = group.subjects.filter((s) => s.status === 'available');
  const planned = group.subjects.filter((s) => s.status !== 'available');
  const indexes = new Map();
  const first = available[0] || group.subjects[0];
  const color = first && first.color;
  const pages = available.reduce((n, s) => n + (Number(s.lessonCount) || 0), 0);
  const minutes = available.reduce((n, s) => n + (Number(s.minutes) || 0), 0);

  const body = h('div', { class: 'topic-group-body' });
  const el = h('div', { class: 'wrap topic-group', style: color ? { '--subject': color } : null }, body);

  function draw() {
    redrawKeepingFocus(body, () => {
      clear(body);
      const progress = ctx.store.all();
      const groupIndexes = available.map((s) => indexes.get(s.id)).filter(Boolean);
      const complete = groupIndexes.length === available.length;
      const k = complete && available.length ? topicKnowledge(groupIndexes, progress) : null;
      const stats = [];
      stats.push(h('span', null, icon('book'), plural(available.length, 'subject ready')));
      if (pages) stats.push(h('span', null, icon('list'), plural(pages, 'page')));
      if (minutes) stats.push(h('span', null, icon('clock'), formatMinutes(minutes)));
      if (planned.length) stats.push(h('span', null, icon('sparkle'), `${plural(planned.length, 'more subject')} coming soon`));

      body.append(
        h('div', { class: 'topic-crumbs' }, breadcrumbs([{ label: 'Subjects', href: href.catalog() }, { label: group.category }])),
        h('section', { class: 'topic-hero' },
          h('div', { class: 'topic-hero-text' },
            h('p', { class: 'eyebrow' }, 'Topic'),
            h('h1', null, group.category),
            h('p', { class: 'topic-stats' }, stats)),
          h('aside', { class: 'progress-panel card', 'aria-label': `${group.category} progress` },
            h('div', { class: 'panel-top' },
              monogram(group.category, color || '#0f766e', 44),
              h('div', null,
                h('p', { class: 'panel-pct' }, k ? `${k.pct}%` : '–'),
                h('p', { class: 'muted small' }, `${group.category} knowledge${k ? ` · ${k.done} of ${k.total} pages` : ''}`))),
            progressBar(k ? k.pct : 0, { label: `${group.category} knowledge`, color: color || undefined, exact: exactPct(k) }))),
        h('section', { class: 'section', 'aria-labelledby': 'subjects-h' },
          h('div', { class: 'section-head' },
            h('h2', { id: 'subjects-h' }, 'Subjects in this topic'),
            h('p', { class: 'muted' }, 'Pick one to begin at its first page, or carry on where you stopped.')),
          available.length
            ? h('div', { class: 'subject-grid' }, available.map((s) => subjectCard(ctx, s, indexes.get(s.id), progress)))
            : h('p', { class: 'state' }, 'The first subjects in this topic are being recorded. Check back soon.')),
        planned.length ? h('section', { class: 'section soon', 'aria-labelledby': 'soon-h' },
          h('div', { class: 'section-head' },
            h('h2', { id: 'soon-h' }, `Coming soon in ${group.category}`),
            h('p', { class: 'muted' }, `${plural(planned.length, 'more subject')} planned in this topic.`)),
          h('ul', { class: 'chips' }, planned.slice().sort((a, b) => a.title.localeCompare(b.title)).map((s) =>
            h('li', { class: 'chip', title: s.tagline || null }, s.title)))) : null);
    });
  }
  draw();

  getAllSubjects(catalog).then((list) => {
    for (const idx of list) indexes.set(idx.id, idx);
    draw();
  });

  const unsub = ctx.store.subscribe(draw);
  return { el, title: group.category, cleanup: unsub };
}
