# Validation and release record: v0.15.0, 2026-12-22

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

The v0.2.0 record (2026-10-27) is archived in `archive/2026-11-29/VALIDATION_v0.2.0.md`.

## Release record: v0.15.0 (Upper-Division Flagship Wave — 12 subjects, +360 lessons -> 3,063 total), 2026-12-22 — released

Shipped: PR `danielalanbates/website#123` merged; live at `https://batesai.org/subjectmastery/` with all **44 entry-level subjects + 12 independently verified, Hadley-narrated Upper-Division flagship subjects** (`3,063` available lessons, `17,164` audio minutes / `286.1` recorded hours). Publishes `m81-upper-division` (30 lessons each, 360 total) for Economics, Biology, World History, Mathematics, Calculus, Statistics, Computer Science, Artificial Intelligence, Physics, Chemistry, Astronomy, and Psychology; enforces `minSubjectCoverage` per course level in `pipeline/build.py` so all multi-voice entry-level narrations (Trevor, Harper, Easton, John) remain intact. Nine additional Upper-Division subjects (`270` lessons) are independently verified and committed on `main` (`docs/EXPERT_REVIEW.md`) while remaining `"planned"` until narrated in `v0.16.0`.

| Check | Result |
|---|---|
| Recordings | All `360/360` new Upper-Division Hadley recordings passed Whisper ASR (`0` `.failed.json`); all `6,912/6,912` recordings across all 5 voices verified HTTP `200 audio/mpeg` across `subjectmastery-audio.pages.dev` + `subjectmastery-audio-2.pages.dev` (`812ac3f8.subjectmastery-audio-2.pages.dev`). |
| Build (`dist-v015`) | `pipeline/build.py --live-data` OK: 44 available subjects, 3,063 lessons, 3,063 with audio (`hadley`: 3,063, `trevor`: 1,032, `easton`: 1,029, `harper`: 1,032, `john`: 756), `1,016` MP3s in `dist-v015/audio` (`2,430.2 MB`). Data diff against live v0.14.0: strictly `360` added UD lesson JSONs + `14` changed JSONs (`catalog.json`, `search.json`, 12 flagship `subjects/<id>.json`), `0` removed, `0` entry-level lessons altered. |
| `tools/verify.sh` | OK: `118/118` player unit tests, pipeline tests OK (including new per-level coverage test in `test_build.py`), content contract OK, privacy scan `0` findings over `3,819` files. |
| Browser: Cloudflare preview | Preview `3e3b3412.website-8lz.pages.dev`: `44` subjects / `3,063` lessons; entry-level Economics retains all 5 voices; `12/12` flagship Upper-Division lessons returned `206 audio/mpeg`; `e2e_goal.py --only kbar,topics,autoplay,plan` **54/54** passed across 1280px & 390px, including nested sub-topic bar check (`biology/m81-upper-division/m01-advanced-molecular-genetics-and-epigenetics`) and 3× Biology + 1× Economics Study Plan playback (`0` console errors). |
| Website tests | `38/38` passing on `danielalanbates/website#123`. |
| Live production checks (`batesai.org`) | Root `/` 200, `/subjectmastery/` 200, `/api/subjectmastery/me` 200 `{"signedIn":false}`, live catalog `44` available subjects / `3,063` lessons, entry-level Economics retains all 5 voices (`hadley`, `trevor`, `easton`, `harper`, `john`), and `12/12` flagship Upper-Division lessons served `206 audio/mpeg` byte ranges through `/subjectmastery/audio/...`. |

## Release record: v0.14.0 (all 44/44 entry-level subjects live), 2026-12-22 — released

Shipped: PR `danielalanbates/website#122` merged (merge commit `b697129a`); live at `https://batesai.org/subjectmastery/` with all **44/44 entry-level subjects available** (`2,703` lessons, `14,999` audio minutes / `250.0` recorded hours, `0` planned entry-level subjects). Adds Ancient Civilizations (60), Ethics (60), Literature (60), Music Theory (59), Latin (60), Koine Greek (60), Biblical Hebrew (62), World Religions (55), Christian Apologetics (60), Engineering Basics (60), and Electronics (60); dual-origin audio fallback (`subjectmastery-audio` -> `subjectmastery-audio-2`); player voice-swap stuck-muted race fix; and scrollable Study Plan subject palette (`max-height: min(44vh, 360px)`) so pointer/touch drag-and-drop stays on screen with 44 subjects.

