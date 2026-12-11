# Validation and release record: v0.3.0, 2026-11-30

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

The v0.2.0 record (2026-10-27) is archived in `archive/2026-11-29/VALIDATION_v0.2.0.md`.

| Check | Result |
|---|---|
| Player unit tests | 100 passed, 0 failed (91 earlier plus 9 for voices, the voice preference and catalog credits) |
| Pipeline tests | 23 passed: ten-minute gate for every voice, multi-voice build, whole-subject publishing, registry validation, the audio check's retakes, blemishes, second opinion and failure notes, normaliser profiles 1 (golden) and 2 |
| Content contract | `build.py --check` OK for all twelve available subjects; the build's own verify step passed |
| Recordings | 756 of 756 pages have a John recording, 86.5 hours, longest 546 s (limit 600 s). Hadley and Trevor are not published yet (still rendering; a voice is published a whole subject at a time) |
| Voice browser suite (`e2e_voices.py`, fixture with two voices) | 174 passed: Chromium and WebKit at 1280 and 390. Picker, default voice, in-place change at the same point of the page, remembered choice, page not recorded by the chosen voice, recording that fails to load, account setting, About credits, data from before contract v4 |
| Player browser suite (`e2e_playwright.py`, fixture) | 96 of 96 |
| Search browser suite (`e2e_search.py`, fixture) | 52 of 52 |
| GOAL suite, real 0.3.0 build, 1280 and 390 | 138 of 138, including the exact plan of three Biology pages then one Economics page with one Play click |
| GOAL suite on the Cloudflare preview | Knowledge bar and audio-end groups 30 of 30 in a first run that ended when the browser was closed mid-run; the remaining groups (autoplay, topics, resume, plan, profile, IQ, about, accessibility, API) 86 of 86 in a second run. The page-by-page "Already Known on every page" group ran only on the local build |
| GOAL suite on the live site after deploy | 108 of 108 at 1280 and 390: knowledge bar, rise, autoplay, topics, resume, Study Plan, profile, IQ, about, accessibility, API. Read-only, signed out, accounts mocked |
| Website tests | 19 of 19 in the website repo |
| Live checks after deploy | Catalog: 12 available subjects, 756 pages, 5,191 minutes. Calculus, Physics and Biology lessons load with John's recording; a byte-range request for each returns 206 `audio/mpeg`. Signed out, `/me` returns `{"signedIn":false}` and `/progress` returns 401. `/`, `/membership`, `/products`, `/fitness`, `/play` and the two games answer as before. The light-mode contrast fix is served |
| Audio host | 118 new files uploaded to `subjectmastery-audio`; all 756 recordings verified there before the website changed |
| Mac beta | Version 0.3.0, build 20261130.0253, ad-hoc signed. The bundle holds 756 recordings. Its bundled site, served by the app's own server code, returned the catalog (12 subjects), a 206 range with bytes identical to the bundled file, the search index and `voices.js`, and 404 for path traversal. The previous 0.2.0 app was moved to an archive folder; one copy is installed |
| Privacy | `tools/privacy_scan.py`: 0 findings over 1,178 files |

## Voices (measured, not yet heard)

Eight Phonon voices and John's existing recordings on the same five lessons (docs/VOICE.md has the table):
Hadley 4.49 predicted naturalness and 1.57% heard-back error, Trevor 4.42 and 1.52%, John 4.02 and 4.77%.
Real page renders with the segment-by-segment audio check behaved as designed: retakes fixed stray
sounds after short headings, and no page failed in the first subject.

## Not exercised in this run

- **Listening by a person.** The voice choice rests on speech-recognition error, a naturalness predictor and pace.
- The Mac app's window (it was not launched; only its bundled site and server code were tested).
- A real Google sign-in.
- The Voice picker on the live site: it stays hidden until a second voice is published there. It was tested on the fixture in two browser engines.
- `e2e_math_plan.py` (Mathematics has recordings, so its recording-to-speech case does not apply).

Browser tests used mocked accounts and a null audio sink. No real learner data was read or changed, and
nothing was played through the speakers. Every test server and browser was stopped.

## Two findings worth knowing

- **GitHub compute.** The repository's workflow ran on every push until this release (about ten runs in
  this session before it was noticed). It is now manual-only.
- **A false alarm.** Midway, the GOAL suite reported that a page no longer completed when its audio ended.
  The player was fine: the Mac's audio device was not running, so browser playback clocks had stopped. The
  suites now use a null audio sink and do not depend on the device.

## Published build

- Live site: https://batesai.org/subjectmastery/
- Website: pull request 22 in `danielalanbates/website`, merge commit `0cb9683`; Cloudflare production deployment `f22af571`.
- Audio host: Cloudflare Pages project `subjectmastery-audio`, deployment `8fb5061d`.
- Mac beta: `/Applications/Subject Mastery.app` 0.3.0.
- GitHub release: https://github.com/danielalanbates/subject-mastery/releases/tag/v0.3.0

Every lesson is AI-assisted educational content and all narration is AI-generated speech. Expert AI
review is not the same as review by credentialed subject experts, and finite tests cannot prove the
absence of all defects.

## Topic home page + Logic (planned) — Dec 5, 2026

Home page shows topic cards instead of subject cards (topics derived from catalog
`category` data at runtime; resume goes to the topic's most recently touched
in-progress lesson, else the first unfinished lesson). New route `#/t/<category-slug>`.
Logic added as a `planned` subject: 60 lessons drafted directly, still awaiting expert
review and narration before it can become available.

- Build: `python3 -B pipeline/build.py` OK — 756 lessons, 0 audio (audio masters live
  only on Daniel's Mac; the build is deterministic, two runs byte-identical).
- `tools/verify.sh`: OK — unit tests 104/104, pipeline tests 23/23, content contract OK,
  privacy scan 0 findings over 1,242 files.
- `e2e_playwright.py` (fixture, this VM): 96/96 passed, including all topic-home-page
  checks.
- `e2e_goal.py` (fresh dist, this VM): 109/117, twice, same 8 failures — classified
  against a pristine-v0.3.0 baseline run: 6 are 0-audio artifacts (the dist has no
  recordings by design here; they fail identically on v0.3.0 and cannot pass on this
  VM), 1 is pre-existing on v0.3.0 (profile page 364px wide at a 360px viewport), 1 is
  an unreproducible flake (Social Sciences Review button at 390px passes in isolation).
  The baseline run itself failed 11. None is a regression from the topic home page or
  Logic changes. **Daniel waived the GOAL gate for this ship on Dec 5, 2026** on that
  evidence; the suite should be run on the Mac against a build with recordings.
- Audio deploy: no-op — the dist has 0 audio files; all recordings named in the lesson
  data already resolve on the `subjectmastery-audio` host (verified by HEAD checks).
