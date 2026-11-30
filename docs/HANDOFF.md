# Successor handoff: Subject Mastery, 2026-11-30

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, GOAL.md and CONTRACT.md first. Published lesson IDs and voice ids are permanent.
This handoff supersedes the 2026-10-27 one (`archive/2026-11-29/HANDOFF_2026-10-27.md`).

## Current state (v0.3.0)

| Part | State |
|---|---|
| Public website | https://batesai.org/subjectmastery/: 756 pages in twelve subjects, every page recorded |
| Subjects | Economics, Biology, World History, Biblical Studies & Theology, Mathematics, Calculus, Computer Science, Physics, Chemistry, Psychology, US History, Church History |
| Voices | **Hadley** (default) and **Trevor**: Phonon 31m, rendered with a segment-by-segment audio check. **John**: Piper, legacy, plays wherever the new voices have not recorded a subject yet. Decision, measurements and licences: docs/VOICE.md |
| Player | Voice picker and Narration voice setting (contract v4). Hidden while only one voice is published |
| Waiting to publish | Statistics, Philosophy, Astronomy, Anatomy & Physiology: 240 pages, drafted and expert-reviewed (298 corrections, docs/EXPERT_REVIEW.md). They become available once narrated |
| Review | Every one of the 996 written lessons has an expert-review record in provenance |
| Source | Public `danielalanbates/subject-mastery`, release v0.3.0. No GitHub compute: the workflow is manual-only; run `tools/verify.sh` |
| Website integration | Private `danielalanbates/website`; `scripts/stage_subjectmastery.sh` stages a build and rebuilds the themed index.html. A merge to its `main` deploys production |
| Recordings | Cloudflare Pages project `subjectmastery-audio` (direct upload). John at `audio/<key>.mp3`, later voices at `audio/v/<voice>/<key>.mp3` |
| Mac beta | /Applications/Subject Mastery.app; see docs/VALIDATION.md for the installed version |

## What happened on 2026-11-29/30

| Area | Change |
|---|---|
| Voices | Daniel asked for high quality voices. Two researchers surveyed 30+ open speech models and a third verified licences; Phonon 31m (Apache-2.0, 12 US voices) won. Eight of its voices were measured against John on five lessons. `tts.py` became registry-driven (`voices.json`) with engine workers, a normaliser profile 2 and the audio check |
| Player | Several narrations per page, default by registry order, fallback when a recording is missing or fails to load, positions mapped across voices of different pace |
| Content | Calculus and Physics activated. The four new subjects expert-reviewed and applied |
| Process | Work moved off Google Drive to a local workspace after Drive stalled reads twice. GitHub Actions stopped (manual-only). Browser tests made silent and independent of the Mac's audio device |

## The render in progress

A detached job renders Hadley, then Trevor, for all sixteen subjects (996 pages a voice, about
55 seconds a page here, so roughly 15 hours a voice). It is safe to stop and start; finished pages are
skipped.

