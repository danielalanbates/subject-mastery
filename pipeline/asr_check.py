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
after the last word, a last word not heard, two words dropped, a short heading not heard clearly.

Spelling differences that are not voice errors are evened out first (canon): Whisper writes
"19th", "66", "St." and "NADH" where the script says "nineteenth", "sixty six", "Saint" and
"N A D H".
"""
import difflib
import re

SAME = {"st": "saint", "dr": "doctor", "mr": "mister", "mrs": "missus", "vs": "versus", "ok": "okay"}
# Thresholds for judge(); tuned on Subject Mastery lessons (docs/VOICE.md, "The audio check").
MISSING_RUN = 5      # this many script words in a row with nothing heard: a skip or an early stop
EXTRA_RUN = 6        # this many heard words in a row that are not in the script: a repeat or invention
SEGMENT_WER = 30.0   # a segment of at least SEGMENT_MIN words this wrong is garbled
SEGMENT_MIN = 12
LESSON_WER = 8.0     # the whole page this wrong is not publishable, whatever the cause
SMALL_RUN = 2        # this many words dropped or added in a row is worth another take (verdict "retry")
SHORT_SEGMENT = 4    # a heading this short should be heard nearly letter for letter
SOUNDS_ALIKE = 0.6   # letters in common (0 to 1) above which two word groups are one misheard word, not a skip
HEADING_ALIKE = 0.75


def canon(text):
    """Word list with the spelling differences that are not voice errors evened out. Both the script
    and the transcript go through the profile-2 speech normaliser, so "$3 million", "the 1970s", "25%",
    "19th" and "NADH" come out as the same words whichever side wrote them as digits or symbols."""
    import tts   # here, not at the top: tts imports this module
    text = tts.normalise(text.replace("’", "'"), 2).lower()
    out = []
    for w in re.findall(r"[a-z']+", text):
        w = w.replace("'", "")
        if w:
            out.append(SAME.get(w, w))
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


def alike(a_words, b_words):
    """Share of letters two word groups have in common, in order (1.0 = the same letters)."""
    a, b = "".join(a_words), "".join(b_words)
    return difflib.SequenceMatcher(None, a, b, autojunk=False).ratio() if a or b else 1.0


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
        diffs.append((op, " ".join(r[a1:a2]), " ".join(h[b1:b2])))
        # The same sounds written as different words are a mishearing, not a skip or a repeat:
        # "adenosine triphosphate" heard as "a denosane tripos fate", "inelastic" as "an elastic".
        if op == "replace" and alike(r[a1:a2], h[b1:b2]) >= SOUNDS_ALIKE:
            continue
        if op == "delete":
            missing = max(missing, a2 - a1)
        elif op == "insert":
            extra = max(extra, b2 - b1)
        else:   # a replace that is mostly one-sided is a skip or a repeat with noise
            missing = max(missing, (a2 - a1) - (b2 - b1))
            extra = max(extra, (b2 - b1) - (a2 - a1))
        if a2 == len(r) and r:   # at the very end: extra words are a tail (a stray sound), lost ones a cut
            tail = max(0, (b2 - b1) - (a2 - a1))
            cut = max(0, (a2 - a1) - (b2 - b1))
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
    elif words <= SHORT_SEGMENT and a["errors"] and alike(canon(text), canon(heard or "")) < HEADING_ALIKE:
        verdict, why = "retry", "a short heading was not heard clearly"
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
