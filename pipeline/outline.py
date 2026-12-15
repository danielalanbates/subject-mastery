#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
outline.py - generate content/<subject>/subject.json (the ordered mastery path).

    python3 outline.py economics            # generate if missing
    python3 outline.py --all                # all four pilot subjects
    python3 outline.py biology --force      # regenerate (overwrites; only before publishing!)
    python3 outline.py economics --level advanced   # add the upper-division path (status "planned")
    python3 outline.py economics --level masters    # add the master's path (status "planned")

The LLM proposes modules and lessons; this script turns titles into contract slugs
(m01-..., l01-..., <= 48 chars, unique), validates counts and writes the file.
A human (or AI) reviewer then edits subject.json by hand - see docs/CONTENT_STATUS.md.
IDs become permanent once published, so never --force after publishing.
"""
import argparse
import json
import os
import re
import sys
import time

sys.dont_write_bytecode = True  # keep __pycache__ out of the Drive repo
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import llm  # noqa: E402
from levels import ADVANCED, LEVELS, MASTERS  # noqa: E402
from subjects import CONTENT, LOGS, SUBJECTS  # noqa: E402

SLUG_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
STOP = {"a", "an", "the", "of", "and", "in", "to", "for", "on", "its", "from", "with"}


def slugify(title, prefix, maxlen=48):
    s = title.lower().replace("&", " and ").replace("'", "").replace("’", "")
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    words = [w for w in s.split("-") if w]
    # drop leading/trailing stopwords, then cut on word boundaries to fit
    while words and words[0] in STOP:
        words.pop(0)
    out = prefix
    for w in words:
        cand = f"{out}-{w}"
        if len(cand) > maxlen:
            break
        out = cand
    while out.count("-") > 1 and out.rsplit("-", 1)[1] in STOP:
        out = out.rsplit("-", 1)[0]
    assert SLUG_RE.match(out) and len(out) <= maxlen, out
    return out


PROMPT = """You are designing the standardized learning path for the subject "{title}" on Subject Mastery,
an audio-first learning site. Each lesson is a 5 to 7 minute spoken script (600 to 1000 words).
The path must take a motivated adult from entry-level college foundations to advanced command of the field:
being able to explain and use its main ideas.

{reference}

Subject guidance: {guidance}

Requirements:
- Exactly {mods} modules, ordered prerequisite-first, from foundations to advanced.
- Each module has 4 to 6 lessons ({lessons_hint}). Lessons inside a module are ordered so each builds on the previous.
- No two lessons may cover the same material. Each lesson title is specific (not "Introduction" or "Overview" alone).
- Module and lesson titles are short (2 to 7 words), in Title Case, and contain no numbering.
- Every module and lesson has a one-sentence summary saying what the learner will understand.

