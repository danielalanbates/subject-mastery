# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
asr_check.py - did the voice say what the script says?

Speech recognition (Whisper) hears a recording back and the transcript is compared with the
speakable text, segment by segment. This is how a narration engine that can drop, repeat or
garble words (any autoregressive model, e.g. Phonon) is checked before a page is published,
and how voices are compared (voice_compare.py). Pure functions, no audio code: the listening
is done by asr_worker.py.

    judge_segment(text, heard)   -> {"verdict": "ok"|"retry"|"fail", "why": "...", ...}   one segment
    judge(segments, transcripts) -> {"status": "ok"|"fail", "wer": 1.8, "issues": [...], ...}   a whole page

"fail" means the page must not be published with that take (a skip, a repeat, a garble, silence).
"retry" is a blemish worth another take but not worth holding a page back for: an extra sound
after the last word, a last word not heard, two words dropped, a short heading not heard exactly.

Spelling differences that are not voice errors are evened out first (canon): Whisper writes
"19th", "66", "St." and "NADH" where the script says "nineteenth", "sixty six", "Saint" and
"N A D H".
"""
import difflib
import re

ONES = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven", "twelve",
        "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]
TENS = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
ORD = {"one": "first", "two": "second", "three": "third", "five": "fifth", "eight": "eighth", "nine": "ninth",
       "twelve": "twelfth"}
SAME = {"st": "saint", "dr": "doctor", "mr": "mister", "mrs": "missus", "vs": "versus", "ok": "okay",
        "percent": "percent", "per": "per", "cent": "cent", "&": "and"}
# Thresholds for judge(); tuned on Subject Mastery lessons (docs/VOICE.md, "Audio check").
MISSING_RUN = 5      # this many script words in a row with nothing heard: a skip or an early stop
EXTRA_RUN = 6        # this many heard words in a row that are not in the script: a repeat or invention
SEGMENT_WER = 30.0   # a segment of at least SEGMENT_MIN words this wrong is garbled
SEGMENT_MIN = 12
LESSON_WER = 8.0     # the whole page this wrong is not publishable, whatever the cause
SMALL_RUN = 2        # this many words dropped or added in a row is worth another take (verdict "retry")
SHORT_SEGMENT = 4    # a heading this short should be heard exactly


def _two(n):
    if n < 20:
        return ONES[n]
    t, o = divmod(n, 10)
    return TENS[t] + (" " + ONES[o] if o else "")


def _cardinal(n):
    if n < 100:
        return _two(n) or "zero"
    if n < 1000:
        return _two(n // 100) + " hundred" + (" " + _two(n % 100) if n % 100 else "")
    if n < 1000000:
        return _cardinal(n // 1000) + " thousand" + (" " + _cardinal(n % 1000) if n % 1000 else "")
    return _cardinal(n // 1000000) + " million" + (" " + _cardinal(n % 1000000) if n % 1000000 else "")


def _ordinal(n):
    if n == 0:          # _two(0) is empty; "0th" (from a script or a transcript) is "zeroth"
        return "zeroth"
    w = _two(n).split()
    last = w[-1]
    w[-1] = ORD.get(last) or (last[:-1] + "ieth" if last.endswith("y") else last + "th")
    return " ".join(w)


def _year(y):
    if 2000 <= y <= 2009:
        return "two thousand" + (" " + ONES[y - 2000] if y > 2000 else "")
    hi, lo = divmod(y, 100)
    if lo == 0:
        return _two(hi) + " hundred"
    if lo < 10:
        return _two(hi) + " oh " + ONES[lo]
    return _two(hi) + " " + _two(lo)


def canon(text):
    """Word list with the spelling differences that are not voice errors evened out."""
    text = re.sub(r"(?<=\d),(?=\d{3})", "", text.lower().replace("’", "'"))
    text = re.sub(r"\$(\d+)", r"\1 dollars", text).replace("%", " percent ")
    text = re.sub(r"(?<=[a-z])(?=\d)", " ", text)   # "fadh2" -> "fadh 2"
    out = []
    for w in re.findall(r"[a-z0-9']+", text):
        w = w.replace("'", "")
        m = re.fullmatch(r"(\d+)(st|nd|rd|th)?", w)
        if m and m.group(2) and int(m.group(1)) < 100:
            w = _ordinal(int(m.group(1)))
        elif m and not m.group(2) and 1100 <= int(w) <= 2099:
            w = _year(int(w))
        elif m and not m.group(2) and int(w) < 1000000000:
            w = _cardinal(int(w))
        out.extend(SAME.get(x, x) for x in w.replace("-", " ").split())
    # the script spells acronyms letter by letter ("N A D H", "B C E"); Whisper writes "NADH", "BCE"
    merged, in_run = [], False
    for i, w in enumerate(out):
        single = len(w) == 1 and w.isalpha()
        nxt = out[i + 1] if i + 1 < len(out) else ""
        if single and w in "ai" and not in_run and not (len(nxt) == 1 and nxt.isalpha()):
            single = False   # the ordinary words "a" and "I"; inside a run they are letters ("D N A", "C I A")
        if single and in_run:
            merged[-1] += w
        else:
            merged.append(w)
        in_run = single
    return merged


def align(ref_text, hyp_text):
    """Compare one stretch of script with what was heard.
    -> {"words", "errors", "missing" (longest run of script words not heard), "extra" (longest run of
        heard words not in the script), "tail" (extra words heard after the script's last word),
        "cut" (script words at the very end that were not heard), "diffs": [(op, script, heard), ...]}"""
    r, h = canon(ref_text), canon(hyp_text)
    errors = missing = extra = tail = cut = 0
    diffs = []
    for op, a1, a2, b1, b2 in difflib.SequenceMatcher(None, r, h, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        errors += max(a2 - a1, b2 - b1)
        if a2 == len(r) and r:   # at the very end of the script: extra words are a tail, lost ones a cut
            tail = max(0, (b2 - b1) - (a2 - a1))
            cut = max(0, (a2 - a1) - (b2 - b1))
        if op == "delete":
            missing = max(missing, a2 - a1)
        elif op == "insert":
            extra = max(extra, b2 - b1)
        elif op == "replace":   # a replace that is mostly one-sided is a skip or a repeat with noise
            missing = max(missing, (a2 - a1) - (b2 - b1))
            extra = max(extra, (b2 - b1) - (a2 - a1))
        diffs.append((op, " ".join(r[a1:a2]), " ".join(h[b1:b2])))
    return {"words": len(r), "errors": errors, "missing": missing, "extra": extra, "tail": tail, "cut": cut,
            "diffs": diffs}


def judge_segment(text, heard):
    """One segment's verdict: "ok", "retry" (a blemish worth another take) or "fail" (unpublishable)."""
    a = align(text, heard or "")
    words = a["words"]
    wer = 100.0 * a["errors"] / max(1, words)
    verdict, why = "ok", ""
    if words >= 2 and not canon(heard or ""):
        verdict, why = "fail", "nothing was heard for this segment"
    elif a["missing"] >= MISSING_RUN:
        verdict, why = "fail", f"{a['missing']} script words in a row were not heard"
    elif a["extra"] >= EXTRA_RUN:
        verdict, why = "fail", f"{a['extra']} extra words in a row were heard"
    elif words >= SEGMENT_MIN and wer > SEGMENT_WER:
        verdict, why = "fail", f"{wer:.0f}% of the words differ"
    elif a["tail"] >= 1:
        verdict, why = "retry", "an extra sound was heard after the last word"
    elif a["cut"] >= 1:
        verdict, why = "retry", "the last word was not heard"
    elif a["missing"] >= SMALL_RUN:
        verdict, why = "retry", f"{a['missing']} script words in a row were not heard"
    elif a["extra"] >= SMALL_RUN:
        verdict, why = "retry", f"{a['extra']} extra words in a row were heard"
    elif words <= SHORT_SEGMENT and a["errors"]:
        verdict, why = "retry", "a short heading was not heard exactly"
    return {"verdict": verdict, "why": why, "words": words, "errors": a["errors"], "wer": round(wer, 1)}


def rank(v):
    """Lower is better: keeps the best of several takes of one segment."""
    return ({"ok": 0, "retry": 1, "fail": 2}[v["verdict"]], v["errors"])


def page_summary(verdicts):
    """The page-level record for a sidecar, from its segments' final verdicts."""
    words = sum(v["words"] for v in verdicts)
    errors = sum(v["errors"] for v in verdicts)
    return {"wer": round(100.0 * errors / max(1, words), 2), "blemishes": sum(1 for v in verdicts if v["verdict"] == "retry")}


def judge(segments, transcripts):
    """Whole-page verdict from per-segment transcripts.
    segments: [(speakable text, pause)], transcripts: [heard text] in the same order.
    A page fails when any segment is silent, has a skip (MISSING_RUN), a repeat or invention
    (EXTRA_RUN), is garbled (SEGMENT_WER), or the page as a whole is over LESSON_WER."""
    issues, verdicts = [], []
    worst = 0.0
    for i, ((text, _pause), heard) in enumerate(zip(segments, transcripts)):
        v = judge_segment(text, heard)
        verdicts.append(v)
        worst = max(worst, v["wer"] if v["words"] >= SEGMENT_MIN else 0.0)
        if v["verdict"] == "fail":
            issues.append({"segment": i, "why": v["why"], "script": text[:160], "heard": (heard or "")[:160]})
    summary = page_summary(verdicts)
    wer = summary["wer"]
    if not issues and wer > LESSON_WER:
        issues.append({"segment": -1, "why": f"{wer}% of the page's words differ"})
    return {"status": "fail" if issues else "ok", "wer": wer, "words": sum(v["words"] for v in verdicts),
            "worstSegmentWer": round(worst, 1), "blemishes": summary["blemishes"],
            "blemishNotes": [f"segment {i}: {v['why']}" for i, v in enumerate(verdicts) if v["verdict"] == "retry"],
            "issues": issues}


def score(result):
    """Lower is better: used to keep the best of several attempts at one page."""
    return len(result["issues"]) * 100.0 + result["wer"]
