#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
expert_review.py - the second, strict read a subject gets before it is published.

    python3 expert_review.py logic geology        # every written, not yet reviewed lesson
    python3 expert_review.py logic --dry-run      # propose and verify, change nothing

One module at a time: a strong reviewer model reads all its lessons and proposes exact old -> new
edits; a verifier from a different model family accepts or rejects each one; accepted edits are applied
only where the old text occurs exactly once and the lesson still meets the contract. Each lesson gets an
"expert_review" record in provenance.json (models, counts, date), and reviewed lessons are skipped on the
next run. This is AI review: say so wherever the content is described. It does not replace a human expert.

Free tiers and the included Antigravity quota only (llm.py).
"""
import argparse
import json
import os
import re
import sys
import time

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import llm  # noqa: E402
from levels import LEVELS, leaf_groups  # noqa: E402
from subjects import CONTENT, LOGS, SUBJECTS  # noqa: E402
from write_lessons import BIBLE_SUBJECTS, problems, words_of, write_text  # noqa: E402

GEMINI_FULL = [("gemini", m) for m in llm.GEMINI_MODELS]
AGY = [("agy", llm.AGY_MODELS[0])]
# gemini-2.5-flash is not used to review: on 2026-12-14 it answered "no edits" for five lessons in under a second.
GEMINI_FULL = [c for c in GEMINI_FULL if c[1] != "gemini-2.5-flash"]
# Gemini first keeps the Antigravity quota for the subjects that need it (--reviewer agy: proofs, maths).
REVIEWERS = {"gemini": GEMINI_FULL + AGY, "agy": AGY + GEMINI_FULL}
VERIFIERS = [("groq", "openai/gpt-oss-120b")] + GEMINI_FULL + [("agy", llm.AGY_MODELS[0]),
                                                             ("openrouter", llm.OPENROUTER_MODELS[0])]
KINDS = ("factual", "numeric", "quotation", "coherence", "speech", "clarity")

REVIEWER = """You are a senior professor of {subject} and an audio editor doing the last check before these
spoken lesson scripts are published to learners ({audience}). Read every lesson in full.

Look for, in this order: factual errors; wrong dates, numbers, attributions or quotations (invented or
misattributed quotations and statistics are common in these drafts); worked examples, proofs, truth tables and
calculations whose result is wrong (recompute every one); claims that contradict another lesson below; text a
text-to-speech voice will garble (symbols, lone variable letters read as words); one-sided treatment of a
disputed question. Subject guidance: {guidance}{bible}

Propose an edit ONLY for a real problem you are certain of. Style preferences are not problems. Each "old" must
be copied character for character from the lesson and be long enough to occur only once in it. "new" replaces it
and must read naturally aloud.

Return ONLY JSON, with one "checked" entry for EVERY lesson below, naming two specific claims (facts, numbers,
dates or worked results) in that lesson that you verified:
{{"checked": [{{"lesson": "<lesson id>", "claims": ["...", "..."]}}],
 "edits": [{{"lesson": "<lesson id>", "old": "...", "new": "...", "kind": "{kinds}", "why": "one sentence"}}]}}
Use an empty "edits" list if nothing is wrong. "checked" may never be empty.

{lessons}"""

VERIFIER = """You are a second, skeptical {subject} expert checking a colleague's proposed corrections to
published lesson scripts. Accept an edit only if the original text really is wrong AND the replacement is right.
When uncertain, reject. A rewording that fixes nothing is rejected.

PROPOSED EDITS (numbered):
{edits}

THE LESSONS:
{lessons}

