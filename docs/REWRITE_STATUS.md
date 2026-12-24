# Lesson-standard pass: progress and how to continue

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Every lesson is being rewritten to [`LESSON_STANDARD.md`](LESSON_STANDARD.md) (Daniel, 2026-12-24: "go through
every single lesson and bring them up to par with world class educational material"). The earlier text was
drafted by small free models and then corrected; this pass rewrites each page for teaching quality, not only
for errors. Lesson ids, titles and the outline do not change.

## Progress

<!-- progress:start -->
20 of 3558 written lessons meet standard 1. Cells are lessons at the standard / lessons written.

| Subject | Entry level | Upper division | Master's | Recorded by Hadley from the new text |
|---|---:|---:|---:|---:|
| Economics | 20/61 | 0/30 | - | 0/20 |
| Biology | 0/61 | 0/30 | - | 0/0 |
| World History | 0/63 | 0/30 | - | 0/0 |
| Biblical Studies & Theology | 0/65 | 0/30 | - | 0/0 |
| Mathematics | 0/102 | 0/30 | - | 0/0 |
| Calculus | 0/59 | 0/30 | - | 0/0 |
| Statistics | 0/60 | 0/30 | - | 0/0 |
| Logic | 0/60 | 0/30 | - | 0/0 |
| Computer Science | 0/60 | 0/30 | - | 0/0 |
| Artificial Intelligence | 0/60 | 0/30 | - | 0/0 |
| Physics | 0/58 | 0/30 | - | 0/0 |
| Chemistry | 0/63 | 0/30 | - | 0/0 |
| Astronomy | 0/60 | 0/30 | - | 0/0 |
| Geology | 0/60 | 0/30 | - | 0/0 |
| Environmental Science | 0/60 | 0/30 | - | 0/0 |
| Anatomy & Physiology | 0/60 | 0/30 | - | 0/0 |
| Medicine Basics | 0/59 | 0/30 | - | 0/0 |
| Nutrition | 0/60 | 0/30 | - | 0/0 |
| Public Health | 0/60 | 0/30 | - | 0/0 |
| Psychology | 0/68 | 0/30 | - | 0/0 |
| Sociology | 0/61 | 0/30 | - | 0/0 |
| Political Science | 0/57 | 0/30 | - | 0/0 |
| Law Basics | 0/60 | 0/30 | - | 0/0 |
| Geography | 0/60 | 0/30 | - | 0/0 |
| Linguistics | 0/59 | 0/30 | - | 0/0 |
| Accounting | 0/60 | 0/15 | - | 0/0 |
| Finance | 0/60 | - | - | 0/0 |
| Business Management | 0/61 | - | - | 0/0 |
| US History | 0/66 | 0/30 | - | 0/0 |
| Ancient Civilizations | 0/60 | - | - | 0/0 |
| Philosophy | 0/60 | 0/30 | - | 0/0 |
| Ethics | 0/60 | - | - | 0/0 |
| Literature | 0/60 | - | - | 0/0 |
| Art History | 0/59 | - | - | 0/0 |
| Music Theory | 0/59 | - | - | 0/0 |
| Rhetoric & Writing | 0/59 | - | - | 0/0 |
| Latin | 0/60 | - | - | 0/0 |
| Koine Greek | 0/60 | - | - | 0/0 |
| Biblical Hebrew | 0/62 | - | - | 0/0 |
| Church History | 0/66 | 0/30 | - | 0/0 |
| Christian Apologetics | 0/60 | - | - | 0/0 |
| World Religions | 0/55 | - | - | 0/0 |
| Engineering Basics | 0/60 | - | - | 0/0 |
| Electronics | 0/60 | - | - | 0/0 |
| **All** | **20/2703** | **0/855** | **-** | **0/20** |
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

- **Writer and verifier are different readers.** Each batch has one writer and, after it, one independent
  verifier that reads every lesson in full, checks facts (looking up what it cannot confirm), reworks the
  numbers, corrects the text and runs `accept`. Both have been Claude Fable 5.2 so far. The first 20 Economics
  lessons were verified by the orchestrating session instead of a verifier agent.
- **In parallel by subject, in order within a subject.** Several subjects are written at once. The batches of
  one subject run one after another, so a later module can rely on an earlier one, and each writer appends its
  openings and worked cases to a per-subject cases file in the build workspace so that the next writer does
  not reuse them. Verifiers of one subject also run one at a time, because `accept` rewrites that subject's
  `provenance.json`.
- **Prompts.** The writer's brief is `tools/rewrite_brief.md` (with the notes by subject at its end); the
  verifier's is `tools/verify_brief.md`.
- **Narration follows module by module.** `python3 -B tools/rewrite.py ready <subject> entry` prints the
  modules that wholly meet the standard; those are recorded with
  `python3 -B pipeline/tts.py --voice hadley --modules <numbers> <subject>`, one render at a time.
- **Records.** Each verifier appends what it found, lesson by lesson, to `verify-<subject>.jsonl` in the build
  logs. `python3 -B tools/rewrite.py paths` lists exactly the files that are safe to commit while other
  batches are still being written.
- **Free-tier models are not used for this pass.** They wrote the text this pass replaces.
- Outline gaps found on the way (a topic no lesson teaches, a lesson in the wrong order) are listed below
  rather than fixed, because published lesson ids are permanent and new lessons need narration.

## Outline gaps noticed

None recorded yet.
