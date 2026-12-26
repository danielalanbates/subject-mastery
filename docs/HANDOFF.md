# Successor handoff: Subject Mastery, 2026-12-24

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice IDs are permanent.
Remote agents (no Mac, no audio masters): start with docs/MUSE.md; cloud narration is in docs/CLOUD.md. Older handoffs are under `archive/`.

## State

| Part | State |
|---|---|
| Live site | `batesai.org/subjectmastery`: v0.15.0 — **all 44/44 entry-level subjects + 12 Upper-Division flagship subjects available** (`3,063` lessons, `286.1` recorded hours). Adds 360 independently verified, Hadley-narrated Upper-Division lessons across Economics, Biology, World History, Mathematics, Calculus, Statistics, Computer Science, Artificial Intelligence, Physics, Chemistry, Astronomy, and Psychology, while preserving all multi-voice entry-level narrations via per-level `minSubjectCoverage` gating in `pipeline/build.py`. |
| Catalog | 44 available subjects (12 with live `m81-upper-division` paths, 32 remaining `m81-upper-division` nodes + all `m91-masters-level` nodes `planned`). |
| Voices | Hadley on all 3,063 published pages. Trevor and Harper on the original 1,032 entry-level pages; Easton on 1,029; John on 756. All 1,016 post-v0.12.0 Hadley MP3s (656 entry-level + 360 upper-division) live on `subjectmastery-audio-2.pages.dev` and are served through `batesai.org/subjectmastery/audio/...`. |
| Higher levels queued for `v0.16.0`+ | **9 additional Upper-Division subjects (`270` lessons) are already independently verified and committed on `main` (`docs/EXPERT_REVIEW.md`)** and ready for Hadley narration (`--modules 13`): `logic`, `us-history`, `anatomy-and-physiology`, `political-science`, `law-basics`, `geology`, `environmental-science`, `philosophy`, and `medicine-basics`. **1 more (`nutrition`) has its primary review journal written** (`review-nutrition-ud.jsonl`, 58 edits) awaiting independent verification; **7 more are 30/30 drafted** (`biblical-studies`, `church-history`, `geography`, `linguistics`, `public-health`, `sociology`, plus `accounting` now 30/30 drafted and self-reviewed 2026-12-25 (muse:muse-ember-1.1; independent skeptical verification still required before narration)). |
| Build & tooling | `pipeline/build.py --live-data <website/public/subjectmastery/data>` enforces `minSubjectCoverage` per course level so adding Hadley-only upper-division paths preserves entry-level Trevor/Harper/Easton/John narrations. `pipeline/tts.py` honors `SM_MIN_FREE_GB`. `tools/deploy_audio.sh` honors `SM_AUDIO_PROJECT` and `SM_AUDIO_ORIGINS`. |

## In progress: the lesson-standard pass (started 2026-12-24)

Daniel asked for every lesson to be brought up to world-class teaching quality. Each page is being rewritten
to [`LESSON_STANDARD.md`](LESSON_STANDARD.md), read in full by a second reader, and recorded again by Hadley.
Method, order, commands and the live progress table are in [`REWRITE_STATUS.md`](REWRITE_STATUS.md); the
branch is `content/lesson-standard` (it contains `content/world-class-rewrite` and targets `main`). Until it finishes, this pass comes before everything under "Do next":
narrating or publishing text that is about to be rewritten wastes the recording.

| What changes while the pass runs | Detail |
|---|---|
| Recordings | A rewritten page keeps only recordings made from its new text. Hadley is recorded first; Trevor, Harper and Easton can follow per subject; John is not recorded again. |
| Audio hosting | New recordings go to a third Pages project, `subjectmastery-audio-3`, which the website's audio function asks first (website branch `subjectmastery/audio-current-origin`). The earlier recordings stay at the same paths on the two older projects. Bump `AUDIO_EPOCH` in that function whenever recordings are replaced at existing paths. |
| Masters | `$SM_AUDIO_ROOT/hadley/` holds only recordings of the new text. The masters of the earlier text are the 2026-12-17 archives in Drive. |
| The Mac writer's mirror | `$SM_BUILD/work-content` is older than the repo. Do not `sync push` from it. |

## Do next, in order