Return ONLY JSON in this shape:
{{"modules": [{{"title": "...", "summary": "...", "lessons": [{{"title": "...", "summary": "..."}}]}}]}}"""


def build(subject_id, force=False, mods=12):
    spec = SUBJECTS[subject_id]
    out_dir = os.path.join(CONTENT, subject_id)
    out = os.path.join(out_dir, "subject.json")
    if os.path.exists(out) and not force:
        print(f"{subject_id}: subject.json exists (use --force to regenerate)")
        return out
    os.makedirs(LOGS, exist_ok=True)
    llm.set_log(os.path.join(LOGS, f"outline-{time.strftime('%Y%m%d')}.log"))
    prompt = PROMPT.format(title=spec["title"], reference=spec["reference"], guidance=spec["guidance"],
                           mods=mods, lessons_hint="about 5 on average; 60 lessons at most in total")
    res = llm.generate(prompt, chain="writer", max_tokens=8000, temperature=0.4, json_mode=True, min_chars=500)
    raw_path = os.path.join(LOGS, f"outline-raw-{subject_id}-{time.strftime('%Y%m%d-%H%M%S')}.json")
    with open(raw_path, "w") as f:
        f.write(res.text)
    text = res.text.strip()
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", text)
    data = json.loads(text)
    modules = []
    for mi, m in enumerate(data["modules"], 1):
        mid = slugify(m["title"], f"m{mi:02d}")
        lessons, seen = [], set()
        for li, ls in enumerate(m["lessons"], 1):
            lid = slugify(ls["title"], f"l{li:02d}")
            if lid in seen:
                raise SystemExit(f"duplicate lesson id {lid} in {mid}")
            seen.add(lid)
            lessons.append({"id": lid, "title": ls["title"].strip(), "summary": ls["summary"].strip()})
        modules.append({"id": mid, "title": m["title"].strip(), "summary": m["summary"].strip(), "lessons": lessons})
    subject = {"id": subject_id, "title": spec["title"], "tagline": spec["tagline"],
               "description": spec["description"], "category": spec["category"], "color": spec["color"],
               "modules": modules}
    os.makedirs(out_dir, exist_ok=True)
    with open(out, "w") as f:
        json.dump(subject, f, indent=2, ensure_ascii=False)
        f.write("\n")
    prov_path = os.path.join(out_dir, "provenance.json")
    prov = {}
    if os.path.exists(prov_path):
        with open(prov_path) as f:
            prov = json.load(f)
    prov["outline"] = {"model": res.label, "date": time.strftime("%Y-%m-%d"), "raw": os.path.basename(raw_path),
                       "hand_reviewed": False}
    prov.setdefault("lessons", {})
    with open(prov_path, "w") as f:
        json.dump(prov, f, indent=2, sort_keys=True)
        f.write("\n")
    n = sum(len(m["lessons"]) for m in modules)
    print(f"{subject_id}: {len(modules)} modules, {n} lessons via {res.label} -> {out}")
    return out


LEVEL_PROMPT = """You are extending the learning path for the subject "{title}" on Subject Mastery,
an audio-first learning site. Each lesson is a 5 to 7 minute spoken script (600 to 1000 words).

Design the {level_title} path: {brief} in this field, for this audience: {audience}.
The learner has already completed these lessons, so never repeat them:
{done}

Subject guidance: {guidance}

Requirements:
- Exactly {mods} modules, ordered prerequisite-first. Each module corresponds to a course or a major part of one.
- Each module has exactly {per} lessons, ordered so each builds on the previous.
- No two lessons may cover the same material. Titles are specific and name the actual topic.
- Module and lesson titles are short (2 to 7 words), in Title Case, and contain no numbering.
- Every module and lesson has a one-sentence summary saying what the learner will understand.
- The field must be teachable by audio: prefer ideas, methods, arguments and evidence over long derivations.

