#!/bin/bash
# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
#
# The checks every change must pass, run on this machine (no GitHub compute): player unit tests,
# pipeline tests (ten-minute gate, voices, audio check, normaliser), the content contract and the
# privacy scan. Browser suites are separate (README "Check and build the Mac beta").
#   tools/verify.sh
set -euo pipefail
cd "$(dirname "$0")/.."
export SM_TEST_TMP="${SM_TEST_TMP:-${TMPDIR:-/tmp}/subject-mastery-tests}"
mkdir -p "$SM_TEST_TMP"
echo "== player unit tests"
node --test web/tests/*.test.mjs 2>&1 | grep -E "^ℹ (tests|pass|fail)"
echo "== pipeline tests"
python3 -B -m unittest discover -s pipeline/tests 2>&1 | tail -3
echo "== content contract"
SM_CONTENT_DIR="${SM_CONTENT_DIR:-$PWD/content}" python3 -B pipeline/build.py --check | tail -1
echo "== privacy scan"
scan="$(python3 -B tools/privacy_scan.py . || true)"
echo "$scan" | head -1
if ! echo "$scan" | head -1 | grep -q "; 0 findings"; then
  echo "$scan" | sed -n '3,12p'
  echo "verify: FAILED (privacy scan)" >&2
  exit 1
fi
echo "verify: OK"
