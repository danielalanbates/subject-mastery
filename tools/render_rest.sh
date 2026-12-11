#!/bin/bash
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
#
# Render narration for the given subjects with one engine process, only while free disk is at least
# SM_MIN_FREE_GB (default 8). tts.py skips finished lessons and stops itself near 9.5 GB; this
# wrapper waits for space and resumes it. Gives up after SM_RENDER_HOURS (default 6) hours.
# Arguments go straight to tts.py, so "--voice <id>" picks a voice from pipeline/voices.json.
#   SM_BUILD=<workspace> SM_PIPER_PYTHON=<venv>/bin/python tools/render_rest.sh [--voice <id>] <subject>...
set -u
cd "$(dirname "$0")/.."
B="${SM_BUILD:?set SM_BUILD to the build workspace}"
export SM_VOICES_DIR="${SM_VOICES_DIR:-$B/voices}" SM_AUDIO_ROOT="${SM_AUDIO_ROOT:-$B/audio}" \
       SM_TMP_DIR="${SM_TMP_DIR:-$B/tmp}" SM_LOGS_DIR="${SM_LOGS_DIR:-$B/logs}"
MIN="${SM_MIN_FREE_GB:-9}"   # tts.py stops itself at 9.0 GB; never start it below that
deadline=$(( $(date +%s) + ${SM_RENDER_HOURS:-6}*3600 ))
while [ "$(date +%s)" -lt "$deadline" ]; do
  free=$(df -g / | awk 'NR==2{print $4}')
  if [ "$free" -lt "$MIN" ]; then sleep 60; continue; fi
  full=$(nice -n 19 python3 -B pipeline/tts.py "$@" 2>&1 | tee -a "$SM_LOGS_DIR/render-rest.out")
  out=$(echo "$full" | tail -2)
  # A disk-floor stop also prints "tts end", so check the whole run, not just the last lines.
  if echo "$full" | grep -q "STOP: free disk"; then sleep 120; continue; fi
  echo "$out" | grep -q "tts start: 0 of" && { echo "DONE: nothing left"; exit 0; }
  echo "$out" | grep -q "tts end" && { echo "DONE: $out"; exit 0; }
  echo "FAILED: $out"; exit 1
done
echo "TIMEOUT"; exit 2
