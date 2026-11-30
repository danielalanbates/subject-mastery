#!/bin/bash
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
#
# Upload a verified build's recordings to the Cloudflare Pages project `subjectmastery-audio`.
# batesai.org serves them at /subjectmastery/audio/<lesson key>.mp3 through the website's
# functions/subjectmastery/audio/[[path]].js (Range + edge cache). Run this BEFORE staging data that
# marks new lessons hasAudio into the website repo.
#   SM_BUILD=~/Downloads/<build> tools/deploy_audio.sh <verified dist>
set -euo pipefail
cd "$(dirname "$0")/.."
DIST="${1:?usage: tools/deploy_audio.sh <verified dist>}"
B="${SM_BUILD:?set SM_BUILD to the build workspace}"
H="$B/audio-host"
[ -d "$DIST/audio" ] || { echo "no audio/ in $DIST" >&2; exit 1; }
rm -rf "$H"; mkdir -p "$H"
cp site-integration/audio-host/{_headers,index.html,robots.txt,404.html} "$H/"
cp -cR "$DIST/audio" "$H/audio"          # APFS clones: no extra disk
n=$(find "$H/audio" -name '*.mp3' | wc -l | tr -d ' ')
echo "uploading $n recordings"
(cd "$B" && npx --yes wrangler pages deploy "$H" --project-name=subjectmastery-audio --branch=main --commit-dirty=true)
python3 - "$DIST" <<'PY'
import concurrent.futures, glob, json, sys, urllib.request
dist = sys.argv[1]
keys = [j["audio"] for j in (json.load(open(f)) for f in glob.glob(dist + "/data/lessons/**/*.json", recursive=True)) if j.get("audio")]
def head(a):
    req = urllib.request.Request("https://subjectmastery-audio.pages.dev/" + a, method="HEAD",
                                 headers={"User-Agent": "subject-mastery-deploy-check/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status == 200 and r.headers.get("content-type") == "audio/mpeg"
    except Exception:
        return False
with concurrent.futures.ThreadPoolExecutor(12) as ex:
    ok = list(ex.map(head, keys))
bad = [k for k, o in zip(keys, ok) if not o]
print(f"verified {len(keys) - len(bad)}/{len(keys)} recordings on the audio host")
sys.exit(1 if bad else 0)
PY
