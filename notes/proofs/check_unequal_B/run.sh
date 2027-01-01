#!/bin/sh
# From the repository root: sh notes/proofs/check_unequal_B/run.sh   (two threads, about ten minutes, below 3 GB; big files go to a temporary folder)
cd "$(dirname "$0")" || exit 1
export PYTHONDONTWRITEBYTECODE=1
T="${TMPDIR:-/tmp}/unequal_B"; mkdir -p "$T/one" "$T/two" || exit 1
g++ -O2 -std=c++17 -o "$T/final" final_graceful.cpp && g++ -O2 -std=c++17 -o "$T/wall" wall.cpp || exit 1
python3 skolem.py; python3 heights.py
one() { timeout 400 python3 whole_skolem.py "$@" "$T/$D" && "$T/final" "$T/$D"; }
( D=one; "$T/wall" 1000000 1
  one 243 81 7 4 14 Y 1; one 243 81 9 4 16 M 11; one 243 81 9 4 16 M 12; one 243 81 9 4 16 M 13
  export HIGH=5; one 243 81 9 4 22 M 31; one 243 81 9 4 22 M 32 ) > "$T/one.log" 2>&1 &
( D=two; export HIGH=2.2 LOW=14
  one 243 27 12 3 20 Y 22; one 729 81 16 4 14 Y 41; LOW=16; one 729 243 14 4 14 Y 51 ) > "$T/two.log" 2>&1 &
wait; cat "$T/one.log" "$T/two.log"
