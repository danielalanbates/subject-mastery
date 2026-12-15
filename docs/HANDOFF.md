# Successor handoff: Subject Mastery, 2026-12-14

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice IDs are permanent.
Remote agents (no Mac, no audio masters): start with docs/MUSE.md. Older handoffs are under `archive/`.

## State

| Part | State |
|---|---|
| Live site | batesai.org/subjectmastery: v0.11.0 adds Geology (60), Environmental Science (60), Medicine Basics (59) and Nutrition (60); v0.10.0 added Art History, Rhetoric and Writing, and Artificial Intelligence; v0.9.0 added Logic and Political Science |
| Catalog | 25 available subjects, 1,566 pages; 19 planned (`content/catalog.json`) |
| Voices | Hadley on every page. Trevor and Harper on the original 1,032; Easton on 1,029; John on 756 |
| Reviewed, narration queued | Public Health, Sociology, Law Basics, Geography, Linguistics, Accounting, Finance (strong-model read applied; Hadley queue, about 33 minutes per subject). Business Management is in review; ten more are fully or mostly written |
| Higher levels | Upper-division outlines exist for all 44 subjects; master's outlines are being written. Hidden (`status: planned`) |
| Writers | Running on the Mac: `write_lessons.py --subject-major` over the planned subjects, and the level outliner |

## Do next, in order

1. **For each fully written planned subject** (one at a time):
   1. A strong model or a person reads every lesson and fixes it (`docs/EXPERT_REVIEW.md`; `expert_review.py` alone is not enough).
   2. Narrate with Hadley: `python3 -B pipeline/tts.py --voice hadley <subject>`.
   3. Set its catalog status to `available` and publish (below).
2. **Keep the writers going:** `python3 -B pipeline/write_lessons.py <planned ids> --subject-major --wait-hours 72`
   (env `SM_BUILD`, `SM_CONTENT_DIR=$SM_BUILD/work-content`). Resumable.
3. **Higher levels:** once entry level is complete, the writer moves on to upper-division, then master's.
4. **Voices for the new subjects** (Trevor, Harper) when the Mac is free; mind the audio ceiling in `docs/CONTENT_PATHWAYS.md`.
5. **Depth pass** on the first 16 subjects.

## Publish

1. `SM_WORK_CONTENT=$SM_BUILD/work-content python3 -B pipeline/sync_content.py push`, then `tools/verify.sh`.
2. `SM_AUDIO_ROOT=$SM_BUILD/audio-published SM_DIST_DIR=<folder on the masters' drive> python3 -B pipeline/build.py`
3. Compare `dist/data` with the live build: only the new subjects, `catalog.json` and `search.json` may differ.
4. Run the browser suites (`web/tests/`; fixtures from `make_fixture.py`, `e2e_goal.py` and `e2e_math_plan.py` on the real dist).
5. `tools/deploy_audio.sh <dist>` with `SM_BUILD` set to a folder **on the same drive as the dist**, so the staging copy
   is a clone and does not fill the internal disk.
6. In the website repo: `scripts/stage_subjectmastery.sh <dist>`, open a PR, merge, check the live site.
7. Tag a release.

## Hazards

- **Mac resources.** 8 GB of RAM, shared with other projects. One heavy job at a time; do not stop other projects' jobs.
- **Disk.** Keep at least 8 GB free on the internal disk. Swap alone grew to 6 GB during narration.
- **Sleep.** A closed lid on battery sleeps the Mac and pauses every job.
- **Browser suites under load.** With narration running (load average above 100) single steps time out. Rerun the failed suite or `e2e_goal.py --only <group>` when the load drops before suspecting the player.
- **Listener models.** With `HF_HUB_OFFLINE=1`, both `base.en` and `small.en` must already be cached.
- **Lone letters** ("all S are P") fail the speech check. Write them out in words.
- **Audio root for builds:** `build/audio-published`, links to published voices only.
- **Google Drive stalls reads.** Work in the local mirror, not in Drive.

## Workspace

`$SM_ROOT` is the local SubjectMastery workspace folder; its exact path is in docs/LOCAL_PATHS.md (gitignored).

| Path | Notes |
|---|---|
| `$SM_ROOT/repo`, `$SM_ROOT/website` | Git clones |
| `$SM_ROOT/audio/<voice>/` | Masters (links to the external drive; plug it in before rendering or building) |
| `$SM_ROOT/build/` | `work-content` (writing mirror), `audio-published`, `venvs/ptts`, `hf`, `logs/` |
| Phonon voices | Pinned repo `hf://gradium/phonon-31m-en@92741c5b07d085ff840e26fea8ce43110b87852f` |

## Decisions that stand

- Planned subjects come before the depth pass (Daniel).
- Autoplay across listed subjects takes turns, one lesson per subject. Manual Next stays in the current subject.
- subjectmastery.com is taken. subjectmastery.org looked unregistered on 2026-12-14; buying it is Daniel's call.