0. **Continue the lesson-standard pass** (`python3 -B tools/rewrite.py status`), then publish each finished level.
1. **Upper-Division Wave 2 (`v0.16.0`)** (rewrite these to the standard first):
   1. Narrate the 9 already-verified Upper-Division subjects (`logic`, `us-history`, `anatomy-and-physiology`, `political-science`, `law-basics`, `geology`, `environmental-science`, `philosophy`, `medicine-basics` — 270 lessons, ~3 hours) with Hadley (`--modules 13`).
   2. Flip ONLY those 9 `m81-upper-division` nodes to `available`, build with `--live-data`, upload to `subjectmastery-audio-2`, test Cloudflare preview, deploy via `danielalanbates/website` PR, and tag `v0.16.0`.
2. **Finish Upper-Division & Master's drafting + independent verification:**
   - Independently verify `nutrition` (done 2026-12-25, PR #49), `biblical-studies` (PR #50), `church-history` (PR #51), `geography` (PR #52), `linguistics` (PR #53), `public-health` (PR #54), and `sociology` (PR #55) — all six done 2026-12-25 by second-pass skeptical re-read.
   - `accounting` upper-division drafting is complete (30/30, self-reviewed; independent verification pending). `finance` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1) and independently verified 2026-12-25 by second-pass skeptical re-read (two corrections applied, recorded in provenance). `business-management` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `ancient-civilizations` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `ethics` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `literature` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `art-history` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `music-theory` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `rhetoric-and-writing` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `latin` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `koine-greek` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `biblical-hebrew` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). Resume free-tier `pipeline/write_lessons.py --subject-major` from `christian-apologetics` onward; `christian-apologetics` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `world-religions` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `engineering-basics` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). `electronics` upper-division drafting is also complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). UD drafting is now complete across all subjects (1320/2640); remaining work is narration/site publishing (blocked on the external audio drive) and master's levels drafting. `economics` master's drafting is complete (30/30, self-reviewed 2026-12-25, muse:muse-ember-1.1; independent verification pending). All subjects master's drafting complete (2640/2640). Independent verification of all 44 drafted master's subjects is complete as of 2026-12-25 (PRs #115-#160 plus repair #157 and #161), each by second-pass skeptical re-read with corrections recorded in provenance (1320/1320 lessons carry independent_verification; 219 lessons needed 1 correction, 2 needed 2, 1099 clean). Remaining work is narration/site publishing, blocked on the external audio drive. Resume narration when the drive is available (`economics` PR #71, `biology` PR #72, `chemistry` PR #73, `world-history` PR #74, `biblical-studies` PR #75, `mathematics` PR #76, `psychology` PR #77, `us-history` PR #78, `computer-science` PR #79, `church-history` PR #80, `calculus` PR #81, `physics` PR #82, `statistics` PR #83, `philosophy` PR #84, and `astronomy` PR #85, `anatomy-and-physiology` PR #86, `logic` PR #87, `artificial-intelligence` PR #88, `geology` PR #89, `environmental-science` PR #90, `medicine-basics` PR #91, `nutrition` PR #92, `public-health` PR #93, `sociology` PR #94, `political-science` PR #95, `law-basics` PR #96, `geography` PR #97, `linguistics` PR #98, `accounting` PR #99, `finance` PR #100, `business-management` PR #101, `ancient-civilizations` PR #102, `ethics` PR #103, `literature` PR #104, `art-history` PR #105, `music-theory` PR #106, `rhetoric-and-writing` PR #107, `latin` PR #108, `koine-greek` PR #109, `biblical-hebrew` PR #110, `christian-apologetics` PR #111, `world-religions` PR #112, `engineering-basics` PR #113, `electronics` master's drafting complete 30/30 self-reviewed 2026-12-25, muse:muse-ember-1.1, independent verification pending; remaining subjects follow CONTENT_STATUS order). Independent verification of all drafted upper-division subjects is complete as of 2026-12-25 (PRs #49-#70 plus finance #35 and accounting m01-m03 #56), each by second-pass skeptical re-read with corrections recorded in provenance. through all remaining upper-division and master's lessons.
3. **Additional voices** (Trevor, Harper) for newer subjects and upper-division paths when the Mac is free, staying within Cloudflare Pages asset/size ceilings (`docs/CONTENT_PATHWAYS.md`).
4. **Depth pass** on the first 16 entry-level subjects and human listening review.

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
