# Successor handoff: Subject Mastery, 2026-12-16

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice IDs are permanent.
Remote agents (no Mac, no audio masters): start with docs/MUSE.md; cloud narration is in docs/CLOUD.md. Older handoffs are under `archive/`.

## State

| Part | State |
|---|---|
| Live site | batesai.org/subjectmastery: v0.12.0 (verified 2026-12-16: catalog shows 33 available; a Hadley recording serves audio/mpeg). v0.12.0 adds Public Health (60), Sociology (61), Law Basics (60), Geography (60), Linguistics (59), Accounting (60), Finance (60) and Business Management (61). v0.11.0 added Geology, Environmental Science, Medicine Basics and Nutrition; v0.10.0 added Art History, Rhetoric and Writing, and Artificial Intelligence; v0.9.0 added Logic and Political Science |
| Catalog | 33 available subjects, 2,047 pages; 11 planned (`content/catalog.json`) |
| Voices | Hadley on every page. Trevor and Harper on the original 1,032; Easton on 1,029; John on 756 |
| v0.13 candidates | Ancient Civilizations, Ethics, Literature, Music Theory, Latin: strong read redone in the cloud on 2026-12-18 and merged from branch `release/v0.13.0-cloud` (`docs/EXPERT_REVIEW.md`, 162 edits). The Mac's 2026-12-17 corrections and recordings were never committed and are superseded. Hadley narration is being redone in the cloud (docs/CLOUD.md); catalog statuses stay `planned` until the recordings are uploaded and the release is cut |
| Next six | Koine Greek, Biblical Hebrew, World Religions, Christian Apologetics, Engineering Basics, Electronics: all lessons written and strong-read (reviewer + independent verifier, see EXPERT_REVIEW 2026-12-18 to 2026-12-21) on branch `content/next-six-cloud`. Koine Greek has subject respellings for the voice (docs/VOICE.md). Narration with Hadley runs in the cloud workspace after the five v0.13.0 subjects; audio upload and the release wait on the workspace network allowing api.cloudflare.com (and cdn.playwright.dev for browser tests). Target release: v0.14.0 = 44 subjects |
| Still being written | Christian Apologetics, Engineering Basics, Electronics (planned) |
| Higher levels | Upper-division outlines exist for all 44 subjects; master's outlines are being written. Hidden (`status: planned`) |
| Writers | Stopped. The last run finished 2026-12-15 10:45 (563 written, 1,108 skipped, 0 failed). Nothing is running as of 2026-12-16 |

## Do next, in order

1. **Latin:** retry the failed page: `python3 -B pipeline/tts.py --voice hadley latin --retry-failed` (or `--only` with that lesson). Then check the audio gate passes for all 60 lessons.
2. **Koine Greek, Biblical Hebrew, World Religions:** after a strong-model full read is recorded in `docs/EXPERT_REVIEW.md`, narrate each with Hadley: `python3 -B pipeline/tts.py --voice hadley <subject>` (about 35 minutes each; one at a time).
3. **For each fully written planned subject** (one at a time):
   1. A strong model or a person reads every lesson and fixes it (`docs/EXPERT_REVIEW.md`; `expert_review.py` alone is not enough).
   2. Narrate with Hadley: `python3 -B pipeline/tts.py --voice hadley <subject>`.
   3. Set its catalog status to `available` and publish (below).
4. **Keep the writers going:** `python3 -B pipeline/write_lessons.py <planned ids> --subject-major --wait-hours 72`
   (env `SM_BUILD`, `SM_CONTENT_DIR=$SM_BUILD/work-content`). Resumable.
5. **Higher levels:** once entry level is complete, the writer moves on to upper-division, then master's.
6. **Voices for the new subjects** (Trevor, Harper) when the Mac is free; mind the audio ceiling in `docs/CONTENT_PATHWAYS.md`.
7. **Depth pass** on the first 16 subjects.

## Publish

1. `SM_WORK_CONTENT=$SM_BUILD/work-content python3 -B pipeline/sync_content.py push`, then `tools/verify.sh`. Only run `sync push` if `work-content` is newer than the repo: the repo already holds the v0.12.0 review edits.
2. `SM_AUDIO_ROOT=$SM_BUILD/audio-published SM_DIST_DIR=<folder on the masters' drive> python3 -B pipeline/build.py`
3. Compare `dist/data` with the live build: only the new subjects, `catalog.json` and `search.json` may differ.
4. Run the browser suites (`web/tests/`). Export `PLAYWRIGHT_BROWSERS_PATH=$SM_BUILD/pw-browsers`. Run `e2e_goal.py --dist <dist>` and `e2e_math_plan.py <dist> <shots>` on the real dist. `e2e_subject_order.py` needs a fresh fixture: `make_fixture.py <work>/fixture-order --voices` first (a stale fixture gave false failures on 2026-12-16).
5. `SM_BUILD=<folder on the same drive as the dist> tools/deploy_audio.sh <dist>`. The final HEAD check can fail on a single recording while the edge is still propagating; rerun the check before you investigate (on 2026-12-16 it passed 5,896/5,896 on the second check).
6. In the website repo: `scripts/stage_subjectmastery.sh <dist>`, open a PR, wait for the Cloudflare Pages check, merge, check the live site.
7. Tag a release.

## Hazards

- **Mac resources.** 8 GB of RAM, shared with other projects. One heavy job at a time; do not stop other projects' jobs.
- **Disk.** Keep at least 8 GB free on the internal disk. Swap alone grew to 6 GB during narration.
- **Sleep.** A closed lid on battery sleeps the Mac and pauses every job.
- **Browser suites under load.** With narration running (load average above 100) single steps time out. Rerun the failed suite or `e2e_goal.py --only <group>` when the load drops before suspecting the player. A single goal-suite check failed on 2026-12-16 (api group, Already Known button timeout) and passed on rerun (165/165).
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
| `$SM_ROOT/build/` | `work-content` (writing mirror), `audio-published`, `venvs/ptts`, `hf`, `pw-browsers`, `logs/` |
| Phonon voices | Pinned repo `hf://gradium/phonon-31m-en@92741c5b07d085ff840e26fea8ce43110b87852f` |

## Decisions that stand

- Planned subjects come before the depth pass (Daniel).
- Autoplay across listed subjects takes turns, one lesson per subject. Manual Next stays in the current subject.
- subjectmastery.com is taken. subjectmastery.org looked unregistered on 2026-12-14; buying it is Daniel's call.
