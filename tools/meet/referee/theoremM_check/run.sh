#!/bin/sh
# Referee A's programs for Theorem M. Python 3, no packages, one thread.
# sh run.sh          about a minute: the shapes with parity ignored, and the shift of route C
# sh run.sh parity   also 45 minutes of slices of the parity runs (each command below 9 minutes)
cd "$(dirname "$0")" || exit 1
for m in A B2 B3; do python3 -I shapes.py $m n any; done
python3 -I shift.py
if [ "$1" = parity ]; then
  out=$(mktemp); sh parts_w.sh 200 45 "$out"; cat "$out"
fi
