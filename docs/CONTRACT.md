# Subject Mastery — shared contract (v1, with v2, v3 and v4 additions)

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved. · help@batesai.org · https://batesai.org

Every part of the system (content pipeline, web player, server API) agrees on
this file. Change it here first, then in code.

## Product

Standardized subject paths you can **play as audio or read as text**, with progress
tracking and an easy **"Already know this"** skip. Not a tutor, not accredited.
"Mastery" = command of a field's knowledge (explain + use it), not a degree.

Live URL: `https://batesai.org/subjectmastery/` (no own domain yet — Daniel approves any purchase).

## Locations

| What | Where |
|---|---|
| Source of truth (git) | GitHub `danielalanbates/subject-mastery`. Daniel also keeps a copy in Google Drive `My Drive/Code` (exact path in the gitignored `docs/LOCAL_PATHS.md`) |
| Working checkout, builds, logs, test output (never inside a synced folder) | `$SM_BUILD`, a local workspace; `$SM_REPO` is the checkout |
| Audio masters (gitignored; mirrored to Drive) | `$SM_AUDIO_ROOT/<voice id>/<subject>/<module>/<lesson>.mp3` plus `.json` sidecars (v4) |
| Built static site (what gets staged into the website) | `$SM_DIST_DIR` → website `public/subjectmastery/`; recordings go to the `subjectmastery-audio` Pages project |

## IDs

- `subjectId`, `moduleId`, `lessonId` slugs: `^[a-z0-9]+(-[a-z0-9]+)*$`, ≤ 48 chars.
- Module ids are ordered with a numeric prefix: `m01-foundations`, `m02-…`.
- Lesson ids likewise: `l01-what-is-economics`.
- **Global lesson key** (used for progress everywhere): `"<subjectId>/<moduleId>/<lessonId>"`,
  regex `^[a-z0-9-]{1,48}/[a-z0-9-]{1,48}/[a-z0-9-]{1,48}$`.
- IDs are permanent once published (progress is keyed on them). Retitle freely; never re-slug.

## Content source files (`content/`)

```
content/
  catalog.json                      # every subject, available or planned
  <subjectId>/
    subject.json                    # the ordered path
    lessons/<moduleId>/<lessonId>.md   # the lesson script (same words as the audio)
```

`content/catalog.json`
```json
{ "version": 1,
  "subjects": [
    { "id": "economics", "title": "Economics", "tagline": "…", "category": "Social Sciences",
      "status": "available" }          // or "planned" (shown as coming soon, no path yet)
  ] }
```

`content/<subjectId>/subject.json`
```json
{ "id": "economics", "title": "Economics", "tagline": "one line", "description": "2–3 sentences",
  "category": "Social Sciences", "color": "#1f6feb",
  "modules": [
    { "id": "m01-foundations", "title": "Foundations", "summary": "one sentence",
      "lessons": [ { "id": "l01-scarcity-and-choice", "title": "Scarcity and Choice", "summary": "one sentence" } ] }
  ] }
```

Lesson markdown (`lessons/<moduleId>/<lessonId>.md`): starts with `# <Lesson title>`, then
600–1000 words of prose **written for the ear** (no tables, no code blocks, no images,
no "as shown below", spell out symbols). Optional final section `## Key ideas` with 3–6
bullets. Bible quotations only from public-domain translations (KJV, WEB, ASV) and say which.

## Built static data (`dist/data/`) — what the web player reads

`dist/data/catalog.json` — content/catalog.json enriched with, per available subject:
`moduleCount`, `lessonCount`, `minutes` (total, integer), `color`, `description`.

`dist/data/subjects/<subjectId>.json` — subject.json enriched per lesson with:
`key` (global lesson key), `minutes` (integer, ≥1), `hasAudio` (bool), `hasText` (bool).

`dist/data/lessons/<subjectId>/<moduleId>/<lessonId>.json`
```json
{ "key": "economics/m01-foundations/l01-scarcity-and-choice",
  "title": "Scarcity and Choice", "markdown": "…full lesson markdown…",
  "words": 812, "minutes": 6,
  "audio": "audio/economics/m01-foundations/l01-scarcity-and-choice.mp3",   // relative to the app root, or null
  "durationSec": 371, "voice": "piper:en_US-ryan-high" }
```
From v4 the lesson file also carries `narrations` and the catalog carries `voices`; see
"Narration voices (v4)" below. `audio`, `durationSec` and `voice` stay, and always describe the
page's default narration, so a player written for v1 to v3 keeps working.

