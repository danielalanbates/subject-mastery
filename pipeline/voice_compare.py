#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
voice_compare.py - measure narration voices on real lessons, with the production code path.

    python3 voice_compare.py --out <dir> --voices hadley,preston,john <lesson key> [<lesson key> ...]
    python3 voice_compare.py --out <dir> --report          # print the markdown table from saved results
    python3 voice_compare.py --out <dir> --mos             # add predicted naturalness (UTMOS) to saved results

Voices are ids from pipeline/voices.json, of any status (a voice being tried out is listed there
as "candidate", which keeps it out of every build). Each voice reads each lesson through tts.py's
own worker, normaliser profile, pauses and MP3 encoding, so the numbers are what production gets.

Measured per voice and lesson:
  - speed: synthesis seconds, x realtime (this machine, whatever else is running: note the load)
  - pace: words per minute, and the page length in seconds (the ten-minute rule)
  - audio check: every segment heard back by local Whisper (asr_worker.py), normalised word error
    and the skip / repeat / garble verdict of asr_check.judge (the same gate production uses)
  - loudness (LUFS), true peak and clipped samples of the MP3
  - with --mos: UTMOS (utmos22_strong), a model's guess at how natural listeners would rate it,
    on up to MOS_CLIPS ten-second clips per recording. It needs torch in the Python that runs this
    tool and downloads the predictor once. It is a proxy, never a substitute for listening.

