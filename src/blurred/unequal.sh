#!/bin/sh
# From the repository root: sh src/blurred/unequal.sh   (two threads; big files go to a temporary folder)
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
T="${TMPDIR:-/tmp}/unequal"; mkdir -p "$T/one" "$T/two" || exit 1
g++ -O2 -w -o "$T/final" ../../notes/proofs/check_below_root_B/final.cpp || exit 1
python3 unequal_wall.py
one() { timeout 170 python3 unequal.py "$@" "$T/$D" && "$T/final" "$T/$D"; }
( D=one; one A 243 243 3 4 30 3 1; one A 243 243 4 4 40 4 2; one A 243 243 4 3 40 4 3; one A 243 243 5 4 50 5 4; HIGH=.6; export HIGH; one A 243 243 5 3 60 6 5 ) > "$T/one.log" 2>&1 &
( D=two; one B 243 81 6 3 40 4 11; one B 243 81 7 4 40 5 12; one B 729 243 6 4 16 4 13; one B 729 243 8 4 16 6 14 ) > "$T/two.log" 2>&1 &
wait; cat "$T/one.log" "$T/two.log"
