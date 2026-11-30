# batesai.org integration

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Subject Mastery runs at https://batesai.org/subjectmastery/. It reuses the existing Google membership session and stores private progress, profile and Study Plan documents in Cloudflare D1. The hosting repo is `danielalanbates/website`; its Subject Mastery integration is tracked in PR #12.

| Directory | Contents |
|---|---|
| `website-files/` | Snapshot of Subject Mastery API, auth return-path support, migrations and staging script; not an independent website |
| `tests/` | Local D1 fixtures, progress/API checks, OAuth return-path and merge convergence checks |

The API has `GET /api/subjectmastery/me`, `GET/PUT/DELETE progress`, and `GET/PUT profile` and `plan`. Writes require a session and enforce same-origin rules. Completed/known progress cannot be downgraded by position-only saves. Read docs/CONTRACT.md and the hosting repo's docs/subjectmastery.md before modifying merge behavior.

## Recordings

The MP3s are not in either GitHub repo. Since 2026-11-25 they live in the Cloudflare Pages project `subjectmastery-audio` (direct upload, https://subjectmastery-audio.pages.dev/audio/<lesson key>.mp3 for John, and from contract v4 `audio/v/<voice id>/<lesson key>.mp3` for every later voice; the website function's path rule already accepts both). The website's `functions/subjectmastery/audio/[[path]].js` serves them at the player's unchanged URLs, `/subjectmastery/audio/<lesson key>.mp3`: it caches each file at the batesai.org edge and answers byte ranges itself, because pages.dev ignores Range and Safari needs 206 responses. `site-integration/audio-host/` holds that project's static files (`_headers`, index, robots, 404).

From 2026-11-17 to 2026-11-25 production had no recordings: the website's Git-built `main` cannot carry 1.3 GB of audio, so it fell back to device speech. Website PR #17 fixed that.

## Update the deployment

Since 2026-11-24, a merge to the website's `main` deploys production automatically (Cloudflare Pages Git integration builds `astro build`). Do not use `wrangler pages deploy` for the website any more.

1. Build and validate the player from this repo into a local workspace: `pipeline/build.py` with `SM_BUILD`, `SM_REPO`, `SM_AUDIO_ROOT` (the masters, one folder per voice) and `SM_DIST_DIR`. Keep all of them off Google Drive while building: Drive stalls reads for minutes while it syncs.
2. Upload the recordings first: `SM_BUILD=<build> tools/deploy_audio.sh <verified dist>`. It also checks that every `hasAudio` lesson's MP3 is on the host.
3. In a website checkout on a new branch, run `scripts/stage_subjectmastery.sh <verified dist>`. It copies data and player files, removes retired ones, keeps the licence files, and (since 2026-11-30) rebuilds the themed `index.html` from the build's own, so the stylesheet and every script module carry fresh content-hash URLs. Then run `npm test` and `npm run build`.
4. Push the branch. Cloudflare builds a preview at `<id>.website-8lz.pages.dev` (see `wrangler pages deployment list --project-name website --environment preview`). Test the preview: catalog, a lesson, a 206 range from `/subjectmastery/audio/...`, and the other site pages.
5. Open a PR and merge it. Then confirm the live catalog, a lesson, a recording Range response, and signed-out `/me`/`progress` behavior. Record the PR, merge commit and checks in docs/VALIDATION.md.

The existing migrations are additive and already deployed. Do not rerun or rewind production D1 for a static curriculum update. Production sign-in is exercised only by a person; browser automation uses mocks and never writes a real learner account.

Historical setup and rollback details are archived in `archive/2026-10-02/DEPLOY_RUNBOOK.md`. Those account IDs, branch states and deployment IDs are dated examples, not current instructions. Retired patch files are retained as implementation history; prefer current snapshots and the website PR when updating.
