# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""A stand-in narration engine for test_tts.py: speaks the worker protocol (see piper_worker.py),
writes half a second of silence per segment, and leaves the job beside the WAV so the test's
fake listener can decide what was "heard" from the seed and the text."""
import json
import sys
import wave

RATE = 8000
sys.stdout.write(json.dumps({"ready": True, "sample_rate": RATE}) + "\n")
sys.stdout.flush()
for line in sys.stdin:
    line = line.strip()
    if not line:
        continue
    job = json.loads(line)
    with wave.open(job["out"], "wb") as wf:
        wf.setnchannels(1)
        wf.setsampwidth(2)
        wf.setframerate(RATE)
        for _text, pause in job["segments"]:
            wf.writeframes(bytes(int(RATE * (0.5 + float(pause))) * 2))
    with open(job["out"] + ".job.json", "w") as f:
        json.dump(job, f)
    seconds = sum(0.5 + float(p) for _t, p in job["segments"])
    sys.stdout.write(json.dumps({"ok": True, "out": job["out"], "seconds": seconds,
                                 "segments": [[0.5, len(t.split())] for t, _p in job["segments"]]}) + "\n")
    sys.stdout.flush()
