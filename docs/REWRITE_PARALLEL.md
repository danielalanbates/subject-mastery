# Lesson-standard pass: work done on a parallel branch

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

The main pass (docs/REWRITE_STATUS.md) works through the entry level in catalog order, starting with
Economics. To finish sooner without two writers touching the same files, a second session takes whole subjects
from the far end of the catalog, on its own branch, with the same standard, tools and records.

## Subjects taken

| Subject | Level | Groups | Branch | State |
|---|---|---|---|---|
| Electronics | Entry level | 1-12 (all 60 lessons) | `content/rewrite-electronics` | in progress |

Writers on the main pass: skip these subjects. `python3 -B tools/rewrite.py list electronics` shows which
groups are already at the standard once this branch is merged.

## How it is run

- Same steps as docs/REWRITE_STATUS.md "One batch, start to finish": `packet`, write, `lint`, a second reader
  checks every lesson in full (facts, numbers reworked in Python, reasoning, scope, the standard, the ear),
  then `accept`, `pipeline/build.py --check`, one commit per batch of two modules.
- The record of truth is the `rewrite` entry of each lesson in `content/electronics/provenance.json`, exactly
  as on the main pass. This file only says who is doing which subject.
- This branch does not edit docs/REWRITE_STATUS.md, so the two branches do not conflict. After merging, refresh
  that table with `python3 -B tools/rewrite.py status --doc`.
- Openings and worked cases used so far are listed below, so a later writer of this subject does not reuse them.

## Recordings

Every rewritten page has lost its recordings. Hadley records the new text first
(`pipeline/tts.py --voice hadley electronics` renders only pages whose text changed). Electronics stays on its
earlier text and recordings on the live site until all 60 entry lessons are rewritten and recorded.

## Batches

| Groups | Modules | Lessons | Commit |
|---|---|---|---|
| 1-2 | Charge, current and voltage; resistance and Ohm's law | 10 | Rewrite Electronics modules 1 and 2 |
| 3-4 | Kirchhoff's laws; capacitors and inductors | 10 | Rewrite Electronics modules 3 and 4 |
| 5-6 | Alternating current; semiconductor diodes | 10 | Rewrite Electronics modules 5 and 6 |
| 7-8 | Transistors; operational amplifiers | 10 | Rewrite Electronics modules 7 and 8 |
| 9-10 | Digital logic; sensors and signal processing | 10 | Rewrite Electronics modules 9 and 10 |
