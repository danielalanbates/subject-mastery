# Successor handoff: Subject Mastery, 2026-12-27

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice IDs are permanent.
Remote agents (no Mac, no audio masters): start with docs/MUSE.md; cloud narration is in docs/CLOUD.md. Older handoffs are under `archive/`.

## State

| Part | State |
|---|---|
| Live site | `batesai.org/subjectmastery`: v0.28.0 — **all 44/44 entry-level subjects + all 44 Upper-Division paths + 42/44 Master's levels available** (`5,283` lessons). Master's Wave 7 published 2026-12-30: 180 more Hadley lessons (latin, koine-greek, biblical-hebrew, church-history, christian-apologetics, world-religions). Only engineering-basics and electronics master's levels remain (60 lessons). |
| Catalog | 44 available subjects, all with live `m81-upper-division` paths; 42 `m91-masters-level` nodes `available`, 2 still `planned`. All 5,343 written lessons (2,703 entry + 1,320 upper-division + 1,320 master's) are drafted and independently verified; the remaining work is narrating and publishing the other 2 master's levels (60 lessons) in waves. |
| Voices | Hadley on all 5,283 published pages. Trevor and Harper on the original 1,032 entry-level pages; Easton on 1,029; John on 756. Hadley recordings for post-v0.12.0 pages live on `subjectmastery-audio-2` (3,278 files on audio-2 after v0.28.0) and are served through `batesai.org/subjectmastery/audio/...`. Deploy check verified 7,872/7,872 recordings across both audio origins. |
| Higher levels queued | All 44 master's levels (1,320 lessons) are drafted and independently verified (`docs/EXPERT_REVIEW.md`). Published: Waves 1–2 at v0.23.0 (economics, biology, world-history, mathematics, calculus, statistics, computer-science, artificial-intelligence, physics, chemistry, astronomy, psychology) Wave 3 at v0.24.0 (biblical-studies, logic, geology, environmental-science, anatomy-and-physiology, medicine-basics) and Wave 4 at v0.25.0 (nutrition, public-health, sociology, political-science, law-basics, geography) Wave 5 at v0.26.0 (linguistics, accounting, finance, business-management, us-history, ancient-civilizations) Wave 6 at v0.27.0 (philosophy, ethics, literature, art-history, music-theory, rhetoric-and-writing) and Wave 7 at v0.28.0 (latin, koine-greek, biblical-hebrew, church-history, christian-apologetics, world-religions) — 1,260 lessons. Remaining: 2 subjects (60 lessons) — engineering-basics, electronics. Render in catalog-order waves of ~6 subjects (`--modules 14`; mathematics used `--modules 20`), rewrite ASR blockers as full sentences, watch the 600 s page rule (trim redundant sentences when a page warns over), flip only at 30/30, publish per wave. |
| Build & tooling | `pipeline/build.py --live-data <website/public/subjectmastery/data>` enforces `minSubjectCoverage` per course level so adding Hadley-only upper-division paths preserves entry-level Trevor/Harper/Easton/John narrations. `pipeline/tts.py` honors `SM_MIN_FREE_GB`. `tools/deploy_audio.sh` honors `SM_AUDIO_PROJECT` and `SM_AUDIO_ORIGINS`. |

## Do next, in order

1. **Master's levels, in waves (next releases):**
   1. Narrate each wave with Hadley (`--modules 14`), in catalog order: `economics`, `biology`, `world-history`, `mathematics`, `calculus`, `statistics`, `computer-science`, `artificial-intelligence`, `physics`, `chemistry`, `astronomy`, `psychology`, `logic`, `biblical-studies`, `nutrition`, `public-health`, `sociology`, `geography`, `linguistics`, `accounting`, `finance`, `business-management`, `ancient-civilizations`, `ethics`, `literature`, `art-history`, `music-theory`, `rhetoric-and-writing`, `latin`, `koine-greek`, `biblical-hebrew`, `church-history`, `christian-apologetics`, `world-religions`, `medicine-basics`, `anatomy-and-physiology`, `political-science`, `law-basics`, `geology`, `environmental-science`, `philosophy`, `engineering-basics`, `electronics` (1,320 lessons total). One subject ≈ 25 minutes at ~40 s/lesson; runs are resumable (sidecars skip finished pages). Pages that fail the audio check get a `.failed.json` naming the blocker segment: rewrite that sentence as a full grammatical sentence (telegraphic fragments and exotic term lists are the usual cause), then re-render; seed retries alone rarely help.
   2. Per wave: flip the wave's `m91-masters-level` nodes to `available` only when all 30 recordings per subject pass, run `tools/verify.sh`, build with `--live-data`, reassemble the full `subjectmastery-audio-2` snapshot (download the currently deployed set from the live origin, merge the new renders, then deploy), stage via `danielalanbates/website` PR, merge after the Pages check, verify the live catalog count, and tag the release. Delete local `dist`/`audio-host` copies after each deploy to hold the disk floor (`SM_MIN_FREE_GB=8.0` was used from v0.22.0; the default guard is 9.0).
2. **Master's publishing notes:** flipping is per subject (all 30 recordings passing), never per lesson; `pipeline/build.py --check` enforces title, word-count (600–1000 prose words), and Key-ideas bullets at publish time, so run it before narrating a wave if texts were edited.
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
- **Snapshot path lists go stale.** `build/hadley-paths-v22.txt` missed 150 live Hadley paths; the v0.23.0 snapshot deploy therefore deleted 6 live upper-division files from `subjectmastery-audio-2` (caught by the deploy verify, 8,226/8,232, and restored by re-rendering those 6 pages). Regenerate the fetch list from the built dist data every publish (`build/hadley-paths-live.txt` pattern: every `/hadley/` audio path in `dist/data/lessons/**/*.json`), probe-fetch those, and never ignore a short verify count.
- **Google Drive stalls reads.** Work in the local mirror, not in Drive. Keep `SM_TMP_DIR` on local disk too: a Drive temp dir stalled the Phonon worker idle on 2026-12-28 (chemistry frozen at 10 recordings for 20 minutes); a local temp dir restored full speed immediately.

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
