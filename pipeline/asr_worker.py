# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
asr_worker.py - one long-lived speech-recognition process that hears recordings back.

Runs faster-whisper (MIT; OpenAI Whisper weights, MIT) on the CPU, entirely on this machine:
no audio leaves it. Run it with a Python that has `faster-whisper` (SM_ASR_PYTHON; see
docs/VOICE.md). tts.py starts one beside the narration engine, so a page is checked on the
CPU while the next one is being synthesized.

    asr_worker.py <model> <threads>        e.g. base.en 4

Protocol (stdin/stdout, one JSON object per line):
  in : {"id": 7, "wav": "/path/file.wav", "spans": [[start_seconds, end_seconds], ...]}
  out: {"id": 7, "ok": true, "texts": ["what was heard in span 0", ...], "seconds": 3.2}
       or {"id": 7, "ok": false, "error": "..."}
Each span (one script segment, normally under a minute) is transcribed on its own, which keeps
Whisper's long-file drift out of it and pins a problem to one segment.
"""
import json
import sys
import time
import wave

import numpy as np
from faster_whisper import WhisperModel


def read_span(wf, rate, start, end):
    wf.setpos(max(0, int(start * rate)))
    n = max(0, int((end - start) * rate))
    pcm = np.frombuffer(wf.readframes(n), dtype="<i2").astype(np.float32) / 32768.0
    if rate != 16000:   # Whisper wants 16 kHz; linear resampling is plenty for recognition
        idx = np.arange(0, len(pcm), rate / 16000.0)
        pcm = np.interp(idx, np.arange(len(pcm)), pcm).astype(np.float32) if len(pcm) else pcm
    return pcm


def main():
    name = sys.argv[1] if len(sys.argv) > 1 else "base.en"
    threads = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    model = WhisperModel(name, device="cpu", compute_type="int8", cpu_threads=threads)
    sys.stdout.write(json.dumps({"ready": True, "model": name}) + "\n")
    sys.stdout.flush()
    for line in sys.stdin:
        line = line.strip()
        if not line:
            continue
        job = {}
        try:
            job = json.loads(line)
            t0 = time.time()
            texts = []
            with wave.open(job["wav"], "rb") as wf:
                rate = wf.getframerate()
                for start, end in job["spans"]:
                    pcm = read_span(wf, rate, float(start), float(end))
                    if len(pcm) < 1600:
                        texts.append("")
                        continue
                    # Timestamps stay on: a span can run past Whisper's 30-second window, and it is the
                    # timestamps that move the window on from the last words heard. Without them a
                    # window that stops early (at a quotation, say) loses everything up to the next
                    # 30-second mark, which reads as a skip the voice never made (seen 2026-11-29).
                    segs, _info = model.transcribe(pcm, language="en", beam_size=1, vad_filter=False,
                                                   condition_on_previous_text=False, temperature=0.0)
                    texts.append(" ".join(s.text.strip() for s in segs))
            sys.stdout.write(json.dumps({"id": job.get("id"), "ok": True, "texts": texts,
                                         "seconds": round(time.time() - t0, 1)}) + "\n")
        except Exception as e:  # noqa: BLE001 - report every failure to the parent
            sys.stdout.write(json.dumps({"id": job.get("id"), "ok": False, "error": f"{type(e).__name__}: {e}"}) + "\n")
        sys.stdout.flush()


if __name__ == "__main__":
    main()
