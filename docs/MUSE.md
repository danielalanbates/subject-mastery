# Continuing Subject Mastery remotely (Muse and other agents)

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

Everything needed to write, review and test content is in this repository. Narration and publishing were
Mac-only until 2026-12-18; [`CLOUD.md`](CLOUD.md) shows how to narrate in a cloud workspace and what it
needs to upload.

Read first: [`../AGENTS.md`](../AGENTS.md), [`GOAL.md`](GOAL.md), [`CONTRACT.md`](CONTRACT.md),
[`HANDOFF.md`](HANDOFF.md).

## Who can do what

| Task | From a clone, anywhere | Needs Daniel's Mac |
|---|---|---|
| Write missing lessons | Yes | |
| Review and correct lessons | Yes | |
| Outline new subjects or levels | Yes | |
| Change the player (`web/`) and run unit tests | Yes | |
| Narrate new pages (Hadley) | Yes, see CLOUD.md | Or here |
| Re-render old pages (masters are on an external drive) | | Yes |
| Upload audio | If `api.cloudflare.com` is reachable (CLOUD.md) | Yes (Cloudflare login) |
| Open the website PR, go live | Yes | Yes |

## Setup

Python 3.11+ and Node 22+. No pip packages for writing, review or tests.

```sh
git clone https://github.com/danielalanbates/subject-mastery && cd subject-mastery
export SM_BUILD="$PWD/../sm-build"          # logs and caches, outside the repo
tools/verify.sh                             # must end with "verify: OK"
```

Model keys (optional, only for the automated writer): `GEMINI_API_KEY`, `GROQ_API_KEY`,
`OPENROUTER_API_KEY` as environment variables. Free tiers only. Never commit them.

## Find work

```sh
python3 -B pipeline/status.py --missing     # entry-level lessons still unwritten
python3 -B pipeline/status.py               # progress table, including upper-division and master's paths
```

## Write lessons

| Way | How |
|---|---|
| With free model keys | `python3 -B pipeline/write_lessons.py --subject-major <subject> …` |
| By hand (you are the writer) | Write `content/<subject>/lessons/<path>/<lesson>.md` to the rules in CONTRACT "Content source files", `COMMON_RULES` in `pipeline/subjects.py` and the subject's `guidance`. Add `{"draft": "<your model>", "date": "YYYY-MM-DD"}` under the lesson key in `provenance.json` |

Upper-division and master's lessons live under `m81-upper-division/` and `m91-masters-level/`
(CONTRACT, "Levels"). Entry level comes first for every subject.

## Review (required before a subject or level is published)

```sh
python3 -B pipeline/expert_review.py <subject> …                 # Gemini first
python3 -B pipeline/expert_review.py --reviewer agy logic …      # proofs and maths, needs the agy CLI
```

It records `expert_review` per lesson in `provenance.json`. This is a first pass only (see
`EXPERT_REVIEW.md`): a strong model or a person still reads every lesson. A careful read by you counts: fix the
text and write the same record. Call it AI review, never human or expert-human review.

## Hand back

1. Branch, commit, `tools/verify.sh`, open a PR. No GitHub Actions runs (Daniel's rule).
2. Only change `status` to `available` in `catalog.json` or on a level node when the text is complete and
   reviewed; say in the PR that narration is still needed. The Mac publishes after narration.
3. Do not push website data that names recordings which do not exist yet.

## Working next to the Mac writer

The Mac writes into a local mirror and syncs with `pipeline/sync_content.py`. The sync is three-way: a
lesson you fix in the repo is kept, and a file changed on both sides is reported instead of overwritten.
Lessons that already exist are never rewritten by the writer.
