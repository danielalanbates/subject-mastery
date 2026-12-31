# Subject Mastery

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
[Website](https://batesai.org/subjectmastery/) · [BatesAI](https://batesai.org) · [help@batesai.org](mailto:help@batesai.org)

Learn a subject by listening or reading. Skip what you already know, resume where you stopped, and build a personal Study Plan that plays subjects in your chosen order.

**Version 0.29.0:** 5,343 available lessons across all 44 college subjects (537.5 recorded hours), including upper-division paths in 44 core subjects (Economics, Biology, World History, Biblical Studies & Theology, Mathematics, Calculus, Statistics, Logic, Computer Science, Artificial Intelligence, Physics, Chemistry, Astronomy, Geology, Environmental Science, Anatomy & Physiology, Medicine Basics, Nutrition, Public Health, Psychology, Sociology, Political Science, Law Basics, Geography, Linguistics, Accounting, Finance, Business Management, US History, Ancient Civilizations, Philosophy, Ethics, Literature, Art History, Music Theory, Rhetoric & Writing, Latin, Koine Greek, Biblical Hebrew, Church History, Christian Apologetics, World Religions, Engineering Basics, and Electronics). Every available lesson is recorded in Hadley (default); the original 16 entry-level subjects are also recorded in Trevor and Harper, 1,029 of their pages in Easton, and 756 in John. When a page does not yet have your chosen voice, it plays in Hadley with a note. Playback speed runs up to 3x, the Study Plan tab lets you arrange subjects and topic blocks in your own order, and any page can be heard in another available voice with your choice remembered.

| Subject | Available pages | Recorded hours |
|---|---:|---:|
| Economics (incl. Upper Division) | 121 | 12.1 |
| Biology (incl. Upper Division) | 121 | 12.6 |
| World History (incl. Upper Division) | 123 | 13.1 |
| Biblical Studies & Theology (incl. Upper Division) | 125 | 12.5 |
| Mathematics (incl. Upper Division) | 162 | 15.8 |
| Calculus (incl. Upper Division) | 119 | 12.1 |
| Statistics (incl. Upper Division) | 120 | 12.5 |
| Logic (incl. Upper Division) | 120 | 11.6 |
| Computer Science (incl. Upper Division) | 120 | 11.4 |
| Artificial Intelligence (incl. Upper Division) | 120 | 11.8 |
| Physics (incl. Upper Division) | 118 | 12.5 |
| Chemistry (incl. Upper Division) | 123 | 12.1 |
| Astronomy (incl. Upper Division) | 120 | 12.7 |
| Geology (incl. Upper Division) | 120 | 11.9 |
| Environmental Science (incl. Upper Division) | 120 | 12.7 |
| Anatomy & Physiology (incl. Upper Division) | 120 | 12.3 |
| Medicine Basics (incl. Upper Division) | 119 | 13.0 |
| Nutrition (incl. Upper Division) | 120 | 13.3 |
| Public Health (incl. Upper Division) | 120 | 12.8 |
| Psychology (incl. Upper Division) | 128 | 12.8 |
| Sociology (incl. Upper Division) | 121 | 12.9 |
| Political Science (incl. Upper Division) | 117 | 12.2 |
| Law Basics (incl. Upper Division) | 120 | 12.1 |
| Geography (incl. Upper Division) | 120 | 12.1 |
| Linguistics (incl. Upper Division) | 119 | 11.6 |
| Accounting (incl. Upper Division) | 120 | 11.4 |
| Finance (incl. Upper Division) | 120 | 11.0 |
| Business Management (incl. Upper Division) | 121 | 11.8 |
| US History (incl. Upper Division) | 126 | 13.7 |
| Ancient Civilizations (incl. Upper Division) | 120 | 11.9 |
| Philosophy (incl. Upper Division) | 120 | 12.8 |
| Ethics (incl. Upper Division) | 120 | 11.5 |
| Literature (incl. Upper Division) | 120 | 11.6 |
| Art History (incl. Upper Division) | 119 | 11.6 |
| Music Theory (incl. Upper Division) | 119 | 10.8 |
| Rhetoric & Writing (incl. Upper Division) | 119 | 11.4 |
| Latin (incl. Upper Division) | 120 | 11.6 |
| Koine Greek (incl. Upper Division) | 120 | 11.9 |
| Biblical Hebrew (incl. Upper Division) | 122 | 11.4 |
| Church History (incl. Upper Division) | 126 | 13.1 |
| Christian Apologetics (incl. Upper Division) | 120 | 12.2 |
| World Religions (incl. Upper Division) | 115 | 11.5 |
| Engineering Basics (incl. Upper Division) | 120 | 11.7 |
| Electronics (incl. Upper Division) | 120 | 12.1 |

Lessons are original AI-assisted texts with review provenance. Further expert corrections are welcome. See [content status](docs/CONTENT_STATUS.md), [expert review](docs/EXPERT_REVIEW.md) and [Mathematics review](docs/MATH_REVIEW.md).

| Lesson player | Subject path | Profile and Study Plan |
|---|---|---|
| ![Lesson player](docs/img/lesson-player.png) | ![Subject path](docs/img/subject-path.png) | ![Profile and Study Plan](docs/img/profile-study-plan.png) |

## What you can do

| Feature | Behavior |
|---|---|
| Subject knowledge | A persistent subject bar and topic bar grow after each completed or known page. The fill uses the exact fraction, so a single page visibly moves the bar. |
| Already Known | Skip from the top button, the bottom text button, the mini-player, or the K key. Each skip counts toward knowledge; an undo window protects accidental clicks. |
| Continuous listening | One Play click starts a lesson. Finishing its audio completes the page and starts the next. Speed runs from 0.75x to 3x. Recordings are at most ten minutes at 1x. Device speech times are estimates. |
| Choose your narrator | Where more than one voice has read a page, a Voice picker sits in the player. Changing it swaps the recording in place at the same point in the page and remembers the choice. A page your voice has not read yet plays in its default voice and says so. |
| Search the library | Search titles, topics and summaries across every available subject from any screen. Results show each page's status and length. |
| Resume or choose any page | Selecting a subject resumes at its first unfinished page; the full topic tree lets you start anywhere. |
| Subject order | The Study Plan tab holds the autoplay switch and the subject order: choose which subjects autoplay and their order. A subject picks up where you left off, and a finished subject carries on into the next one in your order. |
| Study Plan | Drag subjects or nested topics into blocks on your profile. One block means one next unfinished lesson. Three Biology blocks then one Mathematics block play three consecutive Biology lessons, followed by Mathematics. Touch and keyboard controls are included. |
| Personal profile | Customize your name, photo/initials/emoji, bio, accent and featured subjects. |
| Estimated IQ | The requested display starts at 100 and increases with learning. It is explicitly a playful learning score, not a measured or clinical IQ. |
| Save your progress | Browser storage works without an account. Google sign-in on batesai.org syncs progress, profile and Study Plan across devices. Export/reset controls are on the Account page. |

## Run locally

The player uses vanilla JavaScript ES modules and CSS with no runtime dependencies or build tool. Python assembles curriculum data into a static site. Run commands from this repo:

```sh
python3 -B pipeline/build.py
python3 -m http.server 8765 --bind 127.0.0.1 --directory ~/Downloads/subject-mastery-build/dist
```

Open `http://127.0.0.1:8765/`. Without recordings, lessons use browser speech. This basic server is fine for reading; a host with HTTP Range support is better for audio seeking.

| Environment variable | Purpose |
|---|---|
| `SM_REPO` | Canonical source checkout when running a local mirror |
| `SM_BUILD` | Build workspace; defaults to `~/Downloads/subject-mastery-build` |
| `SM_CONTENT_DIR`, `SM_WEB_DIR`, `SM_DIST_DIR` | Override content, player source, or build destination |
| `SM_AUDIO_ROOT` | Recording masters, one folder per voice id (`<root>/<voice>/<lesson key>.mp3` with JSON sidecars). Keep it on a local disk |
| `SM_PHONON_PYTHON`, `SM_ASR_PYTHON`, `HF_HOME` | Python environments for the Phonon engine and the speech-recognition listener, and where their models download (docs/VOICE.md) |
| `SM_VOICES_DIR`, `SM_PIPER_PYTHON` | Piper voice models and Python environment (the legacy John voice) |
| `SM_SECRETS_FILE` | Ignored JSON credential file, or use provider environment variables |

The downloadable release includes a ready-built site with recordings. Serve its extracted directory with any static host supporting HTTP Range requests. Only batesai.org has the account API; other hosts run locally without syncing.

## Check the build

```sh
node --test web/tests/*.test.mjs
python3 -B -m unittest discover -s pipeline/tests
python3 -B pipeline/build.py --check
python3 -B tools/privacy_scan.py .
# Browser QA needs Python Playwright, its matching Chromium, and ffmpeg:
python3 -B web/tests/make_fixture.py ~/Downloads/subject-mastery-build/fixture-dist
python3 -B web/tests/e2e_playwright.py ~/Downloads/subject-mastery-build/fixture-dist
python3 -B web/tests/e2e_goal.py --dist ~/Downloads/subject-mastery-build/dist
python3 -B web/tests/make_fixture.py <work>/fixture-v4 --voices && python3 -B web/tests/e2e_voices.py <work>/fixture-v4 ~/Downloads/subject-mastery-build/fixture-dist <work>/screens-voices
python3 -B web/tests/e2e_math_plan.py ~/Downloads/subject-mastery-build/dist ~/Downloads/subject-mastery-build/screens-math
```

`tools/verify.sh` runs the player tests, the pipeline tests (ten-minute recording gate, voices, audio check), the content contract and the privacy scan on your own machine. Nothing runs on GitHub's servers: the workflow file is manual-only. Browser tests run headlessly and silently in isolated contexts and use mocked accounts. The Mathematics plan test uses a silent test voice to verify recording-to-speech transitions; it does not assess pronunciation. Validation details are in [docs/VALIDATION.md](docs/VALIDATION.md).

## Repository map

| Directory | Role |
|---|---|
| `web/` | Responsive player, profile, plan, local persistence and API syncing |
| `content/` | Catalog, nested subject trees, Markdown lessons and per-page provenance |
| `pipeline/` | Free-tier drafting/review, local narration, static build and validation |
| `site-integration/` | batesai.org API snapshots, migrations and integration checks |
| `docs/` | Goal, contract, source references, content review, validation and successor handoff |
| `tools/` | Local verification, privacy scan, expert-review workflow, audio deployment |
| `archive/` | Retired approaches and dated setup/deployment records |

GitHub is the permanent home of the source, and a copy is kept in Daniel's Google Drive Code folder. Builds, audio masters, logs and browser screenshots live in a local workspace outside any synced folder (Drive stalls file reads while it syncs) and are mirrored to Drive. Personal machine paths are in ignored `docs/LOCAL_PATHS.md`; credentials and learner exports are never tracked.

## Next development paths

- Publish upper-division and master's-level paths while preserving published lesson IDs, and record additional voices across the full library (see docs/HANDOFF.md).
- Have a person listen to the new voices; the choice so far rests on measurements (docs/VOICE.md).
- Add quick knowledge checks and spaced repetition to distinguish completion from retained understanding.
- Expand the catalog into deeper college and advanced paths, preserving published lesson IDs.
- Add offline web caching and accessible mathematical notation alongside spoken explanations.
- Move to its own domain once one is bought (subjectmastery.com is taken; see docs/NAMING.md). No domain was purchased.

[docs/HANDOFF.md](docs/HANDOFF.md) records architectural decisions, current state and alternatives for the next contributor. Related open-licensed projects were researched before development; see [docs/RELATED_PROJECTS.md](docs/RELATED_PROJECTS.md).

## License and contributions

Public source is licensed under **PolyForm Noncommercial 1.0.0 with a commercial-use rider**. Noncommercial use is free. Commercial use requires a separate agreement with Bates LLC; standard terms are 10% of gross revenue attributable to the product/service incorporating the software. This is source available, not OSI open source. See [LICENSE](LICENSE).

The small Piper adapter is separately GPL-3.0-or-later; reused icons retain their original ISC/MIT notices. See [NOTICE](NOTICE) and `LICENSES/`. The speech engines (Phonon, Piper), their voice models and the Whisper listener are external tools, not included in git.

Report bugs and factual corrections through GitHub issues or **help@batesai.org**. Include the lesson or screen, expected behavior and a way to reproduce it. Pull requests are welcome.