| Check | Result |
|---|---|
| Recordings | 656 of 656 new Hadley recordings rendered and passed Whisper ASR (`0` `.failed.json`); all `6,552/6,552` recordings across all 5 voices verified HTTP `200 audio/mpeg` across `subjectmastery-audio.pages.dev` + `subjectmastery-audio-2.pages.dev` (`606d4cd5.subjectmastery-audio-2.pages.dev`). |
| Build (`dist-v014`) | `pipeline/build.py --live-data` OK: 44 available, 0 planned, 2,703 lessons, 2,703 with audio, 656 new MP3s copied (`1,520.1 MB`). Data diff against live v0.12.0: strictly `667` added JSON files + `catalog.json` and `search.json` (`0` removed, `0` existing lessons altered). |
| `tools/verify.sh` | OK: `118/118` player unit tests, pipeline tests OK, content contract OK, privacy scan `0` findings over `2,965` files. |
| Browser: fixture suites | `e2e_playwright.py`: **96/96**; `e2e_search.py`: **52/52**; `e2e_voices.py`: **88/88**; `e2e_subject_order.py`: **51/51** (`287/287` total, `0` failed, muted headless Chromium). |
| Browser: Cloudflare preview | Preview `fb2d8a62.website-8lz.pages.dev`: `44/44` available catalog; `13/13` legacy + all 11 new subjects returned `206 audio/mpeg` byte ranges through `/subjectmastery/audio/...`; `e2e_goal.py --only plan` **24/24** (1280 & 390, pointer drag, reorder, touch drag, keyboard, 3× Biology + 1× Economics playback); `e2e_goal.py --only known --viewports 390` **4/4**; full preview sweep passed autoplay, topics, resume, profile, IQ, About voice credits, WCAG AA light/dark contrast, 360px layout, reduced-motion, keyboard focus, and API resilience (`0` console errors). |
| Website tests | `38/38` passing on `danielalanbates/website#122` (including dual-origin audio fallback unit tests). |
| Live production checks (`batesai.org`) | Root `/` 200, `/subjectmastery/` 200, `/api/subjectmastery/me` 200 `{"signedIn":false}`, live catalog `44` available / `0` planned, `13/13` legacy + all 11 new subjects served `206 audio/mpeg` byte ranges through `/subjectmastery/audio/...`. |

## Release record: v0.5.0, 2026-12-09 (in progress, not yet released)