| Thing | Where (Daniel's machine; exact paths in LOCAL_PATHS.md) |
|---|---|
| Script | `<workspace>/render/render.sh hadley trevor` (one `tts.py` run per voice and subject, from a frozen snapshot of `pipeline/` and `content/`) |
| Progress | `<workspace>/logs/render.out`; finished subjects in `<workspace>/render/done.txt` |
| Masters | `$SM_AUDIO_ROOT/<voice>/…`: a local, persistent folder outside the home directory and outside Drive. Each finished subject is mirrored to Drive `Code/_work/subject-mastery-work/audio/` |
| Withheld pages | `<key>.failed.json` beside where the MP3 would be; retry with `tts.py --voice <id> --retry-failed <subject>` |

If the workspace is gone (it is in a temporary folder that a reboot clears), recreate it: clone the repo, make the
`ptts` environment (docs/VOICE.md "How to render"), point `SM_AUDIO_ROOT` at the masters and run
`tts.py --voice hadley <subject>` per subject. Nothing already rendered is lost.

## Where the session of 2026-11-30 stopped (usage limit)

- **Hadley has finished Economics (61 of 61, none withheld).** A build with it passed `web/tests/e2e_voices_site.py` 21 of 21 locally, but it is **not deployed**: the live site still plays John everywhere. Publishing it is the next step below, starting at step 3.
- The render carries on by itself with the other subjects, then Trevor.
- An independent code review of the v0.3.0 voice code was started and stopped unfinished; nothing from it has been applied. Run one before the next release.
- The v0.3.0 GitHub release was still uploading its 1.56 GB site archive. If it is still a draft, upload `subject-mastery-v0.3.0-web.zip` again (`gh release upload`) and publish it.
- Branch `voices-rollout` holds two commits after v0.3.0 (a fairer audio check, this note, the site voice check). Merge it with the next release.

## Publish a newly narrated subject (repeat as subjects finish)

1. `python3 -B pipeline/build.py` with `SM_AUDIO_ROOT` set. A voice appears for a subject once it has
   read 95% of it (`minSubjectCoverage`); the build prints which voices are still held back.
2. For the four new subjects, set their status to `available` in `content/catalog.json` once Hadley has
   read them, and rebuild. Commit that change.
3. `tools/verify.sh`, then the browser suites against the build (README) and `web/tests/e2e_voices_site.py --dist <dist>`, then
   `SM_BUILD=<workspace> tools/deploy_audio.sh <dist>` (uploads only new files, verifies every recording).
4. In a website checkout on a new branch from its `main`: `scripts/stage_subjectmastery.sh <dist>`,
   `node --test tests/*.test.mjs`, commit, push. Test the Cloudflare preview
   (`wrangler pages deployment list --project-name website --environment preview`), open a PR, merge,
   then check the live catalog, a lesson and a recording's byte range.
5. Refresh the Mac beta: `SM_BUILD=<workspace> SM_APP_SITE=<dist> SM_APP_ARCHIVE=<durable folder> bash app/build_app.sh`.
6. Record what was checked in docs/VALIDATION.md.

## Machine hazards seen

- **Google Drive stalls reads** for minutes while it syncs (a build sat ten minutes on one `open`; a
  review script hung). Keep the checkout, masters and builds on a local disk and mirror to Drive.
- **The Mac's audio device can be asleep.** Browser playback clocks then stop, which looked like a
  player regression. The browser suites now pass `--disable-audio-output` (a null sink).
- **Phonon drops or repeats words now and then** (3 of 40 single-take pages in the benchmark) and
  adds a faint sound after some short headings. The audio check exists for this; do not publish
  unchecked Phonon audio. Whisper needs timestamps on for passages over 30 seconds, or it reports
  skips that are not there.
- **Phonon's own text rewriting is wrong for this library** ("the Sun." becomes "the Sunday"). Keep
  `"rewrites": "none"` and let profile 2 spell numbers.
- **Disk:** free space swings between 12 and 21 GB with other sessions' work; Daniel's floor is 8 GB.
  `tts.py` stops near 9.5 GB and the render script waits below 11.
- **Memory:** 8 GB. One engine and one listener at a time; two Metal engines are no faster than one.
- **Never more than four agents at once** (Daniel's rule), and no GitHub compute.

## Further paths

| Path | Notes |
|---|---|
| Listening test | Nobody has heard the new voices. Samples of eight Phonon voices and John on five lessons are in the workspace `voice-compare/`. If Daniel prefers another pair, change `voices.json` and render |
| Pronunciation | Rare terms are probably the weakest point (adenosine triphosphate, ceteris paribus, Ur-Nammu were misheard by Whisper for every voice). Confirm by ear, then add respellings to `RESPELL` in `tts.py` |
| Faster renders | CPU `q8` and Metal `f32` together gave 1.5x in a test; a second machine would halve the time |
| Storage at scale | A Pages deploy is a whole snapshot, so every MP3 must be on disk for every audio deploy. Cloudflare R2 would allow incremental uploads; it needs a payment method on the account, which is Daniel's call |
| Cloud voices | Clearly better ones cost 90 to 480 USD for this library (docs/VOICE.md); needs Daniel's approval |
| Knowledge checks and spaced repetition | Completion still measures exposure plus self-report |
| Own domain | subjectmastery.com is taken; docs/NAMING.md has a shortlist. Nothing bought |
| Offline PWA | Needs a cache plan for several gigabytes of audio per voice |

Retired code belongs in archive/ with a note on why. Keep keys, personal information, audio masters,
logs, generated builds and learner data out of git.
