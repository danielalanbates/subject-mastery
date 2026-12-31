# Lesson-standard pass: progress and how to continue

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Every lesson is being rewritten to [`LESSON_STANDARD.md`](LESSON_STANDARD.md) (Daniel, 2026-12-24: "go through
every single lesson and bring them up to par with world class educational material"). The earlier text was
drafted by small free models and then corrected; this pass rewrites each page for teaching quality, not only
for errors. Lesson ids, titles and the outline do not change.

## Progress

<!-- progress:start -->
2703 of 5535 written lessons meet standard 1. Cells are lessons at the standard / lessons written.

| Subject | Entry level | Upper division | Master's | Recorded by Hadley from the new text |
|---|---:|---:|---:|---:|
| Economics | 61/61 | 0/30 | 0/30 | 0/61 |
| Biology | 61/61 | 0/30 | 0/30 | 0/61 |
| World History | 63/63 | 0/30 | 0/30 | 0/63 |
| Biblical Studies & Theology | 65/65 | 0/30 | 0/30 | 0/65 |
| Mathematics | 102/102 | 0/30 | 0/222 | 0/102 |
| Calculus | 59/59 | 0/30 | 0/30 | 0/59 |
| Statistics | 60/60 | 0/30 | 0/30 | 0/60 |
| Logic | 60/60 | 0/30 | 0/30 | 0/60 |
| Computer Science | 60/60 | 0/30 | 0/30 | 0/60 |
| Artificial Intelligence | 60/60 | 0/30 | 0/30 | 0/60 |
| Physics | 58/58 | 0/30 | 0/30 | 0/58 |
| Chemistry | 63/63 | 0/30 | 0/30 | 0/63 |
| Astronomy | 60/60 | 0/30 | 0/30 | 0/60 |
| Geology | 60/60 | 0/30 | 0/30 | 0/60 |
| Environmental Science | 60/60 | 0/30 | 0/30 | 0/60 |
| Anatomy & Physiology | 60/60 | 0/30 | 0/30 | 0/60 |
| Medicine Basics | 59/59 | 0/30 | 0/30 | 0/59 |
| Nutrition | 60/60 | 0/30 | 0/30 | 0/60 |
| Public Health | 60/60 | 0/30 | 0/30 | 0/60 |
| Psychology | 68/68 | 0/30 | 0/30 | 0/68 |
| Sociology | 61/61 | 0/30 | 0/30 | 0/61 |
| Political Science | 57/57 | 0/30 | 0/30 | 0/57 |
| Law Basics | 60/60 | 0/30 | 0/30 | 0/60 |
| Geography | 60/60 | 0/30 | 0/30 | 0/60 |
| Linguistics | 59/59 | 0/30 | 0/30 | 0/59 |
| Accounting | 60/60 | 0/30 | 0/30 | 0/60 |
| Finance | 60/60 | 0/30 | 0/30 | 0/60 |
| Business Management | 61/61 | 0/30 | 0/30 | 0/61 |
| US History | 66/66 | 0/30 | 0/30 | 0/66 |
| Ancient Civilizations | 60/60 | 0/30 | 0/30 | 0/60 |
| Philosophy | 60/60 | 0/30 | 0/30 | 0/60 |
| Ethics | 60/60 | 0/30 | 0/30 | 0/60 |
| Literature | 60/60 | 0/30 | 0/30 | 0/60 |
| Art History | 59/59 | 0/30 | 0/30 | 0/59 |
| Music Theory | 59/59 | 0/30 | 0/30 | 0/59 |
| Rhetoric & Writing | 59/59 | 0/30 | 0/30 | 0/59 |
| Latin | 60/60 | 0/30 | 0/30 | 0/60 |
| Koine Greek | 60/60 | 0/30 | 0/30 | 0/60 |
| Biblical Hebrew | 62/62 | 0/30 | 0/30 | 0/62 |
| Church History | 66/66 | 0/30 | 0/30 | 0/66 |
| Christian Apologetics | 60/60 | 0/30 | 0/30 | 0/60 |
| World Religions | 55/55 | 0/30 | 0/30 | 0/55 |
| Engineering Basics | 60/60 | 0/30 | 0/30 | 0/60 |
| Electronics | 60/60 | 0/30 | 0/30 | 0/60 |
| **All** | **2703/2703** | **0/1320** | **0/1512** | **0/2703** |
<!-- progress:end -->

Refresh the table with `python3 -B tools/rewrite.py status --doc`. The record of truth is the `rewrite` entry
of each lesson in `content/<subject>/provenance.json`.

## Order of work

1. Entry level, all 44 subjects, in catalog order.
2. The 12 published upper-division paths.
3. The upper-division paths that are written but not yet published.

A subject goes live again only when all of a level is rewritten, verified and recorded by Hadley from the new
text. Until then the live site keeps the earlier text with its recordings, so nothing published is ever
without audio.

## One batch, start to finish

A batch is one or two modules of one subject (five to twelve lessons).

```sh
python3 -B tools/rewrite.py list <subject>             # group numbers and what is left
python3 -B tools/rewrite.py packet <subject> 3,4       # the writer reads this and LESSON_STANDARD.md
# the writer replaces each lesson file in the packet
python3 -B tools/rewrite.py lint <subject> 3,4         # no errors; weigh every warning
# a second reader reads every lesson in full, checks facts, reworks numbers, corrects the text
python3 -B tools/rewrite.py accept <subject> 3,4 --writer "<model>" --verifier "<model, how>"
python3 -B pipeline/build.py --check                   # the content contract still holds
git commit                                             # one commit per batch or per subject
```

Then narrate the subject (docs/VOICE.md "How to render"; `pipeline/tts.py --voice hadley <subject>` renders
only pages whose text changed) and publish as in docs/HANDOFF.md.

## What a rewrite costs

- **Recordings.** A recording is tied to the exact text, so every rewritten page loses all of its recordings.
  Hadley records the new text first. Trevor, Harper and Easton can follow per subject (about 55 seconds a page
  each). John is a legacy voice and is not recorded again.
- **Masters.** New masters are written under the audio root (docs/LOCAL_PATHS.md on the Mac). The recordings
  made before this pass belong to the earlier text.

## How it has been run

- **Branch.** The pass began on `content/world-class-rewrite` (the standard, the tools and Economics modules
  1 to 4, 2026-12-24). Electronics entry level was done alongside it on `content/rewrite-electronics` (PR 29).
  From 2026-12-25 one session carries the whole pass on `content/lesson-standard`, which contains both and
  targets `main`. Daniel merges; nothing is released from this branch.
- **Writer and verifier are different readers.** Each batch has one writer agent working from
  `tools/rewrite_brief.md`, and after it one separate verifier that reads every lesson in full, checks facts,
  reworks every figure in Python, corrects the text and runs `accept`. The writer and verifier strings in
  `provenance.json` describe the role and method, not a model name.
- **One batch at a time, in catalog order.** A batch is two modules of one subject. Each writer appends its
  openings, worked cases and analogies to `cases-<subject>.md` in the shared build folder
  (`/mnt/project-files/subject-mastery-build/` in the cloud workspace) so the next writer does not reuse them.
  The writer prompt used for every batch is `writer_prompt.md` in the same folder.
- **Verifier checklist.** The six checks in `LESSON_STANDARD.md` "How a lesson is accepted", in this order:
  facts, numbers, reasoning, scope and level, the standard, the ear; then Bible quotations with
  `pipeline/check_quotes.py` for the subjects that quote.
- **After each batch:** `lint`, `accept`, `pipeline/build.py --check`, `status --doc` to refresh the table
  above, one commit, push.
- **Free-tier models are not used for this pass.** They wrote the text this pass replaces.
- Outline gaps found on the way (a topic no lesson teaches, a lesson in the wrong order) are listed below
  rather than fixed, because published lesson ids are permanent and new lessons need narration.

## Outline gaps noticed

- Electronics: m01 l05 mentions resistance before m02 defines it.
- Electronics: the current-law and single-loop lessons in m03 overlap ground m02 already covers.
- Master's lessons are outlined in every subject but not yet written, so they are outside this pass until drafted.
