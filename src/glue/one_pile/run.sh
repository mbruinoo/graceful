#!/bin/sh
# Checks for notes/zero_one_pile.md. About 2 minutes, one thread. "sh run.sh long" adds all rests with 9 nodes (5 minutes more).
set -e
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
T=$(mktemp -d); trap 'rm -r "$T"' EXIT
g++ -O2 -o "$T/closeup" ../zero_finish/closeup.cpp
echo "== Lemmas 2 to 4: sets of branches on one large number, every residue mod 12"; python3 close.py 3000
echo "== Theorem 1: the 82 rows with even branches hung on; the all-even case"; python3 near.py 5 1
echo "== Theorem 2 on random trees, v at distance 2 to 7; then distance 1 with the same program"; python3 far.py 300 1; python3 far.py 100 2 1
echo "== all small rests, v at distance 2 or more"; for n in 4 5 6 7 8; do python3 small.py $n "$T/closeup" all; done
echo "== a lead: a deep branch on another top number"; python3 deeprows.py
if [ "$1" = long ]; then python3 small.py 9 "$T/closeup" all; fi
