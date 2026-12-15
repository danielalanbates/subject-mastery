#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
status.py - print per-subject progress of the content pipeline as Markdown.

    python3 status.py            # summary per subject and module
    python3 status.py --missing  # also list every lesson still to write / render
    python3 status.py --write-doc  # refresh the generated sections of docs/CONTENT_STATUS.md

Reads content/ (or SM_CONTENT_DIR), provenance.json and the audio sidecars.
"""
import collections
import json
import os
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from subjects import BUILD, CONTENT, LOGS, REPO_FIXED, SUBJECTS  # noqa: E402

from levels import INTRO, LEVELS, leaf_groups  # noqa: E402
import tts  # noqa: E402
# Recording status is reported per published voice (pipeline/voices.json): a sidecar next to the MP3.
VOICES = [v for v in tts.load_voices() if v["status"] in tts.PUBLISHED_STATUSES]


def table_and_modules():
    """(markdown table, per-module lines, list of missing keys, totals)."""
    names = " | ".join(v["name"] for v in VOICES)
    rows = [f"| Subject | Modules | Lessons written | With audio | {names} | Audio minutes | Hand-reviewed | Draft models |",
            "|---|---|---|---|" + "---|" * len(VOICES) + "---|---|---|"]
    reviewed = set()
    hp = os.path.join(LOGS, "hand_reviewed.txt")
    if os.path.exists(hp):
        with open(hp) as f:
            reviewed = {ln.strip() for ln in f if ln.strip()}
    mods, missing = [], []
    tot = collections.Counter()
    levels = collections.defaultdict(lambda: [0, 0])  # (subject title, level) -> [written, outlined]
    for sid in SUBJECTS:
        with open(os.path.join(CONTENT, sid, "subject.json")) as f:
            s = json.load(f)
        prov = {}
        pp = os.path.join(CONTENT, sid, "provenance.json")
        if os.path.exists(pp):
            with open(pp) as f:
                prov = json.load(f).get("lessons", {})
        c = collections.Counter()
        models = collections.Counter()
        secs = 0.0
        mods.append(f"\n**{s['title']}**\n")
        for path, m, level in leaf_groups(s):
            if level != INTRO:  # the upper-division and master's paths have their own table
                have_text = sum(os.path.exists(os.path.join(CONTENT, sid, "lessons", *path, ls["id"] + ".md"))
                                for ls in m["lessons"])
                levels[(s["title"], level)][0] += have_text
                levels[(s["title"], level)][1] += len(m["lessons"])
                continue
            mw = ma = mr = 0
            for ls in m["lessons"]:
                key = "/".join([sid, *path, ls["id"]])
                c["total"] += 1
                has_md = os.path.exists(os.path.join(CONTENT, sid, "lessons", *path, ls["id"] + ".md"))
                sides = [os.path.join(tts.audio_dir(v), key + ".json") for v in VOICES]
                have = [os.path.exists(x) for x in sides]
                side = next((x for x, h in zip(sides, have) if h), None)   # the first voice in registry order
                for v, h in zip(VOICES, have):
                    c["voice:" + v["id"]] += int(h)
                if has_md:
                    c["written"] += 1
                    mw += 1
                    models[prov.get(key, {}).get("draft", "unknown")] += 1
                    # hand_reviewed.txt (build logs) or an expert_review record in provenance (in git)
                    if key in reviewed or prov.get(key, {}).get("expert_review"):
                        c["reviewed"] += 1
                        mr += 1
                if side:
                    c["audio"] += 1
                    ma += 1
                    with open(side) as f:
                        secs += json.load(f).get("durationSec", 0)
                if not has_md:
                    missing.append(key)
            mods.append(f"- `{m['id']}` {m['title']}: {mw}/{len(m['lessons'])} written, {ma} audio, {mr} hand-reviewed")
        top = ", ".join(f"{k} ({v})" for k, v in models.most_common())
        per_voice = " | ".join(str(c["voice:" + v["id"]]) for v in VOICES)
        rows.append(f"| {s['title']} | {sum(1 for m in s['modules'] if not m.get('level'))} | {c['written']}/{c['total']} | {c['audio']} | {per_voice} | "
                    f"{secs / 60:.0f} | {c['reviewed']} | {top} |")
        tot.update(c)
        tot["modules"] += sum(1 for m in s["modules"] if not m.get("level"))
        tot["minutes"] += secs / 60
    per_voice = " | ".join(str(tot["voice:" + v["id"]]) for v in VOICES)
    rows.append(f"| **All** | {tot['modules']} | {tot['written']}/{tot['total']} | {tot['audio']} | {per_voice} | "
                f"{tot['minutes']:.0f} | {tot['reviewed']} | |")
    if levels:
        rows += ["", "Upper-division and master's paths (hidden from the site until complete):", "",
                 "| Subject | Level | Lessons written |", "|---|---|---|"]
        rows += [f"| {title} | {LEVELS[level]['title']} | {w}/{n} |" for (title, level), (w, n) in levels.items()]
        rows.append(f"| **All** | | {sum(v[0] for v in levels.values())}/{sum(v[1] for v in levels.values())} |")
    return "\n".join(rows), "\n".join(mods), missing, tot


def write_doc():
    doc = os.path.join(REPO_FIXED, "docs", "CONTENT_STATUS.md")
    with open(doc) as f:
        text = f.read()
    table, mods, missing, tot = table_and_modules()
    edits = []
    hp = os.path.join(LOGS, "hand_edits.md")
    if os.path.exists(hp):
        with open(hp) as f:
            edits = [ln.rstrip() for ln in f if ln.startswith("- ") and "no change needed" not in ln]
    reviewed = []
    rp = os.path.join(LOGS, "hand_reviewed.txt")
    if os.path.exists(rp):
        with open(rp) as f:
            reviewed = sorted({ln.strip() for ln in f if ln.strip()})
    blocks = {
        "STATUS-TABLE": table + "\n\nPer module:\n" + mods,
        "HAND-EDITS": "### Hand edits (" + str(len(edits)) + ")\n\n" + "\n".join(edits)
        + "\n\n<details><summary>All hand-reviewed lessons (" + str(len(reviewed)) + "), read in full by Claude (dates and "
        "method in docs/EXPERT_REVIEW.md); --rereview-weak skips these</summary>\n\n" + "\n".join(f"- `{k}`: reviewed" for k in reviewed)
        + "\n\n</details>",
    }
    for name, body in blocks.items():
        start, end = f"<!-- {name} -->", f"<!-- /{name} -->"
        if start in text and end in text:
            a = text.index(start) + len(start)
            b = text.index(end)
            text = text[:a] + "\n" + body + "\n" + text[b:]
        elif start in text:
            text = text.replace(start, start + "\n" + body + "\n" + end)
    tmp = doc + ".tmp"
    with open(tmp, "w") as f:
        f.write(text)
    os.replace(tmp, doc)
    print(f"updated {doc}: {tot['written']}/{tot['total']} written, {tot['audio']} audio, {len(missing)} missing")


def main():
    if "--write-doc" in sys.argv:
        write_doc()
        return
    table, mods, missing, _tot = table_and_modules()
    print(table)
    print(mods)
    if "--missing" in sys.argv:
        print("\nNot written yet:" if missing else "\nEvery planned lesson is written.")
        for key in missing:
            print(f"- `{key}`")


if __name__ == "__main__":
    main()