Return ONLY JSON: {{"accept": [numbers of the accepted edits]}}"""


def parse_json(text, key):
    """The value of `key`, gathered from every JSON object in the answer (some models send more than one)."""
    decoder, found, i = json.JSONDecoder(), None, 0
    while (i := text.find("{", i)) >= 0:
        try:
            obj, end = decoder.raw_decode(text, i)
        except ValueError:
            i += 1
            continue
        if isinstance(obj, dict) and isinstance(obj.get(key), list):
            found = (found or []) + obj[key]
        i = end
    if found is None:
        raise ValueError(f"no JSON object with a {key!r} list in the answer")
    return found


def proves_reading(answer, ids):
    """True when the answer shows its work: at least one checked claim for every lesson it was given."""
    try:
        checked = parse_json(answer, "checked")
    except ValueError:
        return False
    seen = {c.get("lesson") for c in checked if isinstance(c, dict) and c.get("claims")}
    return ids <= seen


def review(prompt, chain, ids):
    """The first reviewer in the chain whose answer proves it read every lesson."""
    skip = set()
    while True:
        r = llm.generate(prompt, chain=chain, exclude=skip, max_tokens=8000, temperature=0.2, json_mode=True,
                         min_chars=10, timeout=600)
        if proves_reading(r.text, ids):
            return r
        print(f"  {r.label} did not show it read every lesson; asking another model", flush=True)
        skip.add(f"{r.provider}:{r.model}")


def apply_edits(text, edits, subject_id):
    """Apply edits one at a time; skip any whose old text is not unique or which breaks the contract."""
    applied = []
    for e in edits:
        old, new = e.get("old") or "", e.get("new")
        if not isinstance(new, str) or not old or old == new or text.count(old) != 1:
            continue
        candidate = text.replace(old, new)
        if len(problems(candidate, subject_id)) > len(problems(text, subject_id)):
            continue
        if candidate.splitlines()[0] != text.splitlines()[0]:  # the title line is the page's identity
            continue
        text = candidate
        applied.append(e)
    return text, applied


def load_provenance(subject_id):
    path = os.path.join(CONTENT, subject_id, "provenance.json")
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"lessons": {}}


def save_provenance(subject_id, updates):
    prov = load_provenance(subject_id)
    for key, record in updates.items():
        prov.setdefault("lessons", {}).setdefault(key, {}).update(record)
    path = os.path.join(CONTENT, subject_id, "provenance.json")
    with open(path + ".tmp", "w") as f:
        json.dump(prov, f, indent=2, sort_keys=True)
        f.write("\n")
    os.replace(path + ".tmp", path)


def review_module(subject_id, spec, path_ids, module, level, dry_run, reviewer="gemini"):
    done = load_provenance(subject_id).get("lessons", {})
    pages = []  # (key, lesson id, md path, text)
    for ls in module["lessons"]:
        key = "/".join([subject_id, *path_ids, ls["id"]])
        md = os.path.join(CONTENT, subject_id, "lessons", *path_ids, ls["id"] + ".md")
        if os.path.exists(md) and not done.get(key, {}).get("expert_review"):
            with open(md, encoding="utf-8") as f:
                pages.append((key, ls["id"], md, f.read()))
    if not pages:
        return 0, 0, 0
    lessons = "\n\n".join(f"=== LESSON {lid} ===\n{text}" for _k, lid, _m, text in pages)
    bible = (" Bible quotations must match the named public-domain translation (KJV, WEB or ASV) exactly."
             if subject_id in BIBLE_SUBJECTS else "")
    prompt = REVIEWER.format(subject=spec["title"], audience=LEVELS[level]["audience"], guidance=spec["guidance"],
                             bible=bible, kinds="|".join(KINDS), lessons=lessons)
    ids = {lid for _k, lid, _m, _t in pages}
    r = review(prompt, REVIEWERS[reviewer], ids)
    edits = [e for e in parse_json(r.text, "edits")
             if isinstance(e, dict) and e.get("lesson") in ids and e.get("old") != e.get("new")]
    accepted, verifier = [], "none needed"
    if edits:
        listing = "\n".join(f"{i}. [{e.get('lesson')}] OLD: {e.get('old')}\n   NEW: {e.get('new')}\n   WHY: "
                            f"{e.get('why')}" for i, e in enumerate(edits))
        family = r.model.split("-")[0]
        chain = [c for c in VERIFIERS if not c[1].startswith(family)]
        v = llm.generate(VERIFIER.format(subject=spec["title"], edits=listing, lessons=lessons), chain=chain,
                         max_tokens=1500, temperature=0.0, json_mode=True, min_chars=5, timeout=600)
        verifier = v.label
        yes = {int(n) for n in parse_json(v.text, "accept")}
        accepted = [e for i, e in enumerate(edits) if i in yes]
    records, total = {}, 0
    for key, lid, md, text in pages:
        mine = [e for e in edits if e["lesson"] == lid]
        new_text, applied = apply_edits(text, [e for e in accepted if e["lesson"] == lid], subject_id)
        total += len(applied)
        record = {"expert_review": {"reviewer": r.label, "verifier": verifier, "proposed": len(mine),
                                    "applied": len(applied), "date": time.strftime("%Y-%m-%d")}}
        if applied:
            record["words"] = words_of(new_text)
            if not dry_run:
                write_text(md, new_text)
        records[key] = record
        for e in applied:
            print(f"  fixed {key} [{e.get('kind')}] {str(e.get('why'))[:140]}", flush=True)
    if not dry_run:
        save_provenance(subject_id, records)
    return len(pages), len(edits), total


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("subjects", nargs="+")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--reviewer", choices=sorted(REVIEWERS), default="gemini")
    ap.add_argument("--wait-hours", type=float, default=0.0)
    a = ap.parse_args()
    os.makedirs(LOGS, exist_ok=True)
    llm.set_log(os.path.join(LOGS, f"expert_review-{time.strftime('%Y%m%d')}.log"))
    deadline = time.time() + a.wait_hours * 3600
    failed = []
    for sid in a.subjects:
        with open(os.path.join(CONTENT, sid, "subject.json")) as f:
            subject = json.load(f)
        pages = proposed = applied = 0
        for path_ids, module, level in leaf_groups(subject):
            bad = 0
            while True:
                try:
                    n, p, ap_ = review_module(sid, SUBJECTS[sid], path_ids, module, level, a.dry_run, a.reviewer)
                    pages, proposed, applied = pages + n, proposed + p, applied + ap_
                    if n:
                        print(f"{sid}/{'/'.join(path_ids)}: {n} read, {p} proposed, {ap_} applied", flush=True)
                    break
                except llm.LLMError as e:
                    if time.time() >= deadline:
                        raise SystemExit(f"providers exhausted at {sid}/{path_ids[-1]}: {str(e)[:300]}")
                    time.sleep(600)
                except (ValueError, TypeError, AttributeError) as e:  # malformed answer: ask again, then skip
                    bad += 1
                    print(f"{sid}/{path_ids[-1]}: bad answer ({str(e)[:160]})", flush=True)
                    if bad >= 3:
                        failed.append(f"{sid}/{'/'.join(path_ids)}")
                        break
        print(f"== {sid}: {pages} lessons read, {proposed} edits proposed, {applied} applied", flush=True)
    if failed:
        raise SystemExit("not reviewed: " + " ".join(failed))


if __name__ == "__main__":
    main()
