#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""rewrite.py - hand out, check and record lessons written to docs/LESSON_STANDARD.md.

    rewrite.py list <subject>                    leaf modules, their group numbers, pages at the standard
    rewrite.py packet <subject> <groups>         everything a writer needs for those modules
    rewrite.py lint <subject> <groups|all> [--fix] [--quiet]
                                                 contract, speech and style checks; exit 1 on any error
    rewrite.py accept <subject> <groups> --writer "<model>" --verifier "<model, how>"
                                                 record the pass in provenance.json (lint must be clean)
    rewrite.py status [--doc]                    progress per subject; --doc refreshes docs/REWRITE_STATUS.md
    rewrite.py done <subject> entry|ud|ms        exit 0 when every written lesson of that level is at the standard
    rewrite.py ready <subject> entry|ud|ms       module numbers of that level that are wholly at the standard (for tts.py --modules)
    rewrite.py paths                             files to commit: lessons at the standard and their provenance

<groups> is a list of group numbers from `list`: "3", "1,2" or "4-6". No pip packages needed.
"""
import collections
import fcntl
import json
import os
import re
import sys
import tempfile
import time

sys.dont_write_bytecode = True
REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault("SM_CONTENT_DIR", os.path.join(REPO, "content"))
sys.path.insert(0, os.path.join(REPO, "pipeline"))
import tts  # noqa: E402
import write_lessons as wl  # noqa: E402
from levels import INTRO, LEVELS, leaf_groups  # noqa: E402
from subjects import CONTENT, SUBJECTS  # noqa: E402

STANDARD = 1
PROSE_MIN, PROSE_TARGET, PROSE_MAX, TOTAL_MAX = 600, 820, 1000, 1100
# Subjects whose lessons cite chapter and verse, where "3:16" is read correctly as a reference.
VERSE_SUBJECTS = {"biblical-studies", "church-history", "christian-apologetics", "koine-greek", "biblical-hebrew",
                  "world-religions"}
SPEECH_OK = re.compile(r"[A-Za-z' ,.;:?!\-’‘“”…À-ɏʻ]")
OPENERS = re.compile(r"^(imagine\b|picture (this|yourself)|welcome\b|in this lesson\b|in today's lesson\b|today,? we\b|"
                     r"have you ever (wondered|stopped)|let's (dive|explore)|let us (dive|explore|begin)|"
                     r"think about the last time|close your eyes)", re.I)
STOCK = [
    "delve", "tapestry", "invisible architecture", "social fabric", "fabric of", "testament to", "in today's world",
    "ever-evolving", "ever-changing", "plays a crucial role", "plays a vital role", "plays a key role",
    "it is important to note", "it is worth noting", "it's worth noting", "in conclusion", "at its core",
    "at the heart of", "unlock", "dive into", "deep dive", "embark", "journey through", "realm of", "navigate the",
    "game changer", "game-changer", "fascinating", "remarkable", "incredibly", "truly", "simply put",
    "in our last lesson", "in the last lesson", "in our next lesson", "as we move forward", "as we have seen",
    "let us walk through", "stands as a", "serves as a reminder", "the building blocks of", "cornerstone",
    "paradigm shift", "vanish into thin air", "a perfect introduction", "by the end of this lesson",
]


def load(subject_id):
    if subject_id not in SUBJECTS:
        sys.exit(f"unknown subject {subject_id!r}")
    with open(os.path.join(CONTENT, subject_id, "subject.json"), encoding="utf-8") as f:
        subject = json.load(f)
    return wl.index_subject(subject)


def parse_groups(text, n):
    if text == "all":
        return list(range(n))
    out = []
    for part in text.split(","):
        a, _, b = part.partition("-")
        lo, hi = int(a), int(b or a)
        out.extend(range(lo - 1, hi))
    bad = [g + 1 for g in out if not 0 <= g < n]
    if bad:
        sys.exit(f"no such group: {bad} (this subject has {n})")
    return out


def lessons_of(subject_id, subject, groups):
    """(key, lesson, path, level, fmt) for every lesson of the chosen leaf modules, in path order."""
    out = []
    for gi in groups:
        for li in range(len(subject["_groups"][gi][1]["lessons"])):
            out.append(wl.lesson_context(subject_id, SUBJECTS[subject_id], subject, gi, li))
    return out


def provenance(subject_id):
    path = os.path.join(CONTENT, subject_id, "provenance.json")
    if not os.path.exists(path):
        return path, {"lessons": {}}
    with open(path, encoding="utf-8") as f:
        return path, json.load(f)


def at_standard(rec):
    return isinstance(rec, dict) and isinstance(rec.get("rewrite"), dict) and rec["rewrite"].get("standard") == STANDARD


# ------------------------------------------------------------------ list
def cmd_list(subject_id):
    subject = load(subject_id)
    prov = provenance(subject_id)[1].get("lessons", {})
    print(f"{subject['title']} ({subject_id})")
    for gi, (path, mod, level) in enumerate(subject["_groups"]):
        keys = ["/".join([subject_id, *path, ls["id"]]) for ls in mod["lessons"]]
        done = sum(at_standard(prov.get(k)) for k in keys)
        have = sum(os.path.exists(os.path.join(CONTENT, subject_id, "lessons", *path, ls["id"] + ".md"))
                   for ls in mod["lessons"])
        print(f"{gi + 1:3d}  {level:8s} {done}/{have} at standard, {len(keys)} outlined   {'/'.join(path)}   {mod['title']}")


# ---------------------------------------------------------------- packet
def cmd_packet(subject_id, groups_text):
    subject = load(subject_id)
    spec = SUBJECTS[subject_id]
    groups = parse_groups(groups_text, len(subject["_groups"]))
    batch = lessons_of(subject_id, subject, groups)
    level = batch[0][3]
    out = [f"SUBJECT: {spec['title']} ({subject_id})",
           f"LEVEL: {LEVELS[level]['audience']}",
           "", "RULES OF THE LIBRARY:", wl.rules_for(level, subject),
           "", "SUBJECT GUIDANCE (binding):", spec["guidance"],
           "", f"OUTLINE OF THIS LEVEL (every lesson teaches only its own line; >> marks the lessons in this batch):"]
    chosen = {b[0] for b in batch}
    for path, mod, lvl in subject["_groups"]:
        if lvl != level:
            continue
        out.append(f"  {mod['title']}: {mod.get('summary', '')}")
        for ls in mod["lessons"]:
            key = "/".join([subject_id, *path, ls["id"]])
            out.append(f"   {'>>' if key in chosen else '  '} {ls['title']}: {ls.get('summary', '')}")
    for key, les, md_path, _lvl, fmt in batch:
        out += ["", "=" * 100, f"LESSON KEY: {key}", f"FILE: {md_path}", f"TITLE (first line must be exactly): # {les['title']}",
                f"MUST TEACH: {les.get('summary', '')}", f"PREVIOUS LESSON: {fmt['prev']}", f"NEXT LESSON: {fmt['next']}"]
        if os.path.exists(md_path):
            with open(md_path, encoding="utf-8") as f:
                text = f.read()
            prose, total = count_words(text)
            out += [f"CURRENT TEXT ({prose} prose words, {total} with Key ideas):", "-" * 100, text.rstrip(), "-" * 100]
        else:
            out.append("CURRENT TEXT: (not written yet)")
    print("\n".join(out))


# ------------------------------------------------------------------ lint
def count_words(md):
    body = "\n".join(md.splitlines()[1:])
    prose = re.split(r"^## Key ideas\s*$", body, flags=re.M)[0]

    def count(t):
        return len(re.findall(r"[A-Za-z0-9À-ɏ'’]+", re.sub(r"[#*_>`-]", " ", t)))
    return count(prose), count(body)


def lint_text(md, title, subject_id):
    """(errors, warnings) for one lesson."""
    err, warn = [], []
    lines = md.splitlines()
    if not lines or lines[0] != f"# {title}":
        err.append(f"first line must be exactly '# {title}'")
    err += wl.problems(md, subject_id)
    prose, total = count_words(md)
    if not PROSE_MIN <= prose <= PROSE_MAX:
        err.append(f"prose has {prose} words; the contract is {PROSE_MIN} to {PROSE_MAX} (aim for 850 to 980)")
    elif prose < PROSE_TARGET:
        warn.append(f"prose has only {prose} words; the standard aims for 850 to 980")
    if total > TOTAL_MAX:
        err.append(f"{total} words with Key ideas; the page limit for this pass is {TOTAL_MAX}")
    parts = re.split(r"^## Key ideas\s*$", md, flags=re.M)
    if len(parts) != 2:
        err.append("needs exactly one '## Key ideas' section, at the end")
    else:
        tail = [ln for ln in parts[1].splitlines() if ln.strip()]
        bullets = [ln for ln in tail if ln.startswith("- ")]
        if len(bullets) != len(tail):
            err.append("Key ideas may hold only '- ' bullets")
        if not 4 <= len(bullets) <= 6:
            (err if not 3 <= len(bullets) <= 6 else warn).append(f"Key ideas has {len(bullets)} bullets; the standard is 4 to 6")
        for b in bullets:
            if not b.rstrip().endswith((".", "?", "!")):
                warn.append(f"Key idea is not a full sentence: {b[:60]}")
            if len(b.split()) > 45:
                warn.append(f"Key idea runs to {len(b.split())} words: {b[:60]}")
    if any(ln.startswith("#") for ln in lines[1:] if ln != "## Key ideas"):
        err.append("only the title and '## Key ideas' may be headings")
    body = parts[0].split("\n", 1)[1] if "\n" in parts[0] else ""
    if re.search(r"^\s*(?:[-*+•]|\d+[.)])\s+", body, re.M):
        err.append("the body contains a list; write it as prose")
    if title and wl.tidy(md, title) != md:
        err.append("not in tidy form (markup, symbols or spacing); run lint with --fix and read the result")
    # speech: what the narrator is actually sent
    odd = collections.Counter()
    for seg, _pause in tts.speech_segments(md, 2, subject_id):
        for ch in seg:
            if not SPEECH_OK.match(ch):
                odd[ch] += 1
    if odd:
        err.append("characters the voice cannot read: " + " ".join(f"{c!r}x{n}" for c, n in odd.most_common()))
    if subject_id not in VERSE_SUBJECTS and re.search(r"\d\s?:\s?\d", md):
        err.append("a colon between numbers is read as chapter and verse; say the ratio or time in words")
    if re.search(r"\d\s?/\s?\d", md) or re.search(r"\b[A-Za-z]/[A-Za-z]\b", md):
        err.append("a slash between numbers or letters cannot be read; say 'over', 'per' or 'or'")
    if re.search(r"\b[A-Za-z]\(", md):
        err.append("function notation such as f(x) cannot be read; write 'f of x'")
    if re.search(r"[°×÷±≈≠≤≥→←µμπσΣΔαβγλθ√∞²³]", md):
        err.append("a symbol or Greek letter is typed; write its name in words")
    if re.search(r"\b(?:e\.g\.|i\.e\.|etc\.|vs\.?)(?=\s|$)", md):
        err.append("spell out e.g., i.e., etc. and vs. ('for example', 'that is', 'and so on', 'versus')")
    paras = [p.strip() for p in body.split("\n\n") if p.strip()]
    if paras:
        if OPENERS.match(paras[0]):
            err.append("stock opening; begin with a real question, case, fact or stake from the topic itself")
        if len(paras) < 6:
            warn.append(f"only {len(paras)} paragraphs; long paragraphs are hard to follow by ear")
    low = body.lower()
    hits = sorted({s for s in STOCK if s in low})
    if hits:
        warn.append("stock phrases: " + "; ".join(hits))
    if "?" not in body:
        warn.append("no question anywhere in the body; the standard asks for at least one check the listener answers")
    long_s = [s for s in re.split(r"(?<=[.?!])\s+", body.replace("\n", " ")) if len(s.split()) > 42]
    if long_s:
        warn.append(f"{len(long_s)} sentence(s) over 42 words, hard to follow by ear: " + " | ".join(s[:50] for s in long_s[:3]))
    if "—" in md or " -- " in md:
        warn.append("dashes are read as pauses; prefer commas or separate sentences")
    return err, warn


def cmd_lint(subject_id, groups_text, fix=False, quiet=False):
    subject = load(subject_id)
    batch = lessons_of(subject_id, subject, parse_groups(groups_text, len(subject["_groups"])))
    bad = 0
    for key, les, md_path, _lvl, _fmt in batch:
        if not os.path.exists(md_path):
            print(f"MISSING {key}")
            bad += 1
            continue
        with open(md_path, encoding="utf-8") as f:
            md = f.read()
        if fix:
            tidy = wl.tidy(md, les["title"])
            if tidy != md:
                with open(md_path, "w", encoding="utf-8") as f:
                    f.write(tidy)
                md = tidy
                print(f"fixed   {key}")
        err, warn = lint_text(md, les["title"], subject_id)
        prose, total = count_words(md)
        bad += bool(err)
        if err or (warn and not quiet):
            print(f"{'ERROR' if err else 'warn '}   {key}  ({prose} prose, {total} total)")
            for e in err:
                print(f"    ERROR: {e}")
            if not quiet:
                for w in warn:
                    print(f"    warn:  {w}")
        elif not quiet:
            print(f"ok      {key}  ({prose} prose, {total} total)")
    print(f"lint: {len(batch) - bad} of {len(batch)} clean" + ("" if not bad else f", {bad} with errors"))
    return 1 if bad else 0


# ---------------------------------------------------------------- accept
def cmd_accept(subject_id, groups_text, writer, verifier):
    subject = load(subject_id)
    batch = lessons_of(subject_id, subject, parse_groups(groups_text, len(subject["_groups"])))
    # two verifiers of one subject may finish together: the record is read, changed and written under a lock
    lock = open(os.path.join(tempfile.gettempdir(), f"sm-accept-{subject_id}.lock"), "w")
    fcntl.flock(lock, fcntl.LOCK_EX)
    path, prov = provenance(subject_id)
    refused = []
    for key, les, md_path, _lvl, _fmt in batch:
        if not os.path.exists(md_path):
            refused.append((key, "no text"))
            continue
        with open(md_path, encoding="utf-8") as f:
            md = f.read()
        err, _warn = lint_text(md, les["title"], subject_id)
        if err:
            refused.append((key, err[0]))
            continue
        rec = prov.setdefault("lessons", {}).setdefault(key, {})
        rec["rewrite"] = {"standard": STANDARD, "date": time.strftime("%Y-%m-%d"), "writer": writer,
                          "verifier": verifier, "words": count_words(md)[0]}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(prov, f, indent=2, sort_keys=True)
        f.write("\n")
    lock.close()
    for key, why in refused:
        print(f"refused {key}: {why}")
    print(f"accept: {len(batch) - len(refused)} of {len(batch)} recorded in {os.path.relpath(path, REPO)}")
    return 1 if refused else 0


# ---------------------------------------------------------------- status
def status_rows():
    hadley = next((v for v in tts.load_voices() if v["id"] == "hadley"), None)
    rows, tot = [], collections.Counter()
    with open(os.path.join(CONTENT, "catalog.json"), encoding="utf-8") as f:
        order = [s["id"] for s in json.load(f)["subjects"]]
    for sid in order:
        subject = load(sid)
        prov = provenance(sid)[1].get("lessons", {})
        c = collections.Counter()
        for path, mod, level in subject["_groups"]:
            for ls in mod["lessons"]:
                key = "/".join([sid, *path, ls["id"]])
                md_path = os.path.join(CONTENT, sid, "lessons", *path, ls["id"] + ".md")
                if not os.path.exists(md_path):
                    continue
                c[level, "written"] += 1
                if at_standard(prov.get(key)):
                    c[level, "done"] += 1
                    if hadley:
                        side = os.path.join(tts.audio_dir(hadley), key + ".json")
                        if os.path.exists(side):
                            try:
                                with open(md_path, encoding="utf-8") as f:
                                    md = f.read()
                                with open(side, encoding="utf-8") as f:
                                    sc = json.load(f)
                                sha = tts.text_hash(hadley, tts.speech_segments(md, hadley.get("normaliser", 1), sid))
                                c[level, "narrated"] += sc.get("textSha256") == sha
                            except (OSError, ValueError):
                                pass
        tot.update(c)
        rows.append((subject["title"], c))
    return rows, tot


def cell(c, level):
    w = c[level, "written"]
    return f"{c[level, 'done']}/{w}" if w else "-"


def cmd_status(doc=False):
    rows, tot = status_rows()
    levels = [INTRO, "advanced", "masters"]
    head = ("| Subject | Entry level | Upper division | Master's | Recorded by Hadley from the new text |\n"
            "|---|---:|---:|---:|---:|")
    lines = [head]
    for title, c in rows:
        nar = sum(c[lv, "narrated"] for lv in levels)
        done = sum(c[lv, "done"] for lv in levels)
        lines.append(f"| {title} | {cell(c, INTRO)} | {cell(c, 'advanced')} | {cell(c, 'masters')} | {nar}/{done} |")
    nar = sum(tot[lv, "narrated"] for lv in levels)
    done = sum(tot[lv, "done"] for lv in levels)
    written = sum(tot[lv, "written"] for lv in levels)
    lines.append(f"| **All** | **{cell(tot, INTRO)}** | **{cell(tot, 'advanced')}** | **{cell(tot, 'masters')}** | **{nar}/{done}** |")
    table = "\n".join(lines)
    summary = f"{done} of {written} written lessons meet standard {STANDARD}."
    print(summary + "\n\n" + table)
    if doc:
        path = os.path.join(REPO, "docs", "REWRITE_STATUS.md")
        with open(path, encoding="utf-8") as f:
            text = f.read()
        a, b = "<!-- progress:start -->", "<!-- progress:end -->"
        if a not in text or b not in text:
            sys.exit(f"{path} has no progress markers")
        new = text.split(a)[0] + a + f"\n{summary} Cells are lessons at the standard / lessons written.\n\n{table}\n" + b + text.split(b)[1]
        with open(path, "w", encoding="utf-8") as f:
            f.write(new)
        print(f"\nwrote {os.path.relpath(path, REPO)}")


def level_keys(subject_id, level):
    """(key, markdown path) of every written lesson of one level of a subject."""
    subject = load(subject_id)
    out = []
    for path, mod, lvl in subject["_groups"]:
        if lvl != level:
            continue
        for ls in mod["lessons"]:
            md_path = os.path.join(CONTENT, subject_id, "lessons", *path, ls["id"] + ".md")
            if os.path.exists(md_path):
                out.append(("/".join([subject_id, *path, ls["id"]]), md_path))
    return out


def cmd_done(subject_id, level):
    """Exit 0 when every written lesson of the level meets the standard."""
    level = {"entry": INTRO, "ud": "advanced", "ms": "masters"}.get(level, level)
    prov = provenance(subject_id)[1].get("lessons", {})
    keys = level_keys(subject_id, level)
    left = [k for k, _p in keys if not at_standard(prov.get(k))]
    print(f"{subject_id} {level}: {len(keys) - len(left)} of {len(keys)} at standard")
    return 0 if keys and not left else 1


def cmd_ready(subject_id, level):
    """Top-level module numbers (as tts.py --modules takes them) of the level whose written lessons all meet the standard."""
    level = {"entry": INTRO, "ud": "advanced", "ms": "masters"}.get(level, level)
    subject = load(subject_id)
    prov = provenance(subject_id)[1].get("lessons", {})
    top = {m["id"]: i for i, m in enumerate(subject["modules"], 1)}
    state = {}
    for path, mod, lvl in subject["_groups"]:
        if lvl != level:
            continue
        for ls in mod["lessons"]:
            md_path = os.path.join(CONTENT, subject_id, "lessons", *path, ls["id"] + ".md")
            if os.path.exists(md_path):
                ok = at_standard(prov.get("/".join([subject_id, *path, ls["id"]])))
                state[top[path[0]]] = state.get(top[path[0]], True) and ok
    print(",".join(str(n) for n in sorted(state) if state[n]))
    return 0


def cmd_paths():
    """Repo-relative paths of every lesson at the standard, with the provenance files (for `git add`)."""
    for sid in SUBJECTS:
        path, prov = provenance(sid)
        lessons = prov.get("lessons", {})
        hit = False
        for level in (INTRO, "advanced", "masters"):
            for key, md_path in level_keys(sid, level):
                if at_standard(lessons.get(key)):
                    print(os.path.relpath(md_path, REPO))
                    hit = True
        if hit:
            print(os.path.relpath(path, REPO))


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        sys.exit(__doc__)
    cmd, rest = a[0], a[1:]

    def opt(name):
        if name in rest:
            i = rest.index(name)
            value = rest[i + 1]
            del rest[i:i + 2]
            return value
        return None

    def flag(name):
        if name in rest:
            rest.remove(name)
            return True
        return False
    if cmd == "list" and len(rest) == 1:
        return cmd_list(rest[0])
    if cmd == "packet" and len(rest) == 2:
        return cmd_packet(*rest)
    if cmd == "lint":
        fix, quiet = flag("--fix"), flag("--quiet")
        if len(rest) == 2:
            return cmd_lint(rest[0], rest[1], fix, quiet)
    if cmd == "accept":
        writer, verifier = opt("--writer"), opt("--verifier")
        if len(rest) == 2 and writer and verifier:
            return cmd_accept(rest[0], rest[1], writer, verifier)
    if cmd == "status":
        return cmd_status(flag("--doc"))
    if cmd == "done" and len(rest) == 2:
        return cmd_done(*rest)
    if cmd == "ready" and len(rest) == 2:
        return cmd_ready(*rest)
    if cmd == "paths" and not rest:
        return cmd_paths()
    sys.exit(__doc__)


if __name__ == "__main__":
    sys.exit(main())