Results: <out>/results.json, and <out>/<voice id>/<lesson>.mp3 for side-by-side listening.
This replaces the 2026-10 Piper-only version (archive/2026-11-29/voice_compare_piper_groq.py).
"""
import argparse
import array
import json
import os
import re
import subprocess
import sys
import time
import wave

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import asr_check  # noqa: E402
import tts  # noqa: E402

MOS_CLIPS = 6


def clipped(samples):
    return samples.count(32767) + samples.count(-32768)


def mp3_stats(path):
    pcm = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", path, "-f", "s16le", "-ac", "1", "-"],
                         capture_output=True, check=True, timeout=300).stdout
    a = array.array("h", pcm)
    err = subprocess.run(["ffmpeg", "-nostdin", "-hide_banner", "-nostats", "-i", path, "-filter_complex",
                          "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True,
                         timeout=300).stderr
    summary = err[err.rfind("Summary:"):]
    lufs = re.search(r"I:\s+(-?[\d.]+) LUFS", summary)
    tp = re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", summary)
    return {"lufs": float(lufs.group(1)) if lufs else None,
            "truePeakDb": float(tp.group(1)) if tp and tp.group(1) != "-inf" else None,
            "mp3Clipped": clipped(a)}


def rss_mb(pid):
    out = subprocess.run(["ps", "-o", "rss=", "-p", str(pid)], capture_output=True, text=True).stdout.strip()
    return round(int(out) / 1024) if out else None


def lesson_path(key):
    sid, rest = key.split("/", 1)
    return os.path.join(tts.CONTENT, sid, "lessons", rest + ".md")


def load(out):
    p = os.path.join(out, "results.json")
    return json.load(open(p)) if os.path.exists(p) else []


def save(out, rows):
    with open(os.path.join(out, "results.json"), "w") as f:
        json.dump(rows, f, indent=1)


def run(out, voice_ids, keys, asr_model):
    rows = load(out)
    have = {(r["voice"], r["lesson"]) for r in rows}
    listener = tts.Listener(asr_model, 4)
    try:
        for vid in voice_ids:
            cfg = tts.find_voice(vid)
            todo = [k for k in keys if (cfg["id"], k) not in have]
            if not todo:
                continue
            t0 = time.time()
            worker = tts.Worker(cfg)
            load_s = time.time() - t0
            enc = tts.encode_settings(cfg)
            try:
                for key in todo:
                    with open(lesson_path(key)) as f:
                        md = f.read()
                    segs = tts.speech_segments(md, cfg.get("normaliser", 1), key.split("/", 1)[0])
                    name = key.replace("/", "__")
                    os.makedirs(os.path.join(out, cfg["id"]), exist_ok=True)
                    wav = os.path.join(out, cfg["id"], name + ".wav")
                    mp3 = os.path.join(out, cfg["id"], name + ".mp3")
                    t0 = time.time()
                    raw, report = worker.render(segs, wav, tts.base_seed(cfg))
                    synth = time.time() - t0
                    rss = rss_mb(worker.p.pid)
                    row = {"voice": cfg["id"], "tag": tts.voice_tag(cfg), "lesson": key, "loadSec": round(load_s, 1),
                           "synthSec": round(synth, 1), "rawSec": round(raw, 1), "xRealtime": round(raw / synth, 1),
                           "workerRssMb": rss, "load1": round(os.getloadavg()[0], 1)}
                    words = len(re.findall(r"[A-Za-z0-9']+", " ".join(s for s, _ in segs)))
                    if report:
                        listener.submit(wav, tts.spans_of(segs, report))
                        heard = listener.collect()
                    else:   # an engine that does not report segment lengths: hear the whole file in one go
                        with wave.open(wav, "rb") as w:
                            total = w.getnframes() / w.getframerate()
                        listener.submit(wav, [(0, total)])
                        heard = listener.collect()
                        segs_for_check = [(" ".join(s for s, _ in segs), 0)]
                    qa = asr_check.judge(segs if report else segs_for_check, heard)
                    with open(os.path.join(out, cfg["id"], name + ".heard.json"), "w") as f:
                        json.dump({"segments": [s for s, _ in segs], "heard": heard, "check": qa}, f, indent=1)
                    tts.encode(wav, mp3, re.sub(r"^#\s+", "", md.splitlines()[0]).strip(), "voice test", enc)
                    os.remove(wav)   # 20 MB a page; the MP3 is what listeners (and --mos) hear
                    dur = tts.duration(mp3)
                    row.update(durationSec=round(dur, 1), words=words, wpm=round(words / (dur / 60)),
                               wer=qa["wer"], worstSegmentWer=qa["worstSegmentWer"], check=qa["status"],
                               issues=[i["why"] for i in qa["issues"]], perSegmentCheck=bool(report), **mp3_stats(mp3))
                    rows.append(row)
                    save(out, rows)
                    print(f"{cfg['id']:10} {key}: {dur:.0f}s, {row['wpm']} wpm, x{row['xRealtime']} realtime, "
                          f"heard back {qa['wer']}% off ({qa['status']}), {row['lufs']} LUFS, peak {row['truePeakDb']} dBTP",
                          flush=True)
            finally:
                worker.close()
    finally:
        listener.close()


def mos(out):
    """Predicted naturalness (UTMOS22 strong) on evenly spaced ten-second clips of each recording."""
    import numpy as np
    import torch
    predictor = torch.hub.load("tarepan/SpeechMOS:v1.2.0", "utmos22_strong", trust_repo=True)
    predictor.eval()
    rows = load(out)
    for r in rows:
        if r.get("utmos") is not None:
            continue
        mp3 = os.path.join(out, r["voice"], r["lesson"].replace("/", "__") + ".mp3")
        if not os.path.exists(mp3):
            continue
        rate = 16000   # the predictor's own rate; scored on the published MP3, as listeners hear it
        raw = subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-i", mp3, "-f", "s16le", "-ac", "1", "-ar", str(rate), "-"],
                             capture_output=True, check=True, timeout=300).stdout
        pcm = np.frombuffer(raw, dtype="<i2").astype(np.float32) / 32768.0
        clip = 10 * rate
        starts = np.linspace(20 * rate, max(20 * rate, len(pcm) - clip - 5 * rate), MOS_CLIPS).astype(int)
        scores = []
        for s0 in starts:
            piece = pcm[s0:s0 + clip]
            if len(piece) < clip // 2:
                continue
            with torch.no_grad():
                scores.append(float(predictor(torch.from_numpy(piece).unsqueeze(0), rate)))
        if scores:
            r["utmos"] = round(sum(scores) / len(scores), 3)
            r["utmosMin"] = round(min(scores), 3)
            print(f"{r['voice']:10} {r['lesson']}: UTMOS {r['utmos']} (lowest clip {r['utmosMin']})", flush=True)
            save(out, rows)


def report(out):
    rows = load(out)
    lessons = sorted({r["lesson"] for r in rows})
    by = {}
    for r in rows:
        by.setdefault(r["voice"], []).append(r)
    has_mos = any(r.get("utmos") is not None for r in rows)
    print("| Voice | Engine:model | Heard-back error % (per lesson) | Mean error % | Check | "
          + ("UTMOS (mean) | " if has_mos else "") + "Words/min | Longest page (s) | x realtime | LUFS | Max true peak dBTP | Clipped | Worker RSS MB |")
    print("|---|---|---|---:|---|" + ("---:|" if has_mos else "") + "---:|---:|---:|---|---:|---:|---:|")
    def mean(xs):
        xs = [x for x in xs if x is not None]
        return sum(xs) / len(xs) if xs else float("nan")
    order = sorted(by, key=lambda v: (-(mean([r.get("utmos") for r in by[v]]) if has_mos else 0), mean([r["wer"] for r in by[v]])))
    for v in order:
        rs = sorted(by[v], key=lambda r: r["lesson"])
        fails = sum(1 for r in rs if r["check"] != "ok")
        print(f"| {v} | {rs[0]['tag']} | {' · '.join(str(r['wer']) for r in rs)} | {mean([r['wer'] for r in rs]):.2f} | "
              f"{'all ok' if not fails else f'{fails} of {len(rs)} failed'} | "
              + (f"{mean([r.get('utmos') for r in rs]):.2f} | " if has_mos else "")
              + f"{round(mean([r['wpm'] for r in rs]))} | {max(r['durationSec'] for r in rs):.0f} | "
              f"{min(r['xRealtime'] for r in rs)}–{max(r['xRealtime'] for r in rs)} | "
              f"{min(r['lufs'] for r in rs)} to {max(r['lufs'] for r in rs)} | {max(r['truePeakDb'] for r in rs)} | "
              f"{sum(r['mp3Clipped'] for r in rs)} | {max(r['workerRssMb'] or 0 for r in rs)} |")
    print("\nLessons, in cell order: " + ", ".join(lessons))
    for v in order:
        for r in sorted(by[v], key=lambda r: r["lesson"]):
            for why in r.get("issues", []):
                print(f"- {v} · {r['lesson']}: {why}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--voices", help="comma-separated voice ids from voices.json")
    ap.add_argument("--out", required=True)
    ap.add_argument("--asr", default="base.en", help="faster-whisper model that hears the recordings back")
    ap.add_argument("--report", action="store_true")
    ap.add_argument("--mos", action="store_true")
    ap.add_argument("lessons", nargs="*", help="lesson keys, e.g. economics/m01-foundations/l01-scarcity")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    os.makedirs(tts.TMP, exist_ok=True)
    if a.voices and a.lessons:
        run(a.out, [v.strip() for v in a.voices.split(",") if v.strip()], a.lessons, a.asr)
    if a.mos:
        mos(a.out)
    if a.report or not (a.voices and a.lessons):
        report(a.out)


if __name__ == "__main__":
    main()