Return ONLY JSON in this shape:
{{"modules": [{{"title": "...", "summary": "...", "lessons": [{{"title": "...", "summary": "..."}}]}}]}}"""


def _modules_from(data):
    """LLM JSON -> contract modules with permanent slugs."""
    modules = []
    for mi, m in enumerate(data["modules"], 1):
        mid = slugify(m["title"], f"m{mi:02d}")
        lessons, seen = [], set()
        for li, ls in enumerate(m["lessons"], 1):
            lid = slugify(ls["title"], f"l{li:02d}")
            if lid in seen:
                raise ValueError(f"duplicate lesson id {lid} in {mid}")
            seen.add(lid)
            lessons.append({"id": lid, "title": ls["title"].strip(), "summary": ls["summary"].strip()})
        if not lessons:
            raise ValueError(f"module {mid} has no lessons")
        modules.append({"id": mid, "title": m["title"].strip(), "summary": m["summary"].strip(), "lessons": lessons})
    return modules


def build_level(subject_id, level, mods=6, per=5):
    """Append one level node to an existing subject.json. Never touches existing ids."""
    spec = SUBJECTS[subject_id]
    out = os.path.join(CONTENT, subject_id, "subject.json")
    with open(out) as f:
        subject = json.load(f)
    if any(m.get("level") == level for m in subject["modules"]):
        print(f"{subject_id}: {level} path already outlined")
        return
    done = "\n".join(f"- {m['title']}: " + "; ".join(ls["title"] for ls in m.get("lessons", []))
                     for m in subject["modules"] if not m.get("level"))
    for node in subject["modules"]:  # the master's path also follows the upper-division one
        if node.get("level"):
            done += "".join(f"\n- ({node['title']}) {m['title']}: " + "; ".join(ls["title"] for ls in m["lessons"])
                            for m in node["modules"])
    info = LEVELS[level]
    os.makedirs(LOGS, exist_ok=True)
    llm.set_log(os.path.join(LOGS, f"outline-{time.strftime('%Y%m%d')}.log"))
    prompt = LEVEL_PROMPT.format(title=spec["title"], level_title=info["title"], brief=info["brief"],
                                 audience=info["audience"], done=done, guidance=spec["guidance"],
                                 mods=mods, per=per)
    exclude = {f"gemini:{m}" for m in llm.GEMINI_LITE} | {"groq:qwen/qwen3.8-27b"}
    res = llm.generate(prompt, chain="writer", max_tokens=8000, temperature=0.4, json_mode=True, min_chars=1500,
                       exclude=exclude)
    text = re.sub(r"^```(?:json)?\s*|\s*```$", "", res.text.strip())
    modules = _modules_from(json.loads(text))
    if len(modules) != mods:
        raise ValueError(f"{subject_id}: asked for {mods} modules, got {len(modules)} from {res.label}")
    subject["modules"].append({
        "id": info["node_id"], "title": info["title"], "level": level, "status": "planned",
        "summary": f"{spec['title']} at the level of {info['brief']}.", "modules": modules})
    tmp = out + ".tmp"
    with open(tmp, "w") as f:
        json.dump(subject, f, indent=2, ensure_ascii=False)
        f.write("\n")
    os.replace(tmp, out)
    prov_path = os.path.join(CONTENT, subject_id, "provenance.json")
    prov = {}
    if os.path.exists(prov_path):
        with open(prov_path) as f:
            prov = json.load(f)
    prov[f"outline_{level}"] = {"model": res.label, "date": time.strftime("%Y-%m-%d"), "hand_reviewed": False}
    prov.setdefault("lessons", {})
    with open(prov_path, "w") as f:
        json.dump(prov, f, indent=2, sort_keys=True)
        f.write("\n")
    print(f"{subject_id}: {level} path, {len(modules)} modules, {sum(len(m['lessons']) for m in modules)} lessons "
          f"via {res.label}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("subjects", nargs="*")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--force", action="store_true")
    ap.add_argument("--modules", type=int, default=0, help="modules to ask for (12 entry level, 6 per level path)")
    ap.add_argument("--level", choices=[ADVANCED, MASTERS], help="add that level path to existing subjects")
    ap.add_argument("--wait-hours", type=float, default=0.0, help="sleep and retry when every provider is exhausted")
    a = ap.parse_args()
    ids = list(SUBJECTS) if a.all else a.subjects
    if not ids:
        ap.error("name a subject or use --all")
    deadline = time.time() + a.wait_hours * 3600
    failed = []
    for sid in ids:
        if sid not in SUBJECTS:
            raise SystemExit(f"unknown subject {sid}")
        if not a.level:
            build(sid, a.force, a.modules or 12)
            continue
        for attempt in range(1000):
            try:
                build_level(sid, a.level, a.modules or 6)
                break
            except llm.LLMError as e:
                if time.time() >= deadline:
                    raise SystemExit(f"providers exhausted at {sid}: {str(e)[:300]}")
                time.sleep(600)
            except (ValueError, KeyError) as e:  # malformed JSON or shape: ask again, then move on
                print(f"{sid}: bad outline ({str(e)[:160]})", flush=True)
                if attempt >= 2:
                    failed.append(sid)
                    break
    if failed:
        raise SystemExit("no outline for: " + " ".join(failed))


if __name__ == "__main__":
    main()
