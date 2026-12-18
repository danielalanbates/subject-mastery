# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
phonon_worker.py - one long-lived Phonon process that turns text into WAV files.

Phonon 31m (Gradium, Apache-2.0 weights and voices) through the `ptts` runtime (MIT OR
Apache-2.0; a Rust extension, no PyTorch). Run it with the Python of a small venv that has
`ptts` and `numpy` (SM_PHONON_PYTHON; see docs/VOICE.md). tts.py starts exactly one of these
per render and feeds it jobs, so the model is loaded once.

    phonon_worker.py <model> <voice> <device> <quant> <threads> <temperature> <seed> <lang> [<cfg_coef> [<rewrites>]]

  model   hf://gradium/phonon-31m-en[@revision] or a local model folder (ONLY the 31m model:
          the 40m Phonon models are CC BY-NC and must never be used here)
  voice   a catalog voice name, e.g. Hadley
  device  metal | cpu      quant  f32 | q8 (q8 runs on the CPU only)
  lang    en (the runtime's own text clean-up for English)
  rewrites  which of the runtime's word rewrites run: "none" (default here: tts.py's profile-2
          normaliser has already spelled out every number, and the runtime's "abbreviations" rule
          turns "the Sun." into "the Sunday"), "default", or a comma-separated list of rule names

Protocol (stdin/stdout, one JSON object per line), the same as piper_worker.py:
  in : {"out": "/path/file.wav", "segments": [["text", pause_after_seconds], ...], "seed": 7}
  out: {"ok": true, "out": "...", "seconds": 123.4, "segments": [[speech_seconds, words], ...]}
       or {"ok": false, "error": "..."}
"seed" is optional and overrides the start-up seed for that job (a re-render after a failed
audio check uses a new seed). Every segment is synthesized with seed + its index, so one job
is reproducible. The per-segment speech lengths let tts.py spot a clipped or runaway segment.
"""
import json
import os
import sys
import wave

import numpy as np
import ptts


def main():
    model, voice, device, quant = sys.argv[1:5]
    threads = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    temperature = float(sys.argv[6]) if len(sys.argv) > 6 else 0.3
    seed = int(sys.argv[7]) if len(sys.argv) > 7 else 20261129
    lang = sys.argv[8] if len(sys.argv) > 8 else "en"
    cfg = float(sys.argv[9]) if len(sys.argv) > 9 and sys.argv[9] not in ("", "none") else None
    rewrites = sys.argv[10] if len(sys.argv) > 10 else "none"
    if "phonon-40m" in model:
        raise SystemExit("phonon-40m models are CC BY-NC: not allowed for Subject Mastery narration")
    ptts.set_num_threads(threads)
    # Hosts that block Hugging Face's Xet storage (some cloud sandboxes) can't let ptts download.
    # There, fetch the same pinned revisions with huggingface_hub (HF_HUB_DISABLE_XET=1) and point
    # these at the local snapshots. The voices.json settings, and so the freshness hash, stay the same.
    extra = {}
    if os.environ.get("SM_PHONON_LOCAL_MODEL"):
        model = os.environ["SM_PHONON_LOCAL_MODEL"]
    if os.environ.get("SM_PHONON_VOICE_CATALOG"):
        extra["voice_catalog"] = os.environ["SM_PHONON_VOICE_CATALOG"]
    tts = ptts.TTS(model, device=device, quant=quant, voice=voice, temperature=temperature, seed=seed,
                   cfg_coef=cfg, lang=None if lang == "none" else lang, rewrites=rewrites, **extra)
    rate = tts.sample_rate
    tts.synth("Ready.", voice=voice, seed=seed)   # warm up, and fail now if the voice is missing
    sys.stdout.write(json.dumps({"ready": True, "sample_rate": rate, "device": tts.device, "quant": tts.quant}) + "\n")
    sys.stdout.flush()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        try:
            job = json.loads(line)
            base = int(job.get("seed", seed))
            frames = 0
            report = []
            with wave.open(job["out"], "wb") as wf:
                wf.setnchannels(1)
                wf.setsampwidth(2)
                wf.setframerate(rate)
                for i, (text, pause) in enumerate(job["segments"]):
                    pcm = tts.synth(text, voice=voice, seed=base + i)
                    pcm = trim_silence(pcm, rate)
                    data = (np.clip(pcm, -1.0, 1.0) * 32767.0).astype("<i2").tobytes()
                    wf.writeframes(data)
                    frames += len(pcm)
                    report.append([round(len(pcm) / rate, 2), len(text.split())])
                    n = int(rate * float(pause))
                    wf.writeframes(bytes(n * 2))
                    frames += n
            sys.stdout.write(json.dumps({"ok": True, "out": job["out"], "seconds": frames / rate,
                                         "segments": report}) + "\n")
        except Exception as e:  # noqa: BLE001 - report every failure to the parent
            sys.stdout.write(json.dumps({"ok": False, "error": f"{type(e).__name__}: {e}"}) + "\n")
        sys.stdout.flush()


def trim_silence(pcm, rate, floor=0.004, keep=0.06):
    """Drop leading and trailing near-silence so the pauses between segments are ours alone."""
    loud = np.flatnonzero(np.abs(pcm) > floor)
    if not len(loud):
        return pcm
    a = max(0, int(loud[0]) - int(rate * keep))
    b = min(len(pcm), int(loud[-1]) + int(rate * keep))
    return pcm[a:b]


if __name__ == "__main__":
    main()
