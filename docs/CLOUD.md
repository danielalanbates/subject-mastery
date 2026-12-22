# Building Subject Mastery in a cloud workspace

Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
help@batesai.org · https://batesai.org

First used 2026-12-18 for v0.13.0. Everything here runs on a Linux container with no Mac, no external drive
and no audio masters. Read [`MUSE.md`](MUSE.md) and [`HANDOFF.md`](HANDOFF.md) first.

## What works where

| Step | Cloud workspace | Notes |
|---|---|---|
| Write, review, correct lessons | Yes | Same as MUSE.md |
| `tools/verify.sh` | Yes | Node 22 prints TAP summary lines; verify.sh reads both forms |
| Narrate with Phonon (Hadley) | Yes, CPU | About 60 to 90 s per lesson, so about 75 min per subject. One subject at a time |
| Listening check (faster-whisper `base.en`, `small.en`) | Yes | Downloaded once into the Hugging Face cache |
| Browser suites (`web/tests/e2e_*.py`) | Only if `cdn.playwright.dev` is reachable | Chromium download is otherwise refused |
| Upload audio to Cloudflare Pages | Only if `api.cloudflare.com` is reachable | Needs a token with Pages Edit; never commit it |
| Website PR and go live | Yes, through GitHub | Cloudflare Pages builds the website repo on merge |

## Setup

```sh
python3 -m venv ~/smvenv
~/smvenv/bin/pip install ptts==0.8.0 numpy faster-whisper playwright
export HF_HUB_DISABLE_XET=1                  # some hosts refuse Hugging Face's Xet storage
~/smvenv/bin/python - <<'PY'
from huggingface_hub import snapshot_download
snapshot_download("gradium/phonon-31m-en", revision="92741c5b07d085ff840e26fea8ce43110b87852f")
snapshot_download("gradium/phonon-voices", revision="da6c9ec0d47be8df5c87c730a3aa97187f3229c3")
PY
```

`ptts`'s own downloader ignores `HF_HUB_DISABLE_XET`, so point the worker at the snapshots:

| Variable | Value |
|---|---|
| `SM_BUILD` | A build folder outside the repo |
| `SM_CONTENT_DIR` | `<repo>/content` |
| `SM_PHONON_PYTHON`, `SM_ASR_PYTHON` | `~/smvenv/bin/python` |
| `SM_PHONON_DEVICE` | `cpu` |
| `SM_PHONON_LOCAL_MODEL` | The `phonon-31m-en` snapshot folder in the HF cache |
| `SM_PHONON_VOICE_CATALOG` | The `phonon-voices` snapshot folder in the HF cache |

The two `SM_PHONON_*` paths only change where the files are read from. Model, revision, settings and the
freshness hash stay the same, so a cloud recording is interchangeable with a Mac one.

Narrate in the background and read the log:

```sh
nohup ~/smvenv/bin/python -B pipeline/tts.py --voice hadley <subject> > "$SM_BUILD/narrate-<subject>.log" 2>&1 &
```

## Audio hosting: second Pages project

`tools/deploy_audio.sh` uploads a full snapshot to the Pages project `subjectmastery-audio`, and every
direct-upload deploy replaces the whole snapshot. A cloud workspace does not hold the 5,896 published
recordings, so uploading only the new ones there would remove the rest.

Plan for audio made in the cloud:

1. Upload only the new recordings to a second Pages project (for example `subjectmastery-audio-2`), with
   the same `<voice>/<subject>/...` layout.
2. In the website repo, `functions/subjectmastery/audio/[[path]].js` tries the first project and, on a 404,
   the second.
3. When the Mac next deploys a full snapshot that includes these recordings, the fallback can stay; it is
   only reached on a miss.

## Hosts this needed

| Host | Why |
|---|---|
| `huggingface.co` | Model and voice snapshots, listener models |
| `pypi.org`, `files.pythonhosted.org` | The venv packages |
| `cdn.playwright.dev` | Chromium for the browser suites |
| `api.cloudflare.com` | Audio upload |

## Pathways if a host stays blocked

- **No `api.cloudflare.com`:** push the new recordings to a private Hugging Face dataset or Drive, and run
  the upload from the Mac (`tools/deploy_audio.sh` after copying them into the masters).
- **No `cdn.playwright.dev`:** run the browser suites on the Mac before the release is tagged. Releases must
  stay bug free, so do not tag without them.
