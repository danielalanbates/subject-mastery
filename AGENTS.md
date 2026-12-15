# Subject Mastery contributor instructions

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
Contact: help@batesai.org · https://batesai.org

- Read docs/GOAL.md, docs/CONTRACT.md and docs/HANDOFF.md before changing behavior. Working remotely (Muse or any agent without Daniel's Mac): read docs/MUSE.md.
- GitHub is the permanent home of the source; Daniel also keeps a copy in his Google Drive Code folder. Do the actual work (clone, build, render, test) on a local disk outside any synced folder: Google Drive stalls file reads for minutes while it syncs, which hung builds and reviews on 2026-11-29/30. Push often, then mirror results (source tree, audio masters) to Drive. Set SM_BUILD, SM_AUDIO_ROOT, SM_CONTENT_DIR and SM_DIST_DIR for the workspace. Personal paths belong only in gitignored docs/LOCAL_PATHS.md.
- Level paths (upper division, master's) stay `status: "planned"` until every lesson under them is written, reviewed and narrated (CONTRACT, "Levels").
- Never change published lesson IDs; progress depends on them. Preserve both skip buttons, exact fractional knowledge-bar movement and ordered Study Plan playback.
- New subjects remain planned until their lessons are complete, validated and reviewed. Record corrections in provenance. Preserve original text and its sources; never copy textbook prose.
- Use free model tiers or an already-included subscription quota only (never a per-call charge). Antigravity calls in pipeline/llm.py stay locked (no tool permissions) and keep a quota floor. Do not send secrets or profile data to models. Keys come from environment variables or an ignored SM_SECRETS_FILE.
- Keep sound modest. Use headless browser tests with a null audio sink (`--mute-audio --disable-audio-output`), so nothing reaches the speakers; do not take over the GUI, close other apps, run duplicate instances, or introduce persistent test/relaunch loops.
- Run player unit tests, relevant browser checks and tools/privacy_scan.py before publishing. Duration must be at most 600 seconds at 1x for each recording of each voice. Check actual audio, not only metadata, when changing narration: voices with an audio check in pipeline/voices.json are heard back segment by segment before a page is published (docs/VOICE.md). Voice ids are permanent once published, and normaliser profile 1 is frozen because John's recordings hash its output.
- No local Mac app for Subject Mastery (Daniel, 2026-12-10). The website and GitHub releases are the supported ways to use it; app sources are retired in archive/2026-12-10-mac-app.
- Preserve the PolyForm Noncommercial license and commercial rider. Respect third-party notices; no credentials, personal account paths, logs or learner exports in git.
- Public releases follow successful validation; report unverified behavior plainly. Changes to the separate website repo use a PR and its existing deployment workflow.
