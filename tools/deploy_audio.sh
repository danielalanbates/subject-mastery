#!/bin/bash
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
#
# Upload a verified build's recordings to the Cloudflare Pages project `subjectmastery-audio`.
# batesai.org serves them at /subjectmastery/audio/... through the website's
# functions/subjectmastery/audio/[[path]].js (Range + edge cache). John's files sit at
# audio/<lesson key>.mp3, every later voice at audio/v/<voice id>/<lesson key>.mp3 (contract v4).
# A Pages deploy is a whole snapshot, so <verified dist>/audio must hold every recording that
# should stay online, for every voice. Run this BEFORE staging data that names new recordings
# into the website repo.
#   SM_BUILD=<workspace> tools/deploy_audio.sh <verified dist>
set -euo pipefail
cd "$(dirname "$0")/.."
DIST="${1:?usage: tools/deploy_audio.sh <verified dist>}"
B="${SM_BUILD:?set SM_BUILD to the build workspace}"
PROJECT="${SM_AUDIO_PROJECT:-subjectmastery-audio}"
ORIGINS="${SM_AUDIO_ORIGINS:-https://subjectmastery-audio.pages.dev/,https://subjectmastery-audio-2.pages.dev/}"
H="$B/audio-host"
[ -d "$DIST/audio" ] || { echo "no audio/ in $DIST" >&2; exit 1; }
rm -rf "$H"; mkdir -p "$H"
cp site-integration/audio-host/{_headers,index.html,robots.txt,404.html} "$H/"
cp -cR "$DIST/audio" "$H/audio"          # APFS clones: no extra disk
n=$(find "$H/audio" -name '*.mp3' | wc -l | tr -d ' ')
echo "uploading $n recordings to $PROJECT"
(cd "$B" && npx --yes wrangler pages deploy "$H" --project-name="$PROJECT" --branch=main --commit-dirty=true)
python3 - "$DIST" "$ORIGINS" <<'PY'
import concurrent.futures, glob, json, sys, urllib.request
dist = sys.argv[1]
origins = [o.rstrip("/") + "/" for o in sys.argv[2].split(",") if o.strip()]
keys = set()
for f in glob.glob(dist + "/data/lessons/**/*.json", recursive=True):
    j = json.load(open(f))
    if j.get("audio"):
        keys.add(j["audio"])
    keys.update(n["audio"] for n in j.get("narrations") or [] if n.get("audio"))   # every voice, not only the default
keys = sorted(keys)
def head(a):
    for origin in origins:
        req = urllib.request.Request(origin + a, method="HEAD",
                                     headers={"User-Agent": "subject-mastery-deploy-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                if r.status == 200 and r.headers.get("content-type") == "audio/mpeg":
                    return True
        except Exception:
            pass
    return False
with concurrent.futures.ThreadPoolExecutor(12) as ex:
    ok = list(ex.map(head, keys))
bad = [k for k, o in zip(keys, ok) if not o]
print(f"verified {len(keys) - len(bad)}/{len(keys)} recordings across {', '.join(origins)}")
sys.exit(1 if bad else 0)
PY
