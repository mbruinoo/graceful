#!/bin/sh
# Referee A, Theorem G. About 6 minutes, one thread. Needs python3, networkx, g++.
set -e
cd "$(dirname "$0")"
B=$(mktemp -d)
python3 starts_A.py all 15            # section 3: every tree on <= 15 nodes with >= 5 piles, every admissible choice
python3 starts_A.py random 40000 1    # section 3: larger trees with W placed near v
g++ -O2 -o "$B/near_dab" near_dab.cpp
"$B/near_dab" 24 > "$B/near.out"      # D(a,b) with a few extra leaves, N <= 24
grep -v '^fail D\|^--' "$B/near.out"
python3 two_left.py                   # the two trees the search above leaves undecided
rm -rf "$B"