`dist/data/search.json` — **v3 addition (2026-10-27): the library search index.** Written by
`pipeline/build.py` for **available** subjects only, so the player can search the whole library
without loading every subject file. One compact entry per subject, per topic (module) node and
per lesson **with text**, in path order: catalog order, then each subject depth first (a node,
its own lessons, then its sub-topics, the same order as `web/js/tree.js`). No lesson body text.
Compact JSON (no whitespace, UTF-8); the same content always gives the same bytes.
```json
{ "version": 1,
  "entries": [
    { "key": "economics", "kind": "subject", "title": "Economics", "summary": "<tagline>", "breadcrumb": [] },
    { "key": "economics/m01-foundations", "kind": "topic", "title": "Foundations", "summary": "…",
      "breadcrumb": ["Economics"] },
    { "key": "economics/m01-foundations/l01-scarcity-and-choice", "kind": "lesson", "title": "Scarcity and Choice",
      "summary": "…", "breadcrumb": ["Economics", "Foundations"], "minutes": 6 } ] }
```
- `key`: subject id, topic key, or global lesson key (v2 regexes). `kind`: `subject` | `topic` | `lesson`.
- `summary`: the subject's `tagline`, the module's `summary`, or the lesson's `summary` (`""` if none).
- `breadcrumb`: ancestor titles, subject first (`[]` for a subject). `minutes`: lessons only, as in the subject file.
- Every topic node is listed, even one with no written lessons yet; lessons without text are not.
- Readers validate entries and drop any they do not understand. A host without `search.json` (older
  builds) still works: the player builds the identical list from `data/subjects/<id>.json`
  (`entriesFromSubjects()` in `web/js/search.js`), and fills in any available subject the file lacks.
- Route: `#/search?q=<text>` (URL-encoded, at most 200 characters).

All URLs in the player are **relative** (the app lives at `/subjectmastery/` live and at
`/` under a local static server). The only absolute paths are the site APIs below.

## Audio

Every recording is made locally with open speech models; no text or audio goes to a cloud voice
service. Engines, voices, pacing and encoding are data, in `pipeline/voices.json` (v4, below).
All voices are encoded as mono MP3 at the same modest loudness (`loudnorm I=-19`), so changing
voice never changes the volume. John (Piper) is 22.05 kHz at 40 kbps; voices added from v4 on
default to 24 kHz at 56 kbps with a limiter. **Every recording of every voice is at most 600
seconds at 1x** (the page rule); `build.py` refuses a longer one.

## Narration voices (v4, 2026-11-29)

A page can be read by more than one voice, and a new voice can be rolled out page by page.

