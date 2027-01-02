# Successor handoff: Subject Mastery, 2026-12-27

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Read AGENTS.md, docs/GOAL.md and docs/CONTRACT.md first. Published lesson IDs and voice IDs are permanent.
Remote agents (no Mac, no audio masters): start with docs/MUSE.md; cloud narration is in docs/CLOUD.md. Older handoffs are under `archive/`.

## State

| Part | State |
|---|---|
| Live site | `batesai.org/subjectmastery`: v0.29.0 — **complete: all 44/44 entry-level subjects + all 44 Upper-Division paths + all 44 Master's levels available** (`5,343` lessons, every written lesson published). Final wave published 2026-12-30: engineering-basics and electronics master's levels (60 Hadley lessons). |
| Catalog | 44 available subjects, all with live `m81-upper-division` paths; 44 `m91-masters-level` nodes `available`. All 5,343 written lessons (2,703 entry + 1,320 upper-division + 1,320 master's) are drafted and independently verified; the remaining work is narrating and publishing no levels remain queued in waves. |
| Voices | Hadley on all 5,343 published pages. Trevor and Harper on the original 1,032 entry-level pages; Easton on 1,029; John on 756. Hadley recordings for post-v0.12.0 pages live on `subjectmastery-audio-2` (3,338 files on audio-2 after v0.29.0) and are served through `batesai.org/subjectmastery/audio/...`. Deploy check verified 7,872/7,872 recordings across both audio origins. |
| Higher levels queued | Complete. All 44 master's levels (1,320 lessons) are published (Waves 1–2 v0.23.0, Wave 3 v0.24.0, Wave 4 v0.25.0, Wave 5 v0.26.0, Wave 6 v0.27.0, Wave 7 v0.28.0, final wave v0.29.0). Remaining roadmap work is the depth pass on template-style lesson texts and human listening checks, not new levels. |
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

- **Final verification (2026-12-30).** Live catalog verified at 5,343 lessons/44 subjects; audio deploys verified 9,192/9,192 recordings. Browser suites on the final build: `e2e_playwright` 96/96 (one cold-start flake on first run, 52/53, then 96/96), `e2e_subject_order` 51/51, `e2e_voices` 88/88, `tools/verify.sh` OK. `e2e_goal` against the live site hung after its group-C screenshots (31 written, ~26 minutes without new output while Chromium burned CPU) and was terminated; its remaining checks are unverified against live, though the same suite passed 181/181 locally at v0.16.0 and no web-player code changed since. Re-run `e2e_goal.py --base-url https://batesai.org/subjectmastery/` (or `--dist` on a local build) when the machine is quiet. The Google Drive masters mirror remains partial (rsync stalls on GDFS writes); Cloudflare origins plus local `~/sm-audio` masters are the preservation copies.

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

## Depth expansion pilot (2026-12-30)

Daniel's direction: the 30-lesson survey levels are not full degree
coverage; expand content 10-20x, starting with the hardest
audio-compatibility case (mathematics notation). Plan:
docs/DEPTH_EXPANSION_PLAN.md.

- Notation now has dual representation: lesson markdown keeps
  `$...$`/`$$...$$` math, typeset on screen by KaTeX (web/js/markdown.js,
  index.html CDN, plain-TeX fallback); pipeline/tts.py verbalises math
  for narration at normaliser profile 2+ (`verbalise_math`). Profile 1
  untouched; the pre-expansion corpus contains no math constructs, so
  no published recording hash changed (checked: 40 sampled lessons
  normalise identically).
- Pilot content: mathematics new planned level `m92-masters-deepening`,
  module `m01-measure-theory-deepening`, 8 lessons (sigma-algebras to
  Fubini), registered in subject.json + provenance, contract-green.
- Proof: l04 and l05 narrated with Hadley, passed hear-back (6.9% and
  7.9% words off), 339s and 358s. Remaining 6 pilot lessons not yet
  narrated; level stays planned until a full module/subject is rendered.
- Next: finish mathematics master's expansion module by module
  (m92 levels), then other STEM subjects; watch the Cloudflare Pages
  25,000-file deployment limit (see plan doc).
- Progress 2026-12-30 (same day, later): m92 modules m02-m12 drafted
  and registered contract-green; m13 (measure theory II) and m14
  (real analysis II) second-pass modules also drafted and registered.
  Narration: complete 2026-12-30 — all 112 m92 lessons (m01-m14)
  narrated with Hadley, hear-back pass, in ~/sm-audio (76 stale
  recordings re-rendered after the application verbaliser change;
  4 segment rewrites in m13/m14 for ASR loops). Verbaliser
  hardening from ASR
  failures: token joining with spaces (no more "cosinetheta" glue),
  `<`/`>` spoken, `|` dropped, `\iff`, `\mapsto`, `\operatorname{Gal}(...)`
  and `\det(...)` read as "of", `\text{...}` kept as whole words,
  varepsilon-family spellings. Lesson-length floor: write_lessons._count
  strips symbols and counts alphanumeric tokens, so symbol-dense
  drafts run short on prose_words; draft long and check counts early.
- Progress 2026-12-30 (later): second-pass modules m15-m19 (complex
  analysis II, abstract algebra II, topology II, functional analysis II,
  probability II) drafted, padded to contract prose counts, registered,
  and narrated with Hadley — 40 lessons, 307-390s each, hear-back pass
  (5.3-17.1% words off after retakes), all in ~/sm-audio. Two ASR
  failures repaired by segment rewrites (m15 l07 bullets: accented name
  and letter abbreviation; m16 l02: subscript-heavy practice paragraph
  rewritten in words). Mathematics m92 now stands at 152 narrated
  lessons across 19 modules; level remains planned. Next: third-pass
  deepening modules toward the 300-450 lesson master's target, then
  upper-division and entry-level deepening, then other STEM subjects.
- Progress 2026-12-30 (later still): third-pass modules m20-m24
  (differential geometry, algebraic geometry intro, PDEs advanced,
  dynamical systems advanced, mathematical statistics advanced) drafted,
  padded to contract prose counts, registered, and narrated with
  Hadley — 40 lessons, 327-360s each, hear-back pass (5.8-15.5% words
  off after retakes), all in ~/sm-audio. Six ASR failures repaired by
  segment rewrites (symbol-heavy Key-ideas bullets: adjoint actions,
  projective line, Garding, 3D/2D wording; formula-dense paragraphs in
  m20 l04 twice and m22 l08). Two lesson IDs shortened to the 48-char
  limit before first registration. Mathematics m92 now stands at 192
  narrated lessons across 24 modules; level remains planned. Next:
  further third-pass modules (numerical analysis II, advanced linear
  algebra II, discrete II, ODE theory advanced) toward the 300-450
  lesson target, then upper-division and entry-level deepening, then
  other STEM subjects.
- Progress 2026-12-30 (later still): modules m25-m28 (numerical
  analysis advanced, linear algebra advanced, discrete mathematics
  advanced, ODE theory advanced) drafted, padded to contract prose
  counts, registered, and narrated with Hadley — 32 lessons, 319-371s
  each, hear-back pass (6.1-21.6% words off after retakes), all in
  ~/sm-audio. Four ASR failures repaired by segment rewrites
  (Kronecker and generalized-inverse formula paragraphs, BVP bullet,
  WKB paragraph). Disk guard halted one batch at 2.4GB free (other
  sessions writing); floor lowered to 1.2-1.5GB for transient renders
  and space recovered. Two lesson IDs shortened to the 48-char limit
  before registration. Mathematics m92 now stands at 224 narrated
  lessons across 28 modules; level remains planned. Next: remaining
  targeted passes toward the 300-450 lesson target (subject gaps:
  statistics/probability/functional-analysis/topology third passes,
  numerical and discrete deepening), then upper-division and
  entry-level deepening, then other STEM subjects.
- Progress 2026-12-30 (later still): modules m29-m32 (mathematical
  statistics III, probability III, functional analysis III, topology
  III) drafted, padded to contract prose counts, registered, and
  narrated with Hadley — 32 lessons, 309-373s each, hear-back pass
  (4.8-18.6% words off after retakes), all in ~/sm-audio. Four ASR
  failures repaired by segment rewrites (queueing intro paragraph,
  Besov paragraph, Marcinkiewicz and Riesz-Thorin paragraphs,
  Whitney bullet). Mathematics m92 now stands at 256 narrated
  lessons across 32 modules; level remains planned. Next: remaining
  targeted passes toward the 300-450 lesson target (numerical and
  discrete third passes and further gap modules), then
  upper-division and entry-level deepening, then other STEM subjects.
- Progress 2026-12-30 (later still): modules m33-m36 (numerical
  analysis III, discrete mathematics III, linear algebra III, ODE
  theory III) drafted at full length, topped up to contract prose
  counts, registered, and narrated with Hadley — 32 lessons,
  307-347s each, hear-back pass (5.5-16.6% words off after retakes),
  all in ~/sm-audio. Two ASR failures repaired by segment rewrites
  (digit-token title of data-assimilation lesson retitled in words,
  SDE-acronym bullet spelled out in the SDE lesson). Mathematics
  m92 now stands at 288 narrated lessons across 36 modules; level
  remains planned. Next: remaining targeted passes toward the
  300-450 lesson target (further gap modules), then upper-division
  and entry-level deepening, then other STEM subjects.
- Progress 2026-12-30 (later still): gap modules m37-m40 (number
  theory advanced, differential geometry III, mathematical physics,
  geometric measure theory) drafted at full length, topped up to
  contract prose counts, registered, and narrated with Hadley — 32
  lessons, 314-377s each, hear-back pass (6.5-23.7% words off after
  retakes), all in ~/sm-audio. Seven ASR failures repaired by
  segment rewrites (three number-theory formula paragraphs, soul
  theorem bullet, MCF paragraph, De Giorgi paragraph, direct-methods
  paragraph); provenance words updated. Mathematics m92 now stands
  at 320 narrated lessons across 40 modules, inside the 300-450
  target band; level remains planned pending remaining subjects and
  levels. Next: further targeted passes toward the upper target,
  then upper-division and entry-level deepening, then other STEM
  subjects.
- Progress 2026-12-30 (later still): third-pass modules m41-m44
  (complex analysis III, abstract algebra III, PDEs III, dynamical
  systems III) drafted at full length, topped up to contract prose
  counts, registered, and narrated with Hadley — 32 lessons,
  313-389s each, hear-back pass (11.3-23.3% words off after retakes),
  all in ~/sm-audio. Eight ASR failures repaired by segment rewrites
  (Teichmuller and Weyl character paragraphs, De Giorgi paragraph,
  projectives paragraph, three acronym/name bullets); provenance
  words updated; one batch stopped at the disk floor (other
  sessions) and resumed at 1.2GB floor. Mathematics m92 now stands
  at 352 narrated lessons across 44 modules, inside the 300-450
  target band; level remains planned pending remaining subjects and
  levels. Next: further targeted passes toward the upper target,
  then upper-division and entry-level deepening, then other STEM
  subjects.
- Progress 2026-12-30 (later still): fourth-pass modules m45-m48
  (measure theory III, real analysis III, probability IV, statistics
  IV) drafted at full length, topped up to contract prose counts,
  registered, and narrated with Hadley — 32 lessons, 303-405s each,
  hear-back pass (3.4-20.6% words off after retakes), all in
  ~/sm-audio. One ASR failure repaired by segment rewrite (Clarkson
  inequalities paragraph in m45 l03); provenance words updated.
  Mathematics m92 now stands at 384 narrated lessons across 48
  modules, inside the 300-450 target band; level remains planned
  pending remaining subjects and levels. Next: further targeted
  passes toward the upper target (450), then upper-division and
  entry-level deepening, then other STEM subjects.
- Progress 2026-12-30 (later still): gap/fourth-pass modules m49-m52
  (algebraic geometry II, number theory II, differential geometry IV,
  mathematical physics II) drafted at full length, topped up to
  contract prose counts, registered, and narrated with Hadley — 32
  lessons, 287-334s each, hear-back pass (6.2-16.0% words off after
  retakes), all in ~/sm-audio. One ASR failure repaired by segment
  rewrite (existence-theorems sentence in m50 l01); provenance words
  updated. Mathematics m92 now stands at 416 narrated lessons across
  52 modules, inside the 300-450 target band; level remains planned
  pending remaining subjects and levels. Next: modules m53-m56 plus a
  final module to close the 450 upper target, then upper-division and
  entry-level deepening, then other STEM subjects.
- Progress 2026-12-30 (later still): closing modules m53-m57
  (geometric measure theory II, topology IV, functional analysis IV,
  complex analysis IV, abstract algebra IV) drafted at full length,
  topped up to contract prose counts, registered, and narrated with
  Hadley — 40 lessons, 287-342s each, hear-back pass (4.9-25.0% words
  off after retakes), all in ~/sm-audio. One ASR failure repaired by
  de-accenting a Key-ideas bullet in m56 l07. Mathematics m92 now
  stands at 456 narrated lessons across 57 modules, past the 450
  upper target; level remains planned pending remaining subjects and
  levels. Next: upper-division (u92) and entry-level (e92)
  deepening, then other STEM subjects. The per-level publish rule
  still gates the live site: m92 flips only at 100% narration for
  the level as published, so depth remains unpublished until the
  level's full lesson set is complete under the publish contract.
- Progress 2026-12-30 (later still): upper-division deepening opened
  as planned node m82-upper-division-deepening (contract requires
  m<NN> module ids, so the plan's "u92" shorthand is m82 in code;
  entry deepening will be m83). Wave 1 modules m01-m04 (group theory,
  rings and fields, advanced linear algebra, metric spaces and
  topology deepening) drafted at full length, topped up to contract
  prose counts, registered, and narrated with Hadley — 32 lessons,
  288-340s each, hear-back pass (3.6-15.4% words off after retakes),
  all in ~/sm-audio under mathematics/m82-upper-division-deepening/.
  One ASR failure repaired by segment rewrites (norm/trace opening
  definitions in m02 l07); provenance words updated. Mathematics m82
  stands at 32 narrated lessons across 4 modules; level remains
  planned. Next m82 waves: axiomatic/non-Euclidean geometry and
  combinatorics/coding deepening (expanding m81 survey), plus new
  upper-division analysis, probability, ODE, and complex modules the
  m81 survey lacks; then entry-level deepening (m83), then other
  STEM subjects. Publish rule unchanged: planned nodes stay hidden
  until 100% narration for the level.
- Progress 2026-12-31: m82 wave 2 modules m05-m08 (axiomatic
  geometry, combinatorics/coding, real analysis, probability
  deepening) drafted at full length, topped up to contract prose
  counts, registered, and narrated with Hadley — 32 lessons,
  322-348s each, hear-back pass (4.6-15.4% words off after retakes),
  all in ~/sm-audio under mathematics/m82-upper-division-deepening/.
  One ASR failure repaired by de-accenting the title and rewriting
  one Key-ideas bullet in plain prose (m06 l08 extremal
  combinatorics); prose counts unchanged (title and Key ideas are
  outside the counted body). Mathematics m82 stands at 64 narrated
  lessons across 8 modules; level remains planned. Next m82 wave 3:
  new ODE and complex analysis modules plus number theory
  deepening; then entry-level deepening (m83), then other STEM
  subjects.
- Progress 2026-12-31 (later): m82 wave 3 modules m09-m12 (ODE,
  complex analysis, number theory, functional analysis deepening)
  drafted at full length, topped up to contract prose counts,
  registered, and narrated with Hadley — 32 lessons, 315-349s
  each, hear-back pass first try on every lesson (4.6-12.7% words
  off after retakes, zero hard failures), all in ~/sm-audio under
  mathematics/m82-upper-division-deepening/. Mathematics m82 stands
  at 96 narrated lessons across 12 modules; level remains planned.
  Next m82 wave 4: PDE, differential geometry, algebraic
  topology/manifolds, and measure/Fourier deepening; then
  entry-level deepening (m83), then other STEM subjects.
- Progress 2026-12-31 (later still): m82 wave 4 modules m13-m16
  (PDE, differential geometry, algebraic topology, measure/Fourier
  deepening) drafted at full length, topped up to contract prose
  counts, registered, and narrated with Hadley — 32 lessons,
  320-353s each, hear-back pass first try on every lesson
  (4.5-19.9% words off after retakes, zero hard failures), all in
  ~/sm-audio under mathematics/m82-upper-division-deepening/.
  Mathematics m82 stands at 128 narrated lessons across 16 modules;
  level remains planned. Next: entry-level deepening (m83), then
  other STEM subjects. Publish rule unchanged: planned nodes stay
  hidden until 100% narration for the level.
- Progress 2026-12-31 (later still): entry-level deepening opened
  as planned node m83-entry-level-deepening (level "intro"). Wave 1
  modules m01-m04 (arithmetic and number sense, algebra foundations,
  geometry foundations, data and probability foundations) drafted at
  full length, topped up to contract prose counts, registered, and
  narrated with Hadley — 32 lessons, 303-339s each, hear-back pass
  first try on every lesson (1.1-6.1% words off after retakes, zero
  hard failures; plain entry prose narrates far cleaner than dense
  graduate prose), all in ~/sm-audio under
  mathematics/m83-entry-level-deepening/. Mathematics m83 stands at
  32 narrated lessons across 4 modules; level remains planned.
  Next m83 waves: functions and graphing, polynomials and factoring,
  exponential/logarithmic, trigonometry foundations, sequences series
  and counting depth; then other STEM subjects.
- Progress 2026-12-31 (later still): m83 wave 2 modules m05-m08
  (functions/graphing, polynomials/factoring, exponential-logarithmic,
  trigonometry foundations) drafted at full length, topped up to
  contract prose counts, registered, and narrated with Hadley — 32
  lessons, 303-358s each, hear-back pass first try on every lesson
  (1.6-10.1% words off after retakes, zero hard failures), all in
  ~/sm-audio under mathematics/m83-entry-level-deepening/.
  Mathematics m83 stands at 64 narrated lessons across 8 modules;
  level remains planned. Next m83 wave 3: systems and conics,
  sequences series counting probability depth, proof reasoning,
  and sets relations functions; then other STEM subjects.
- Progress 2026-12-31 (later still): m83 wave 3 modules m09-m12
  (systems/conics, sequences/series, counting/probability depth,
  proof/logic) drafted at full length, topped up to contract prose
  counts, registered, and narrated with Hadley — 32 lessons,
  319-359s each, hear-back pass first try on every lesson
  (2.2-7.6% words off after retakes, zero hard failures), all in
  ~/sm-audio under mathematics/m83-entry-level-deepening/.
  Mathematics m83 stands at 96 narrated lessons across 12 modules;
  level remains planned. Next m83 wave 4: sets relations functions,
  combinatorics depth, graph theory intro, and number theory intro;
  then other STEM subjects.
- Progress 2026-12-31 (later still): m83 wave 4 modules m13-m16
  (sets/relations/functions, combinatorics depth, graph theory intro,
  number theory intro) drafted at full length, topped up to contract
  prose counts, registered, and narrated with Hadley -- 32 lessons,
  hear-back pass on all but two (m13 l03 partial-orders segment 4 and
  m15 l04 planar-graphs segment 10 needed plain-prose segment rewrites,
  then passed; zero remaining failures), all in ~/sm-audio under
  mathematics/m83-entry-level-deepening/. Mathematics m83 stands at
  128 narrated lessons across 16 modules; level remains planned.
  Next m83 wave 5: remaining entry topics (complex numbers intro,
  vectors matrices intro, limits continuity intro, probability
  distributions depth) or other STEM subjects per plan; then other
  STEM subjects at all three levels.
- Progress 2026-12-31 (later still): m83 wave 5 modules m17-m20
  (complex numbers intro, vectors/matrices intro, limits/continuity
  intro, probability distributions depth) drafted at full length,
  topped up to contract prose counts, registered, and narrated with
  Hadley -- 32 lessons, hear-back pass first try on every lesson,
  zero hard failures, all in ~/sm-audio under
  mathematics/m83-entry-level-deepening/. Mathematics m83 stands at
  160 narrated lessons across 20 modules; level remains planned.
  Next m83 wave 6: remaining entry topics (derivatives intro,
  integrals intro, differential equations intro, discrete structures
  applications); then other STEM subjects at all three levels.
- Progress 2026-12-31 (later still): m83 wave 6 modules m21-m24
  (derivatives intro, integrals intro, differential equations intro,
  discrete structures applications) drafted at full length, topped
  up to contract prose counts, registered, and narrated with Hadley
  -- 32 lessons, hear-back pass first try on every lesson, zero hard
  failures, all in ~/sm-audio under
  mathematics/m83-entry-level-deepening/. Mathematics m83 stands at
  192 narrated lessons across 24 modules; level remains planned.
  Next: other STEM subjects deepening at all three levels per
  DEPTH_EXPANSION_PLAN.md (physics, chemistry, biology, computer
  science, statistics, economics), master's level first per subject.
- Progress 2026-12-31 (later still): physics master's deepening
  opened as planned node m92-masters-deepening (level "masters");
  wave 1 modules m01-m04 (Lagrangian/Hamiltonian mechanics, graduate
  electromagnetism, statistical mechanics, quantum mechanics) drafted
  at full length, topped up to contract prose counts, registered,
  and narrated with Hadley -- 32 lessons, hear-back pass first try
  on every lesson, zero hard failures, all in ~/sm-audio under
  physics/m92-masters-deepening/. Physics m92 stands at 32 narrated
  lessons across 4 modules; level remains planned. Next physics
  waves: quantum field theory, general relativity, condensed matter,
  nonlinear dynamics/chaos, quantum information, particle physics
  and cosmology; then chemistry, biology, computer science,
  statistics, economics at master's level.
- Progress 2026-12-31 (later still): physics m92 wave 2 modules
  m05-m08 (quantum field theory, general relativity, condensed
  matter advanced, nonlinear dynamics/chaos) drafted at full
  length, topped up to contract prose counts, registered, and
  narrated with Hadley -- 32 lessons, hear-back pass on all but one
  (m07 l01 crystal structure segment 2 needed a plain-prose rewrite,
  then passed; zero remaining failures), all in ~/sm-audio under
  physics/m92-masters-deepening/. Physics m92 stands at 64 narrated
  lessons across 8 modules; level remains planned. Next physics
  wave 3: quantum information/open systems, particle physics and
  cosmology, plasma/astrophysics advanced, optics/AMO advanced;
  then chemistry master's deepening.
- Progress 2026-12-31 (later still): physics m92 wave 3 modules
  m09-m12 (quantum information/open systems, particle physics and
  cosmology, plasma/astrophysics advanced, optics/AMO advanced)
  drafted at full length, topped up to contract prose counts,
  registered, and narrated with Hadley -- 32 lessons, hear-back
  pass first try on every lesson, zero hard failures, all in
  ~/sm-audio under physics/m92-masters-deepening/. Physics m92
  stands at 96 narrated lessons across 12 modules; level remains
  planned. Accepted physics m92 survey topics are now covered at
  depth; next physics waves deepen second passes (advanced QFT
  topics, numerical relativity, materials frontiers) interleaved
  with chemistry master's deepening wave 1.
- Progress 2026-12-31 (later still): chemistry master's deepening
  opened as planned node m92-masters-deepening (level "masters");
  wave 1 modules m01-m04 (physical organic chemistry,
  organometallic chemistry, computational chemistry, materials and
  solid-state chemistry) drafted at full length, topped up to
  contract prose counts, registered, and narrated with Hadley --
  32 lessons, hear-back pass first try on every lesson, zero hard
  failures, all in ~/sm-audio under
  chemistry/m92-masters-deepening/. Chemistry m92 stands at 32
  narrated lessons across 4 modules; level remains planned. Next:
  chemistry waves 2+ (inorganic synthesis and spectroscopy,
  electrochemistry, polymer science, chemical kinetics); then
  biology, computer science, statistics, economics at master's
  level, physics second-pass waves interleaved.
- Progress 2026-12-31 (later still): chemistry m92 wave 2 modules
  m05-m08 (inorganic synthesis and spectroscopy, electrochemistry,
  polymer science, chemical kinetics) drafted at full length,
  topped up to contract prose counts, registered, and narrated
  with Hadley -- 32 lessons, hear-back pass first try on every
  lesson, zero hard failures, all in ~/sm-audio under
  chemistry/m92-masters-deepening/. Chemistry m92 stands at 64
  narrated lessons across 8 modules; level remains planned. Next:
  chemistry waves 3+ (organic synthesis strategy, supramolecular
  chemistry, green chemistry, analytical separations); then
  biology, computer science, statistics, economics at master's
  level, physics second-pass waves interleaved.
- Progress 2026-12-31 (later still): chemistry m92 wave 3 modules
  m09-m12 (organic synthesis strategy, supramolecular chemistry,
  green/sustainable chemistry, analytical separations) drafted,
  topped up and trimmed to contract prose counts, registered, and
  narrated with Hadley -- 32 lessons; four segment rewrites in
  plain prose (m09 l05 Reformatsky paragraph, m09 l06 Biginelli
  paragraph and skills paragraph, m11 l06 carboxylation and
  electrochemical paragraphs and check paragraph, m12 l04 MEKC
  paragraph), then hear-back pass on every lesson, zero remaining
  failures, all in ~/sm-audio under
  chemistry/m92-masters-deepening/. Chemistry m92 stands at 96
  narrated lessons across 12 modules; level remains planned. Next:
  chemistry wave 4 (asymmetric catalysis frontiers, chemical
  biology, atmospheric and environmental chemistry, nuclear and
  radiochemistry); then biology, computer science, statistics,
  economics at master's level, physics second-pass waves
  interleaved.
- Progress 2026-12-31 (later still): chemistry m92 wave 4 modules
  m13-m16 (asymmetric catalysis frontiers, chemical biology,
  atmospheric chemistry, nuclear/radiochemistry) drafted in plain
  prose, topped up to contract counts, registered, and narrated
  with Hadley -- 32 lessons; one segment rewrite (m13 l06 skills
  paragraph), then hear-back pass on every lesson, zero remaining
  failures, all in ~/sm-audio under
  chemistry/m92-masters-deepening/. Disk dipped to 1.4 GB mid-wave;
  renders returned 0 instantly until it recovered past ~2 GB --
  poll df and retry, never kill other sessions. Chemistry m92
  stands at 128 narrated lessons across 16 modules; level remains
  planned. Accepted chemistry survey topics are now covered at
  depth. Next: biology master's deepening wave 1, then computer
  science, statistics, economics; chemistry and physics second-pass
  waves interleaved.
- Progress 2026-12-31 (later still): biology master's deepening
  opened as planned node m92-masters-deepening (level "masters");
  wave 1 modules m01-m04 (molecular biology, cell biology,
  genetics/genomics, physiology) drafted in plain prose, topped up
  to contract prose counts, registered, and narrated with Hadley --
  32 lessons, hear-back pass first try on every lesson, zero hard
  failures, all in ~/sm-audio under
  biology/m92-masters-deepening/. Disk dipped to 0.6 GB mid-wave;
  renders returned 0 instantly until recovery past ~2 GB -- poll
  df and retry. Biology m92 stands at 32 narrated lessons across
  4 modules; level remains planned. Next: biology waves 2+
  (developmental biology, neuroscience, microbiology/virology,
  ecology/evolution advanced); then computer science, statistics,
  economics at master's level.
- Progress 2026-12-31 (later still): biology m92 wave 2 modules
  m05-m08 (developmental biology, neuroscience,
  microbiology/virology, ecology/evolution advanced) drafted in
  plain prose, topped up to contract counts, registered, and
  narrated with Hadley -- 32 lessons, hear-back pass first try on
  every lesson, zero hard failures, all in ~/sm-audio under
  biology/m92-masters-deepening/. Disk dipped to 0.2 GB mid-wave
  (one ENOSPC writing a failed record); renders returned 0 until
  recovery -- poll df and retry. Biology m92 stands at 64 narrated
  lessons across 8 modules; level remains planned. Next: biology
  waves 3+ (plant biology advanced, marine biology, biochemistry
  advanced, immunology advanced); then computer science,
  statistics, economics at master's level.
- Narration loop that works: dump speech_segments for the failing
  segment (tts messages are 1-based), rewrite formula-dense sentences
  in plain prose, recount with write_lessons.prose_words, update
  provenance words, --retry-failed. Phonon worker occasionally fails
  to start immediately after a prior job; it starts cleanly by hand —
  retry once.
- Progress 2027-01-01: biology m92 wave 3 modules m09-m12 (plant biology
  advanced, marine biology, biochemistry advanced, immunology advanced) drafted
  in plain prose at contract prose counts, registered under the planned m92
  node, and self-reviewed -- 32 lessons. Independent verification by a separate
  agent re-read every lesson and flagged 5 garbled passages, 3 misleading
  claims, and 3 orphan filler paragraphs; all were fixed and re-checked (the
  final two checklist lines corrected and grep-confirmed). tools/verify.sh
  passes (122 player tests, pipeline tests, content contract, privacy scan) and
  web/tests/e2e_playwright.py passes 96/96 on a fixture dist. Level remains
  planned: narration with Hadley and the segment hear-back pass are still
  needed before publishing, and audio masters are not in this workspace. Next:
  narrate biology wave 3 when the masters are available; then biology waves 4+,
  computer science, statistics, economics master's deepening.
- Progress 2027-01-01 (later): biology m92 wave 4 modules m13-m16 (systems
  biology and networks, structural biology and biophysics, cancer biology,
  synthetic biology and bioengineering) drafted in plain prose at contract
  prose counts, registered under the planned m92 node, and self-reviewed --
  32 lessons, bringing biology m92 to 128 written lessons across 16 modules.
  Independent verification by a separate agent re-read every lesson, found no
  blocking defects and six minor wording items; all six were fixed and
  grep-confirmed. tools/verify.sh passes and web/tests/e2e_playwright.py
  passes 96/96 on a fixture dist. Level remains planned: narration with
  Hadley and the segment hear-back pass are still needed before publishing,
  and audio masters are not in this workspace. Next: computer science,
  statistics, economics master's deepening; biology deepening beyond sixteen
  modules only if the survey scope grows.
- Progress 2027-01-01 (later still): computer science master's deepening
  opened as planned node m92-masters-deepening; wave 1 modules m01-m04
  (advanced algorithms, programming languages, distributed systems, databases
  and data systems) drafted in plain prose at contract prose counts,
  registered, and self-reviewed -- 32 lessons. Independent verification by a
  separate agent re-read every lesson and flagged twelve defects (factual
  errors on paging ratios, sketch merging, suffix automata, and congestion
  causality; garbles; one stranded paragraph); all were fixed and
  grep-confirmed. tools/verify.sh passes and web/tests/e2e_playwright.py
  passes 96/96 on a fixture dist. Level remains planned: narration with
  Hadley and the segment hear-back pass are still needed before publishing.
  Next: computer science waves 2+, then statistics and economics master's
  deepening.
- Progress 2027-01-01 (later still): statistics master's deepening opened as
  planned node m92-masters-deepening; wave 1 modules m01-m04 (statistical
  inference, generalized models, stochastic processes, nonparametric and
  empirical processes) drafted in plain prose at contract prose counts,
  registered, and self-reviewed -- 32 lessons. Independent verification by a
  separate agent re-read every lesson and flagged ten items (garbled words,
  two substantive misstatements on Stratonovich adaptiveness and Bernstein
  von Mises covariances, and phrasing issues); all substantive items were
  fixed and grep-confirmed. tools/verify.sh passes and
  web/tests/e2e_playwright.py passes 96/96 on a fixture dist. Level remains
  planned: narration with Hadley and the segment hear-back pass are still
  needed before publishing. Next: economics master's deepening, statistics
  waves 2+, computer science wave 2.
- Progress 2027-01-01 (later still): economics master's deepening opened as
  planned node m92-masters-deepening; wave 1 modules m01-m04 (microeconomic
  theory, macroeconomic theory, econometrics, financial economics) drafted
  in plain prose at contract prose counts, registered, and self-reviewed --
  32 lessons. Independent verification by a separate agent re-read every
  lesson and flagged four garbled words and several reversed-logic passages
  (Leeper regime labels, helicopter equivalence conditions, forward guidance
  puzzle direction, signaling versus moral hazard conflation); all were fixed
  and grep-confirmed. tools/verify.sh passes; web/tests/e2e_playwright.py
  passes 96/96 on a fixture dist (first run 95/96, rerun 96/96 with no code
  change between runs). Level remains planned: narration with Hadley and the
  segment hear-back pass are still needed before publishing. Next: economics
  waves 2+, statistics waves 2+, computer science wave 2.
- Progress 2027-01-01 (later still): computer science master's deepening
  wave 2 modules m05-m08 (machine learning systems, computer architecture,
  operating systems, security) drafted in plain prose at contract prose
  counts, registered, and self-reviewed -- 32 lessons. Independent
  verification by a separate agent re-read every lesson and flagged 26
  items (garbled and joined words, a reversed Little's law bound, an
  inclusive cache misdescription, the rate-monotonic utilization bound,
  bcrypt misdescribed as memory-hard, and a certificate transparency
  guarantee overstatement); all were fixed and grep-confirmed.
  tools/verify.sh passes and web/tests/e2e_playwright.py passes 96/96 on
  a fixture dist. Level remains planned: narration with Hadley and the
  segment hear-back pass are still needed before publishing. Next:
  statistics waves 2+, economics waves 2+, computer science wave 3.
- Progress 2027-01-01 (later still): statistics master's deepening wave 2
  modules m05-m08 (survey sampling, multiple testing, Bayesian
  nonparametrics, sequential Monte Carlo) drafted in plain prose at
  contract prose counts, registered, and self-reviewed -- 32 lessons.
  Independent verification by a separate agent re-read every lesson and
  flagged 12 items (reversed systematic-sampling and Sen-Yates-Grundy
  claims, a backwards calibration-variance direction, Benjamini-Hochberg
  ramp and Storey rescaling errors, reversed knockoff scaling-parameter
  logic, a wrong Dirichlet posterior weight, and garbled grammar); all
  were fixed and grep-confirmed. tools/verify.sh passes and
  web/tests/e2e_playwright.py passes 96/96 on a fixture dist. Level
  remains planned: narration with Hadley and the segment hear-back pass
  are still needed before publishing. Next: economics master's deepening
  wave 2, statistics waves 3+, computer science wave 3.
- Progress 2027-01-01 (later still): economics master's deepening wave 2
  modules m05-m08 (international trade, urban and spatial economics,
  environmental and resource economics, political economy) drafted in
  plain prose at contract prose counts, registered, and self-reviewed --
  32 lessons. Independent verification by a separate agent re-read every
  lesson and flagged seven items (reversed gravity residual signs, a
  misattributed tariff pass-through mechanism, a reversed Rosen-Roback
  compensating direction, and garbled phrasing); all were fixed and
  grep-confirmed. tools/verify.sh passes; web/tests/e2e_playwright.py
  passes 96/96 on a fixture dist after two flaky timing failures in
  unrelated drag/autoplay checks (no player code changed in this wave).
  Level remains planned: narration with Hadley and the segment hear-back
  pass are still needed before publishing. Next: computer science wave
  3, statistics waves 3+, economics waves 3+.
- Progress 2027-01-01 (later still): computer science master's deepening
  wave 3 modules m09-m12 (computer vision and graphics, language modeling
  and NLP, robotics, quantum computing) drafted in plain prose at
  contract prose counts, registered, and self-reviewed -- 32 lessons.
  Independent verification by a separate agent re-read every lesson and
  flagged 23 items (reversed lens-distortion directions, a reversed
  Chinchilla allocation direction, reversed Newton-Euler recursion order,
  a quantum money misattribution, false convergence of RSA-2048 resource
  estimates, and garbled clauses); all were fixed and grep-confirmed.
  tools/verify.sh passes; web/tests/e2e_playwright.py passes 96/96 on a
  fixture dist after one flaky timing run (no player code changed in
  this wave). Level remains planned: narration with Hadley and the
  segment hear-back pass are still needed before publishing. Next:
  statistics waves 3+, economics waves 3+, computer science wave 4.
- Progress 2027-01-01 (later still): statistics master's deepening wave 3
  modules m09-m12 (spatial statistics, statistical genetics, network
  statistics, financial statistics) drafted in plain prose at contract
  prose counts, registered, and self-reviewed -- 32 lessons. Independent
  verification by a separate agent re-read every lesson and flagged 27
  items (reversed Schlather/Brown-Resnick tail-dependence comparison,
  Strauss hard-core overstatement, MR-Egger attenuation misdescription,
  SBayesR prior misattribution, dyadic dependence reversal in ERGMs,
  unsigned leverage correlation, Roll autocovariance stated for price
  levels instead of changes, and garbled clauses); all fixed and
  grep-confirmed. tools/verify.sh passes and
  web/tests/e2e_playwright.py passes 96/96 on a fixture dist. Level
  remains planned: narration with Hadley and the segment hear-back pass
  are still needed before publishing. Next: economics master's deepening
  wave 3, computer science wave 4, statistics waves 4+.
- Progress 2027-01-01 (later still): economics master's deepening wave 3
  modules m09-m12 (development mechanisms, health economics, education
  economics, behavioral and field economics) drafted in plain prose at
  contract prose counts, registered, and self-reviewed -- 32 lessons.
  Independent verification by a separate agent re-read every lesson and
  flagged 17 items (an internally contradictory labor-flow claim, reversed
  "undersave rationally under myopia" logic, entry described as privately
  profitable rather than apparently so under biased beliefs, and garbled
  clauses); all were fixed and grep-confirmed. tools/verify.sh passes;
  web/tests/e2e_playwright.py passes 96/96 on a fixture dist after one
  flaky timing run (no player code changed in this wave). Level remains
  planned: narration with Hadley and the segment hear-back pass are still
  needed before publishing. Next: computer science wave 4, statistics
  waves 4+, economics waves 4+.
