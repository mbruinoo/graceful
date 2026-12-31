#!/bin/sh
# From the repository root: sh notes/proofs/check_below_root_B/run.sh   (two threads, about three minutes, below 2 GB; big files go to a temporary folder)
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
T="${TMPDIR:-/tmp}/below_root_B"; mkdir -p "$T/one" "$T/two" || exit 1
g++ -O2 -w -o "$T/final" final.cpp || exit 1
python3 sorting.py; python3 rows.py
one() { python3 whole.py "$@" "$T/$D" && "$T/final" "$T/$D"; }
( D=one
  one 243 27 9 4 12 1; one 243 27 10 4 24 11; one 243 81 6 7 24 12; one 243 81 8 6 24 14; one 243 27 9 3 20 15
  export LONG=1.5; one 243 27 10 3 24 31; LONG=3; one 243 81 6 5 16 35; one 243 81 6 5 16 37 ) > "$T/one.log" 2>&1 &
( D=two
  export SKEW=.3; one 729 81 12 5 12 21; one 729 81 14 6 12 22; one 729 81 11 7 12 23
  export LONG=.5; one 729 81 11 5 10 24 ) > "$T/two.log" 2>&1 &
wait; cat "$T/one.log" "$T/two.log"
