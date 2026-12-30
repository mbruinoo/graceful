#!/bin/sh
# Passes only if the check passes AND the control fails (exit 1 with a FAIL line).
cd "$(dirname "$0")" || exit 2
python3 -B check.py || { echo "CHECK FAILED"; exit 1; }
echo "--- control (must fail)"
out=$(python3 -B check.py --control); rc=$?
echo "$out"
if [ "$rc" = 1 ] && echo "$out" | grep -q '^FAIL: a labelling exists at L=1'; then
  echo "control failed as it should"; echo "ALL PASSED"
else
  echo "CONTROL DID NOT FAIL"; exit 1
fi
