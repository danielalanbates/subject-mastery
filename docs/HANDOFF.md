# Successor handoff: Subject Mastery, 2026-12-21

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice IDs are permanent.
Remote agents (no Mac, no audio masters): start with docs/MUSE.md; cloud narration is in docs/CLOUD.md. Older handoffs are under `archive/`.

## State

| Part | State |
|---|---|
| Live site | `batesai.org/subjectmastery`: v0.14.0 — **all 44/44 entry-level subjects available** (2,703 lessons, 250.0 recorded hours). Adds Ancient Civilizations (60), Ethics (60), Literature (60), Music Theory (59), Latin (60), Koine Greek (60), Biblical Hebrew (62), World Religions (55), Christian Apologetics (60), Engineering Basics (60), and Electronics (60), plus a player voice-swap stuck-muted race fix and dual-origin Cloudflare audio fallback (`subjectmastery-audio` + `subjectmastery-audio-2`). |
| Catalog | 44 available entry-level subjects, 0 planned (`content/catalog.json`). All 44 upper-division (`m81-upper-division`) and master's-level (`m91-masters-level`) nodes remain `planned` until each subject's level is written, verified, and narrated. |
| Voices | Hadley on all 2,703 pages. Trevor and Harper on the original 1,032; Easton on 1,029; John on 756. New Hadley recordings (656 MP3s for v0.14.0) live on `subjectmastery-audio-2.pages.dev` and are served seamlessly through `batesai.org/subjectmastery/audio/...` via `functions/subjectmastery/audio/[[path]].js`. |
| Higher levels | Active on branch `content/higher-levels` (worktree on external drive). Upper-division lessons are drafted, independently expert-reviewed + skeptically verified, and applied via `tools/apply_review.py` (`docs/EXPERT_REVIEW.md`). Target release `v0.15.0` publishes the first verified, Hadley-narrated upper-division flagship wave. |
| Build & tooling | `pipeline/build.py --live-data <website/public/subjectmastery/data>` preserves existing published multi-voice metadata without needing all legacy voice masters unpacked on local disk. `pipeline/tts.py` honors `SM_MIN_FREE_GB` (default 9 GB). `tools/deploy_audio.sh` honors `SM_AUDIO_PROJECT` and `SM_AUDIO_ORIGINS`. |

## Do next, in order

1. **Upper-Division wave (`v0.15.0`+):**
   1. Rebase `content/higher-levels` onto `main` (`v0.14.0`).
   2. Narrate each independently verified upper-division subject with Hadley (`--modules 13`, or `--modules 19` for `mathematics`).
   3. Flip ONLY verified and narrated `m81-upper-division` nodes to `available`, build with `--live-data`, upload to `subjectmastery-audio-2`, test Cloudflare preview, deploy via `danielalanbates/website` PR, and tag `v0.15.0`.
2. **Continue Upper-Division & Master's drafting + independent verification:**
   - Keep free-tier `pipeline/write_lessons.py --subject-major` drafting remaining upper-division and master's lessons.
   - Verify each completed subject with a primary read + independent skeptical verifier + `tools/apply_review.py`, recording every pass in `docs/EXPERT_REVIEW.md`.
3. **Additional voices** (Trevor, Harper) for newer subjects when the Mac is free, staying within Cloudflare Pages asset/size ceilings (`docs/CONTENT_PATHWAYS.md`).
4. **Depth pass** on the first 16 entry-level subjects and eventual human listening review.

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