**Registry: `pipeline/voices.json`** (source of truth; order = default preference).
```json
{ "version": 1, "voices": [
  { "id": "hadley", "engine": "phonon", "model": "31m-en-hadley", "status": "active",
    "name": "Hadley", "gender": "female", "accent": "US English", "style": "Settled, even-toned and kind",
    "engineName": "Phonon 31m", "engineUrl": "https://…", "engineLicence": "Apache-2.0",
    "credit": "…", "licence": "Apache-2.0", "licenceUrl": "https://…",
    "normaliser": 2,
    "settings": { "repo": "hf://gradium/phonon-31m-en@<commit>", "voice": "Hadley", "quant": "f32", "temperature": 0.3, "lang": "en" },
    "runtime":  { "device": "metal", "threads": 4, "seed": 20261129 },
    "check":    { "asr": "base.en", "attempts": 3 },
    "encode":   { "sampleRate": 24000, "bitrate": "56k" } },
  { "id": "john", "engine": "piper", "model": "en_US-john-medium", "status": "legacy",
    "sitePrefix": "audio/", "hash": "v1", "normaliser": 1, "settings": { "lengthScale": 1.15 }, "…": "…" } ] }
```
- `id`: slug, at most 32 characters, permanent once published (it is in URLs and in learners' saved preference).
- `engine` + `model` form the **voice tag** `"<engine>:<model>"` (`^[a-z0-9]+:[A-Za-z0-9_.-]{1,64}$`), written
  to sidecars and lesson files. It is unique per voice.
- `status`: `active` (rendered for new pages and published), `legacy` (published where current recordings
  exist; no longer rendered), `candidate` (being tried with `voice_compare.py`; never published).
- `settings`: everything audible. `runtime`: device, threads and base seed; not audible in the sense of the
  freshness hash. `check`: the audio check (below). `encode`: overrides of the default encoding.
- `normaliser`: speech normaliser profile. Profile 1 is frozen (John's recordings depend on it); voices added
  from v4 on use profile 2 or later, which may add respellings (`RESPELL` in `tts.py`).
- `sitePrefix`: where the voice's files sit in the built site. Default `audio/v/<id>/`. John keeps `audio/`,
  the pre-v4 location, so every existing URL still works.

**Masters:** `<SM_AUDIO_ROOT>/<voice id>/<lesson key>.mp3` plus sidecar `<lesson key>.json`
`{ key, durationSec, voice (tag), voiceId, textSha256, words, bytes, rendered, seed?, attempts?, check? }`.
A recording is **current** when `textSha256` equals `tts.text_hash(voice, segments)` and `voice` equals the
voice's tag. John's hash is the pre-v4 formula (`"hash": "v1"`), so no existing recording was invalidated.
A page that failed its audio check has no sidecar; it has `<lesson key>.failed.json` instead.

**Audio check.** A voice with `check.asr` is heard back by local speech recognition
(`pipeline/asr_worker.py`, faster-whisper) segment by segment, and `asr_check.judge` compares the
transcript with the script. A page with a silent segment, 5 or more script words in a row not heard,
6 or more extra words in a row, a segment over 30% different, or over 8% different overall is rendered
again with a new seed, up to `check.attempts` tries. A page that never passes is not published (the
next voice in the registry, or the device's own voice, reads it) and is listed in the render log. This
exists because Phonon is autoregressive and can drop or repeat words; Piper cannot and has no check.

**Built data.**
- `data/catalog.json` gains `voices`: one entry per voice that has at least one published recording,
  in registry order: `{ id, voice (tag), name, recordings, gender?, accent?, style?, engineName?, engineUrl?,
  engineLicence?, credit?, licence?, licenceUrl? }`.
- `data/lessons/<key>.json` gains `narrations`: `[ { id, voice (tag), audio, durationSec } ]`, every current
  recording of the page, in registry order. `[]` when the page has none. `audio`, `durationSec` and `voice`
  equal the first entry (or are `null`). `minutes` and `hasAudio` follow the first entry.
- Files: `<sitePrefix><lesson key>.mp3`, for example `audio/v/hadley/economics/m01-foundations/l01-….mp3`.

**Player.**
- `sm.prefs.v1` gains `voice`: a voice id, or `null` for automatic (each page's default narration).
- A page plays the listener's voice if that voice has recorded it; otherwise its default narration, with a
  plain note naming both voices. A recording that fails to load falls back to the page's next voice, then to
  the device's own voice.
- With more than one voice, the player shows a Voice picker (every catalog voice; ones that have not read
  this page are listed but cannot be chosen). Changing it swaps the recording in place at the same
  proportion of the page, keeps playing if it was playing, and saves the preference. The account page has
  the same setting plus "Automatic".
- Saved positions are seconds. `sm.poslen.v1` (this device only) remembers the length of the recording a
  position was saved in, so resuming in a voice with a different pace lands on the same place.
- Unknown voices, malformed entries and unsafe audio paths are ignored, never played.

## Progress model

Status per lesson key: `in_progress` | `completed` | `known` (skipped as already known).
Absent = not started. Each record: `{ status, position (seconds, float), updatedAt (ms epoch) }`.

- **Always** stored in `localStorage` key `sm.progress.v1` = `{ "<key>": {status, position, updatedAt} }`.
- When signed in, synced with the server; **last-write-wins on `updatedAt`** per key, except
  a `completed`/`known` record is never downgraded to `in_progress` by a merely-newer position save.
- Prefs in `localStorage` `sm.prefs.v1` = `{ rate: 1, autoplayNext: true, voice: null, subjectOrder: [], voiceMode: 'one', voiceList: [] }` (`voice` from v4). `voiceMode` (added 2026-12-11, set on the Settings tab): `one` plays `voice`; `list` gives each new page the next voice of `voiceList`; `random` picks one of them, not the same twice running. A page keeps the voice it played with (`sm.voiceturn.v1` = `{key, id}`, this device only), a pick in the player then applies to that page only, and a page none of the listed voices recorded plays as in `one`. `rate` runs from 0.75× to 3× (options 0.75, 1, 1.25, 1.5, 1.75, 2, 2.5, 3; added 2026-12-09, the old ceiling was 2×). `subjectOrder` (added 2026-12-09, local only, optional, safe to omit): subject ids that autoplay one after another, in this order; `[]` = off. Pages of a listed subject autoplay even when `autoplayNext` is off; with autoplay on, playback takes turns: when a lesson finishes (or is marked known while playing), the next listed subject's resume point plays, one lesson per subject in turn, wrapping to the first; subjects with nothing left are skipped. With `autoplayNext` on and a non-empty order, finishing a page of an unlisted subject hands over to the first listed subject with something left (2026-12-11). Manual Next stays inside the current subject. When a subject runs out, playback moves on to the next listed subject (known or completed pages skipped). Set on the Study Plan tab (`#/plan`), under Autoplay: the switch and the subject order (moved from Account, 2026-12-10). Every page shows the player and the text together; the Audio/Text/Both toggle was removed 2026-12-09.

## Site API (Cloudflare Pages Functions on batesai.org, D1 binding `DB`)

Auth reuses batesai.org membership: opaque `batesai_session` cookie, `requireUser()` in
`functions/_lib/session.js`.

- Sign in: link to `/api/auth/oauth/google?return_to=/subjectmastery/` — after Google, the
  existing `/membership` callback redirects to `return_to` (validated same-site path) with
  `?signed_in=1`. With no `return_to` the old behaviour is unchanged.
- `GET  /api/subjectmastery/me` → `200 {signedIn:false}` or `{signedIn:true, user:{name, email, avatarUrl}}`.
- `GET  /api/subjectmastery/progress` → `401 {error}` or `200 {progress:{<key>:{status,position,updatedAt}}}`.
- `PUT  /api/subjectmastery/progress` body `{items:[{key,status,position,updatedAt}]}` (≤ 500 items)
  → upsert LWW → `200 {progress:{…full merged map…}}`. Validates key regex, status enum,
  finite position 0–86400, updatedAt ≤ now+5min.
- `DELETE /api/subjectmastery/progress` → wipe this user's progress (reset button).
- Sign out: `POST /api/auth/logout` (existing).

D1 table:
```sql
CREATE TABLE IF NOT EXISTS sm_progress (
  user_id    TEXT    NOT NULL,
  lesson_key TEXT    NOT NULL,
  status     TEXT    NOT NULL CHECK (status IN ('in_progress','completed','known')),
  position   REAL    NOT NULL DEFAULT 0,
  updated_at INTEGER NOT NULL,
  PRIMARY KEY (user_id, lesson_key)
);
```
Account deletion must also delete the user's `sm_progress` rows.

---

# v2 additions (2026-10-02 goal — see docs/GOAL.md). v2 wins over v1 where they differ.

## Nested topic tree
- A module may contain `lessons`, nested `modules` (sub-topics), or both, to any depth. v1 flat files are a valid v2 tree.
- A lesson **key** is the subject id followed by the id path down to the lesson: regex
  `^[a-z0-9-]{1,48}(/[a-z0-9-]{1,48}){2,7}$`. Lesson JSON lives at `dist/data/lessons/<key>.json`;
  audio at `audio/<key>.mp3`; markdown at `content/<subjectId>/lessons/<path after subject>.md`.
- Every node (subject or module/topic) has a **topic key** = its id path (`biology`, `biology/m03-genetics`).
  Each node is selectable as a "subject" on its own: it has its own knowledge bar, resume point and play button.
- **Page = lesson.** At most 10 minutes of audio at 1x (≤ 1,500 words); pilot target is 600–1,000 words. Content starts at entry-level college.

## Levels (added 2026-12-14): upper division and master's
A subject's own top-level modules are the **entry-level college** path. Two optional **level nodes** follow them in
`modules`, each a module that holds its own modules:

| Level | Node id | Title | `level` |
|---|---|---|---|
| Upper division | `m81-upper-division` | Upper Division | `advanced` |
| Master's | `m91-masters-level` | Master's Level | `masters` |

- Lesson keys nest: `economics/m81-upper-division/m02-…/l01-…`; markdown follows the same path under `lessons/`.
- `status: "planned"` on a module hides it, and everything under it, from the built site (pages, search, counts,
  audio). `pipeline/build.py` still validates it, and the writer and narrator still work on it. Flip it to
  `"available"` (or remove `status`) only when every lesson under it is written, reviewed and narrated, the same
  gate as a new subject.
- Publishing a level adds lessons to the subject, so the subject's knowledge percentage drops until they are
  learned. The entry-level modules keep their own bars. No existing id changes.
- Code: `pipeline/levels.py` (walk and audiences), `outline.py --level advanced|masters`, `write_lessons.py`
  (entry level for every subject first, then upper division, then master's; weak models are not used past entry
  level).

## Knowledge
- `knowledge(node)` = (# lessons under node with status `completed` or `known`) ÷ (# lessons under node with `hasText`), shown as an integer % and labelled "<Title> knowledge".
- A sticky bar at the top of every subject/topic/lesson screen shows the bar for the current subject, and for the current topic as a thinner bar when you are inside one. It animates when the value changes.
- Finishing a lesson's audio sets `completed`. **Already Known** at the top of every lesson, and **Mark as known** at the bottom of its text, set `known`. Both count as knowledge, and both advance.
- Autoplay-next defaults to **on**: the player plays page after page continuously.
- Picking a subject or topic opens its first lesson that is neither completed nor known (its resume point), or its first lesson if all are done. You can also start from any lesson.

## Estimated IQ (playful score, labelled as such, never presented as a clinical IQ)
```
T = total minutes of lessons completed or known (lesson.minutes)
B = number of top-level subjects with entry-level knowledge >= 25% (higher levels never lower it)
IQ = 100 + floor( 40 * (1 - exp(-T / 3000)) + 10 * (1 - exp(-B / 5)) )      // 100 = high-school-graduate baseline, max < 150
```
Implemented once as a pure function in `web/js/iq.js`, with unit tests.

## Profile (local `sm.profile.v1`; server `sm_profile`)
`{ displayName, bio (≤ 280), avatar: { kind: "google"|"initials"|"emoji"|"image", value }, accent (hex), banner (retired 2026-12-10: the profile shows no banner and the stored value is ignored; kept so old data still loads),
   featuredSubjects: [topicKey…] (≤ 6), showIq: true, updatedAt }`.
An `image` avatar is a client-resized data URL of at most 64 KB. The whole JSON is at most 96 KB.

## Study Plan (local `sm.plan.v1`; server `sm_plan`)
`{ blocks: [ { id: "<random>", topicKey: "biology" | "biology/m03-genetics" } ], updatedAt }`, at most 200 blocks.
- **One block = one lesson**: the next lesson of that topic that is neither completed nor known *at play time*, skipping lessons already queued earlier in the same run.
- The profile page edits the plan by drag and drop from a subject palette into an ordered list. Blocks can be reordered, removed and duplicated. Consecutive blocks of the same subject are shown grouped, for example "Biology ×3". Pointer and touch drag both work, plus keyboard buttons for accessibility.
- The **Study Plan tab** (`#/plan`) has Play, which plays the blocks in order with continuous autoplay. It shows the current block highlighted and lets you skip a block.

## API additions (same auth as v1)
- `GET /api/subjectmastery/profile` → `{profile|null}`; `PUT` body `{profile}` → LWW on `updatedAt` → `{profile}`.
- `GET /api/subjectmastery/plan` → `{plan|null}`; `PUT` body `{plan}` → LWW → `{plan}`.
- Progress keys accept the v2 key regex.
```sql
CREATE TABLE IF NOT EXISTS sm_profile (user_id TEXT PRIMARY KEY, data TEXT NOT NULL, updated_at INTEGER NOT NULL);
CREATE TABLE IF NOT EXISTS sm_plan    (user_id TEXT PRIMARY KEY, data TEXT NOT NULL, updated_at INTEGER NOT NULL);
```
Account deletion also clears `sm_profile` and `sm_plan`.

## Routes
`#/` catalog · `#/t/<category-slug>` topic group (every subject in one catalog category) · `#/s/<topicKey>` subject/topic tree · `#/l/<lessonKey>` player · `#/plan` Study Plan · `#/profile` profile + plan editor · `#/account` sign-in and data. v3 adds `#/search?q=<text>` library search (see `data/search.json`).

## Topic home page
The catalog screen groups available subjects by their catalog `category` ("topics"), derived from the catalog at runtime and never hardcoded, most subjects first then by category name; one card per topic shows the subjects ready, total pages and minutes, aggregate knowledge (done pages ÷ pages with text across the topic's available subjects), and a Continue/Start/Review button. The button resumes the topic's most recently touched in-progress lesson; with no in-progress lesson it starts at the first unfinished lesson of the first subject in catalog order; when every page in the topic is done it starts at the first lesson (review). `#/t/<category-slug>` (slug = category lowercased, non-alphanumerics to hyphens) lists the topic's subjects with the same subject cards, plus its planned subjects as coming soon.