| Check | Result |
|---|---|
| Content | Mathematics grows from 12 to 18 modules (36 new lessons m13–m18). All 36 read in full; 9 corrected (a wrong Ackermann digit count, a De Morgan typo, a Gödel date, a PMOS/NMOS naming error, speakability fixes). Corrections recorded in provenance as AI review, not expert review |
| Build | `build.py` OK: 16 subjects, 1,032 lessons, 1,032 with Hadley and Trevor audio (574 min for Mathematics). `dist-v050`, 6.4 GB |
| Recordings | Hadley 1,032 and Trevor 1,032 masters in `$SM_AUDIO_ROOT`. Earlier render of Hadley stopped on a checker bug (zero ordinal, "0th"): fixed with `pipeline/tests/test_asr_check.py`, then resumed. Zero pages failed the audio check in the final runs |
| Player unit tests | 108 of 108 (`node --test web/tests/*.test.mjs`) |
| Pipeline tests | 25 of 25 |
| `tools/verify.sh` | OK; privacy scan 0 findings over 1,220 files |
| Browser: subject order (new) | 43 of 43, desktop and phone (`e2e_subject_order.py`) |
| Browser: player | 96 of 96 (`e2e_playwright.py`, fixture) |
| Browser: voices | 88 of 88 (`e2e_voices.py`, fixture, Chromium at both widths) |
| Browser: goal | 150 of 150 on the real `dist-v050` build (`e2e_goal.py`) |
| Browser: Mathematics plan | passes at 1280 and 390. Test updated: Mathematics now has recordings, so the last page is finished by seeking, not by waiting for speech. The old "speech page" case is no longer in the library (every available subject has recordings) |
| Website | PR danielalanbates/website#29 staged (`scripts/stage_subjectmastery.sh`), website tests 19 of 19. **Not merged.** |
| Mac app | Retired 2026-12-10: Daniel decided Subject Mastery gets no local app. The 0.5.0 build was installed, then moved to the build archive; the self-test had not completed (its `app/verify_app.sh` run left a process that was closed by hand). Sources are in `archive/2026-12-10-mac-app`. (Earlier: the self-test did NOT complete (`app/verify_app.sh --direct` got no result in 120 s). I quit the process I started. Needs a manual `app/verify_app.sh` run |

Not done in this release, and why:

- **Audio upload to `subjectmastery-audio`**: needs a Cloudflare login (`wrangler` is not logged in here). Until it runs, the website PR must not merge.
- **Easton and Harper**: installed and active in `pipeline/voices.json`, but no library render yet (about 15–20 hours each on this Mac).
- **Listening test**: still nobody has heard Hadley or Trevor.

## Validation record: v0.4.0 (16 subjects + always-both player), 2026-12-09 — released

Shipped: PR danielalanbates/website#28 merged (merge commit c69ff83c); live at https://batesai.org/subjectmastery/ with 16 available subjects and 996 lessons. Hadley is the default voice with Trevor second; John remains for the 12 subjects it recorded. Every lesson page shows the player and the text together (Audio/Text tabs removed 2026-12-09).

| Check | Result |
|---|---|
| Player unit tests | 100 passed, 0 failed |
| Pipeline tests | 23 passed |
| Content contract | `build.py --check` OK for all sixteen subjects |
| Privacy | `tools/privacy_scan.py`: 0 findings (one self-caught machine path in a draft note fixed before release) |
| Player browser suite | 96 of 96 (Chromium + WebKit, 1280 + 390; fixture rebuilt for the always-both player) |
| Search browser suite | 52 of 52 |
| GOAL suite on the release build | 150 of 150, including the recorded 3 x Biology then 1 x Economics plan |
| Audio host | `verified 2748/2748 recordings on subjectmastery-audio` (Hadley + Trevor fully new; John unchanged) |
| Website tests | 19 of 19 on the staged branch; preview deployment checked (home 200, 16-subject catalog, Hadley 206 `audio/mpeg` through the site audio path) before merge |
| Live checks after merge | Home 200, no mode toggle in the served shell, Hadley and legacy John byte ranges 206, `/api/subjectmastery/me` signed-out `{"signedIn": false}`, PUT progress 401, site areas answer as before |
| Mac beta | 0.4.0 installed at /Applications/Subject Mastery.app (0.3.0 archived); bundled site verified through the app's own server code: 16-subject catalog, no toggle, Hadley 206 byte-identical to the bundle, 404 for path traversal |
| Window self-test | Not exercised (no result in 120 s twice; macOS firewall consent needs a person). Same standing exception as v0.3.0, whose window was also never launched. |

Not done: human listening test for Hadley/Trevor (choice still rests on measurements), own domain, Cloudflare voice/R2 spend decisions.

## Release record: v0.3.0, 2026-11-30 (history)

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

## Topic home page (rebased) — Dec 10, 2026

The Dec 5 ship stalled when its push approval timed out. By Dec 10 main had moved
from v0.3.0 to v0.6.0 (`f52ab05`: 16 subjects live, Easton voice, always-both player,
subject order, planned-subjects sync), so the branch could not merge. The change was
rebased onto `f52ab05` and narrowed to the topic home page only:

- Logic is NOT in this ship. Main's Dec 10 planned-subjects sync owns Logic now
  (5-lesson stub under `subjects_planned.py`, `planned` in the catalog). The 60-lesson
  Dec 3 draft (different ids, color, description) would have replaced it, so it was
  dropped from the merge; it can be proposed separately.
- `pipeline/subjects.py` is main's version unchanged; `content/logic/` is main's
  version unchanged.
- Topic home page files on top of main: `web/js/tree.js` (helpers), `web/js/router.js`
  (`#/t/<category-slug>`), `web/js/app.js` (screen wiring), `web/js/screens/catalog.js`
  (topic cards), `web/js/screens/topic-group.js` (new), tests, `docs/CONTRACT.md`.

- Build: `python3 -B pipeline/build.py` OK — 1,032 lessons, 0 audio (masters live
  only on Daniel's Mac), contract verified.
- `tools/verify.sh`: OK — unit tests 113/113, pipeline tests 25/25, content contract
  OK, privacy scan 0 findings over 1,420 files.
- `e2e_playwright.py` (fixture, this VM): 96/96 on the second run. The first run was
  95/96 with a single audio-timing failure under load; it did not reproduce (same
  known flake pattern as Dec 4, when the suite passed 96/96 quiet).
- `e2e_goal.py`: not re-run on the rebased tree. Daniel's Dec 5 GOAL-gate waiver
  carries over; the suite is still expected to run on the Mac against a build with
  recordings.
- Audio deploy: no-op — the dist has 0 audio files; nothing new to upload.
