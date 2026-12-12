# Successor handoff: Subject Mastery, 2026-12-10

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice IDs are permanent.
The 2026-12-09 handoff is archived at archive/2026-12-10/HANDOFF_2026-12-09.md and is superseded.

## Read first (2026-12-11, evening)

- **Storage:** the only copy of the voice masters is `$SM_ROOT/audio/<voice>` -> links to the external x10 drive (plug it in before rendering or building). Published recordings are also on the audio host.
- **Builds:** put `SM_DIST_DIR` on the same drive as the masters; recordings are then hard-linked and a build takes almost no space. Keep one current build. Sizes reported by `du` count clones and links in full.
- **Lesson writers are stopped** at Daniel's request. Restart with `pipeline/write_lessons.py <planned ids> --wait-hours 24` (env `SM_BUILD`, `SM_CONTENT_DIR=$SM_BUILD/work-content`). `pipeline/llm.py` now also uses Antigravity (locked, keeps 50% of the weekly quota free).
- **Open ideas, not built:** subject order and voice choices are per device (not synced to the account).

## State (2026-12-10)

| Part | State |
|---|---|
| Live site | batesai.org/subjectmastery: v0.8.0 (voice rotation and random voices in Settings; browser test `web/tests/e2e_voice_rotation.py`); previously v0.7.1 (autoplay follows the subject order from unlisted subjects too); previously v0.7.0 (adds the Harper voice, 1,032 of 1,032 pages; Easton 1,029 of 1,032). Website pinned to the v0.7.0 release |
| Published audio | `subjectmastery-audio`: Hadley 1,032, Trevor 1,032, John 756 (2,820 files, verified) |
| Catalog | 16 available subjects, 28 planned (`content/catalog.json`, unchanged) |
| Easton | 1,027 recordings rendered locally, not uploaded. 5 pages failed the audio check. Not in the site build |
| Harper | 1,032 of 1,032 rendered (2026-12-11). Resume any missing pages with `tools/render_rest.sh --voice harper <subjects>` |
| Planned 28 subjects | Specs in `pipeline/subjects_planned.py`, outlines (12 modules each) and the written lessons are in the repo `content/`. 13 of 1,671 lessons written as of 2026-12-10 08:35. Writing continues in the local mirror `build/work-content` |
| Autoplay | Subject order takes turns: one lesson from each listed subject, then the next. Manual Next stays in the current subject |

## Do next, in order

1. **Keep the writer going** (resumable; free-tier quotas, about 20 lessons an hour at 2026-12-10 rates, so about 3 to 4 days for the 1,671 lessons):
   `cd repo && SM_BUILD=$SM_BUILD SM_CONTENT_DIR=$SM_BUILD/work-content python3 -B pipeline/write_lessons.py <28 planned ids> --wait-hours 24`
2. **Sync to the repo at each milestone** and keep the repo current:
   `SM_WORK_CONTENT=$SM_BUILD/work-content python3 -B pipeline/sync_content.py push <subject ids>`
   Then commit on a branch, open a PR, merge, and update the table in `docs/CONTENT_STATUS.md`. Planned content does not reach the site: `build.py` emits only available subjects (checked with `build.py --check`, 2026-12-10).
3. **Narration after each subject's text is complete:** Hadley first. Trevor only when free disk allows: about 4 GB for 28 subjects, and free space must stay at or above 8 GB.
4. **Review before publishing:** AGENTS.md requires validation and review before a subject becomes available. Expert review has not happened; drafts are AI-written and AI-reviewed. Say so in the release notes.
5. **Then the depth pass on the 16 published subjects** (Daniel's choice: planned first, then depth).
6. **Publishing a subject:** set its catalog status to `available`, run `build.py --check`, run a full build with `SM_AUDIO_ROOT` pointing at a folder that links only the published voices (hadley, trevor, john; see Hazards), verify that the data matches the live build apart from the new subject, then upload audio with `tools/deploy_audio.sh`, stage the website with `scripts/stage_subjectmastery.sh`, and open the website PR.

## Hazards

- **Mac resources.** The audio check (`asr_worker.py`, Whisper) runs about 300% CPU. Never run it alongside a Harper or Trevor render. Daniel has asked that the Mac not be overloaded; keep one heavy job at a time.
- **Audio root for builds.** The registry marks Easton and Harper as active. If the build sees their partial renders it includes them, and the site would link audio that is not uploaded. Build with `SM_AUDIO_ROOT` pointing at a folder that contains only the published voices (`build/audio-published`, with symlinks to hadley, trevor, john, easton and harper).
- **Disk.** Keep free space at or above 8 GB (`tools/render_rest.sh` waits for space).
- **Google Drive stalls reads.** Work in the local mirror, not in Drive.
- **Playwright** needs its matching Chromium. The subject-order test uses a larger listen backlog; its earlier failures came from the test server, not the player.
- **Other projects share this Mac.** Some Python jobs belong to other projects (for example a `cg` project folder under the shared area, and the Qola work folder). Do not stop them without asking.

## Decisions made 2026-12-10

- Planned subjects come before the depth pass (Daniel).
- Autoplay across listed subjects takes turns, one lesson per subject, wrapping to the first (Daniel). Manual Next stays in the current subject.
- A Settings tab in the header links to Account, where subject order lives.

## Workspace

`$SM_ROOT` is the local SubjectMastery workspace folder. Its exact path is in docs/LOCAL_PATHS.md (gitignored).

| Path | Notes |
|---|---|
| `$SM_ROOT/repo` | Git clone, `main` |
| `$SM_ROOT/website` | Website clone (`public/subjectmastery` is staged from the build) |
| `$SM_ROOT/audio/<voice>/` | Masters: hadley 1,032, trevor 1,032, john 756, easton 1,029, harper 1,032 |
| `$SM_ROOT/build/` | `dist-v052` (live build), `work-content` (writing mirror), `audio-published` (published voices only), `logs/` |
| Phonon environment | `build/venvs/ptts`. Load voices with the pinned repo `hf://gradium/phonon-31m-en@92741c5b07d085ff840e26fea8ce43110b87852f` |

## Further paths

| Path | Notes |
|---|---|
| Listening test | Nobody has heard Hadley, Trevor, Easton or Harper. Compare by ear before choosing a default |
| Cloud voices | Clearly better ones cost 90 to 480 USD (docs/VOICE.md). Daniel decides |
| Domain | subjectmastery.com is taken. Nothing bought |
