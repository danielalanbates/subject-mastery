# Successor handoff: Subject Mastery, 2026-12-27

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice IDs are permanent.
Remote agents (no Mac, no audio masters): start with docs/MUSE.md; cloud narration is in docs/CLOUD.md. Older handoffs are under `archive/`.

## State

| Part | State |
|---|---|
| Live site | `batesai.org/subjectmastery`: v0.16.0 — **all 44/44 entry-level subjects + 21 Upper-Division subjects available** (`3,333` lessons, `312.8` recorded hours). Wave 2 (2026-12-27) added 270 independently verified, Hadley-narrated Upper-Division lessons across Logic, US History, Anatomy & Physiology, Political Science, Law Basics, Geology, Environmental Science, Philosophy, and Medicine Basics, while preserving all multi-voice entry-level narrations via per-level `minSubjectCoverage` gating in `pipeline/build.py`. |
| Catalog | 44 available subjects (21 with live `m81-upper-division` paths, 23 remaining `m81-upper-division` nodes + all `m91-masters-level` nodes `planned`). All 5,343 written lessons (2,703 entry + 1,320 upper-division + 1,320 master's) are drafted and independently verified; the remaining work is narration and publishing. |
| Voices | Hadley on all 3,333 published pages. Trevor and Harper on the original 1,032 entry-level pages; Easton on 1,029; John on 756. The post-v0.12.0 Hadley MP3s (656 entry-level + 630 upper-division pages) live on `subjectmastery-audio-2` (1,328-file snapshot deployed 2026-12-27: the prior 1,016, the 270 Wave-2 files, and 42 Accounting entry files mirrored from the first audio project) and are served through `batesai.org/subjectmastery/audio/...`. Deploy check verified 7,182/7,182 recordings across both audio origins. |
| Higher levels queued | The remaining 23 Upper-Division subjects (690 lessons) and all 44 master's levels (1,320 lessons) are drafted and independently verified (`docs/EXPERT_REVIEW.md`) and wait only for Hadley narration (`--modules 13`, then `--modules 14`) and publishing. Wave 2's 9 subjects shipped in v0.16.0 (2026-12-27). |
| Build & tooling | `pipeline/build.py --live-data <website/public/subjectmastery/data>` enforces `minSubjectCoverage` per course level so adding Hadley-only upper-division paths preserves entry-level Trevor/Harper/Easton/John narrations. `pipeline/tts.py` honors `SM_MIN_FREE_GB`. `tools/deploy_audio.sh` honors `SM_AUDIO_PROJECT` and `SM_AUDIO_ORIGINS`. |

## Do next, in order

1. **Upper-Division Wave 3 (next release):**
   1. Narrate the remaining 23 verified Upper-Division subjects with Hadley (`--modules 13`), in catalog order: `biblical-studies`, `nutrition`, `public-health`, `sociology`, `geography`, `linguistics`, `accounting`, `finance`, `business-management`, `ancient-civilizations`, `ethics`, `literature`, `art-history`, `music-theory`, `rhetoric-and-writing`, `latin`, `koine-greek`, `biblical-hebrew`, `church-history`, `christian-apologetics`, `world-religions`, `engineering-basics`, `electronics` (690 lessons). One subject ≈ 25 minutes of rendering at ~40 s/lesson; the run is resumable (sidecars make re-runs skip finished pages). A page that fails the audio check gets a `.failed.json`; retry with `--retry-failed --only <key>` (fresh seeds usually pass).
   2. Flip each subject's `m81-upper-division` node to `available` only when all 30 of its recordings pass, build with `--live-data`, reassemble the full `subjectmastery-audio-2` snapshot (prior snapshot files + new renders — a Pages deploy replaces the whole snapshot), deploy audio, test the Cloudflare preview, deploy via `danielalanbates/website` PR, and tag the release.
2. **Master's levels:** after upper division, narrate all 44 `m91-masters-level` paths with Hadley (`--modules 14`, 1,320 lessons) and publish the same way, subject by subject or in waves. Drafting and independent verification for every master's subject are complete (PRs #115–#161); do not re-verify unless narration or QA exposes a text problem.
3. **Additional voices** (Trevor, Harper) for newer subjects and upper-division paths when the Mac is free, staying within Cloudflare Pages asset/size ceilings (`docs/CONTENT_PATHWAYS.md`).
4. **Depth pass** on the first 16 entry-level subjects and human listening review.

## Publish

1. `SM_WORK_CONTENT=$SM_BUILD/work-content python3 -B pipeline/sync_content.py push`, then `tools/verify.sh`. Only run `sync push` if `work-content` is newer than the repo: the repo already holds the v0.12.0 review edits.
2. `SM_AUDIO_ROOT=$SM_BUILD/audio-published SM_DIST_DIR=<folder on the masters' drive> python3 -B pipeline/build.py`
3. Compare `dist/data` with the live build: only the new subjects, `catalog.json` and `search.json` may differ. (2026-12-27 Wave 2: exactly the 9 subject files + catalog + search changed, plus 270 new lesson files.)

While the masters drive is down (post-2026-12-25), local `SM_AUDIO_ROOT` holds only newly rendered voices; everything already published is preserved by `--live-data` and stays on its Cloudflare origin. Before deploying the `subjectmastery-audio-2` snapshot, reassemble its full file set locally: the build copies fresh local recordings into `dist/audio`, and the previously deployed Hadley files must be merged in from the live origin (`https://subjectmastery-audio-2.pages.dev/<path>`, curl HEAD/GET — python-urllib gets 403) or they will be deleted by the snapshot deploy. The same applies to browser QA: `e2e_goal.py` against a partial local dist 404s on recordings that live only on the origins (the wide-viewport checks walk every subject's pages). Serve a QA clone of the dist through a Range-capable static server (the suite accepts `--base-url`) with the exercised recordings fetched from the origins; a short silent MP3 may stand in for metadata-only preloads, but every page the playback checks actually play (autoplay, rise, plan, subject order) must be the real recording. Masters for the destroyed drive are preserved as tars in Google Drive `_data/audio-masters/` (restore: `narration-build/restore-masters.sh`).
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
