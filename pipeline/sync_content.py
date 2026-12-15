#!/usr/bin/env python3
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""
sync_content.py - copy content/ between the Drive repo and a local working mirror.

Why: Google Drive for desktop sometimes blocks read() on a file for minutes while it
syncs it (observed 2026-10-02 on content/catalog.json and content/economics/subject.json).
A blocked read hangs an unattended writing run forever, so long runs work on a local
mirror (SM_CONTENT_DIR) and this script moves files with timeouts and retries.

    python3 sync_content.py pull    # repo content/  -> ~/Downloads/subject-mastery-build/work/content
    python3 sync_content.py push    # local mirror   -> repo content/  (only changed files)
    python3 sync_content.py status  # list files that differ
    python3 sync_content.py push economics biology   # only these subject folders (or files) under content/
    python3 sync_content.py push --force economics   # take the source side even where both changed

Three-way: the hash of every file at the last sync is kept in the build dir, so a file that changed only on
the destination side (for example a lesson fixed in a GitHub pull request) is kept, not overwritten by the
older copy, and a file that changed on both sides is reported and left alone. push never deletes.
"""
import hashlib
import json
import os
import subprocess
import sys
import time

from subjects import BUILD, REPO_FIXED

# Set SM_REPO_CONTENT when syncing a Downloads mirror into a Drive checkout.
REPO_CONTENT = os.environ.get("SM_REPO_CONTENT") or os.path.join(REPO_FIXED, "content")
WORK_CONTENT = os.environ.get("SM_WORK_CONTENT") or os.path.join(BUILD, "work", "content")
MANIFEST = os.path.join(BUILD, "sync_manifest.json")
TIMEOUT = 60  # seconds per file operation
SKIP = {".DS_Store"}


def _run(cmd):
    """Run with a hard timeout; returns (ok, output). A Drive stall becomes a retryable failure."""
    try:
        p = subprocess.run(cmd, capture_output=True, timeout=TIMEOUT)
        return p.returncode == 0, p.stdout
    except subprocess.TimeoutExpired:
        return False, b""


def _hash(path):
    ok, out = _run(["shasum", "-a", "256", path])
    return out.split()[0].decode() if ok and out else None


def _files(root):
    for d, _, fs in os.walk(root):
        for f in fs:
            if f in SKIP or f.endswith(".tmp"):
                continue
            full = os.path.join(d, f)
            yield os.path.relpath(full, root)


def decide(src_hash, dst_hash, base, first_sync):
    """What to do with a file that differs: "copy", "keep" (only the destination changed) or "clash"."""
    if dst_hash is None or first_sync or dst_hash == base:
        return "copy"
    return "keep" if src_hash == base else "clash"


def diff(src, dst, manifest):
    """[(rel, action, source hash)] for differing files; identical files are recorded in the manifest."""
    out, first = [], not manifest
    for rel in sorted(_files(src)):
        a, b = os.path.join(src, rel), os.path.join(dst, rel)
        ha = _hash(a)
        hb = _hash(b) if os.path.exists(b) else None
        if ha and ha == hb:
            manifest[rel] = ha
        else:
            out.append((rel, decide(ha, hb, manifest.get(rel), first), ha))
    return out


def load_manifest():
    try:
        with open(MANIFEST) as f:
            return json.load(f)
    except (OSError, ValueError):
        return {}


def save_manifest(manifest):
    os.makedirs(os.path.dirname(MANIFEST), exist_ok=True)
    with open(MANIFEST + ".tmp", "w") as f:
        json.dump(manifest, f, sort_keys=True)
    os.replace(MANIFEST + ".tmp", MANIFEST)


def copy(src, dst, rels, retries=5):
    failed = []
    for rel in rels:
        a, b = os.path.join(src, rel), os.path.join(dst, rel)
        os.makedirs(os.path.dirname(b), exist_ok=True)
        for attempt in range(retries):
            ok, _ = _run(["cp", "-p", a, b + ".synctmp"])
            if ok:
                ok, _ = _run(["mv", "-f", b + ".synctmp", b])
            if ok and _hash(a) == _hash(b):
                break
            time.sleep(10 * (attempt + 1))
        else:
            failed.append(rel)
    return failed


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "pull":
        src, dst = REPO_CONTENT, WORK_CONTENT
    elif cmd in ("push", "status"):
        src, dst = WORK_CONTENT, REPO_CONTENT
    else:
        raise SystemExit(__doc__)
    args = [x for x in sys.argv[2:] if x != "--force"]
    force = "--force" in sys.argv[2:]
    manifest = load_manifest()
    changes = diff(src, dst, manifest)
    only = [a.rstrip("/") for a in args]
    if only:
        changes = [c for c in changes if any(c[0] == o or c[0].startswith(o + "/") for o in only)]
    rels = [rel for rel, action, _h in changes if action == "copy" or (force and action == "clash")]
    print(f"{cmd}: {len(rels)} file(s) to copy ({src} -> {dst})")
    for rel, action, _h in changes:
        if rel not in rels:
            print("   KEPT (newer at the destination)" if action == "keep" else "   CLASH (changed on both sides)", rel)
    if cmd == "status":
        for r in rels:
            print("  ", r)
        return
    failed = copy(src, dst, rels)
    for rel, _action, _h in changes:
        if rel in rels and rel not in failed:
            # What landed, not what was hashed earlier: a running writer can change the source in between.
            manifest[rel] = _hash(os.path.join(dst, rel))
    save_manifest(manifest)
    print(f"{cmd}: copied {len(rels) - len(failed)}, failed {len(failed)}")
    for r in failed:
        print("   FAILED", r)
    clashes = any(action == "clash" for _r, action, _h in changes) and not force
    sys.exit(1 if failed or clashes else 0)


if __name__ == "__main__":
    main()
