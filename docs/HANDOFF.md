# Successor handoff: Subject Mastery, 2026-12-09 (v0.5.0 in progress)

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice ids are permanent.
The 2026-11-30 handoff is archived at archive/2026-12-09/HANDOFF_2026-11-30.md. It is superseded.

## State

| Part | State |
|---|---|
| Live website | v0.4.0 (16 subjects, 996 pages). Mathematics grows to 18 modules in v0.5.0 |
| v0.5.0 content | 1,032 pages. Hadley and Trevor cover every page |
| Player (v0.5.0) | Account › "Subject order for autoplay" (`web/js/subject-order.js`, pref `subjectOrder`). Speed up to 3x |
| Voices | Hadley (default), Trevor, John (legacy). Easton and Harper installed and active in `pipeline/voices.json`, **not yet rendered** for the library |
| Website PR | danielalanbates/website#29, branch `subjectmastery-v0.5.0`. **Do not merge** before the audio upload |
| Audio upload | Blocked: `wrangler` needs `npx wrangler login` (a person must do it) |
| Mac app | 0.5.0 installed; self-test incomplete, see docs/VALIDATION.md |

## Do next, in order

1. Daniel runs `! npx wrangler login`. Then `SM_BUILD=$SM_BUILD tools/deploy_audio.sh $SM_BUILD/dist-v050` from the repo.
2. Merge website PR #29 after the audio is live. Check the live catalog, one Mathematics lesson, and a 206 range on a recording.
3. Run `app/verify_app.sh` by hand once (it needs the Downloads consent click on first run).
4. Render Easton for the whole library (`tools/render_rest.sh --voice easton <16 subjects>`, about 15–20 hours). Then Harper. Publish a subject once its voice has read at least 95%.
5. Commit and open the PR for this repo's v0.5.0 branch, then tag the release once the audio and website are live.

## Workspace (this Mac)

| Path | Notes |
|---|---|
| `$SM_REPO` | Git clone (branch `main` at v0.4.0 plus local v0.5.0 changes) |
| `$SM_WEBSITE` | Website clone, branch `subjectmastery-v0.5.0` |
| `$SM_AUDIO_ROOT/<voice>/` | Masters: `hadley`, `trevor` complete. Keep off Google Drive |
| `$SM_BUILD/` | Builds (`dist-v050`), logs, the Phonon environment `venvs/ptts` (ptts 0.8.0) |
| `/Applications/Subject Mastery.app` | 0.5.0. Previous copy in `archive/` |

Phonon voices load with the pinned repo `hf://gradium/phonon-31m-en@92741c5b07d085ff840e26fea8ce43110b87852f` and the voice name, for example `TTS(REPO, device="metal", quant="f32", voice="Easton", …)`. Not with `31m-en-<name>`.

## Hazards

- Google Drive stalls reads for minutes. Keep the checkout, masters and builds local.
- Playwright needs its matching Chromium: `python3 -m playwright install chromium`. The subject-order test falls back to installed Chrome.
- A killed or failed `render_rest.sh` ends the run; restart with absolute log paths (a relative redirect silently fails).
- Never reuse another project's Cloudflare token. This project needs its own login.
- Stop any app instance you start. The self-test in `verify_app.sh --direct` can leave one running if it never reports.

## Further paths

| Path | Notes |
|---|---|
| Listening test | Nobody has heard Hadley, Trevor, Easton or Harper. Compare by ear (`voice-compare/` in the build) |
| Planned subjects | 28 subjects remain planned in `content/catalog.json` (logic, AI, geology and others). Each needs outline, lessons, review, audio |
| Cloud voices | Clearly better ones cost 90 to 480 USD (docs/VOICE.md). Daniel decides |
| Own domain | subjectmastery.com is taken. Nothing bought |
