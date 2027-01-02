#!/bin/sh
# Checks for notes/zero_many_piles.md. About 8 minutes, one thread. The binary goes to a temporary folder.
set -e; cd "$(dirname "$0")"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 -B gadgets.py
python3 -B leaf.py
python3 -B build.py 1000 8
python3 -B build.py 100 6 14
g++ -O2 -o "$T/tp" two_piles.cpp
"$T/tp" 3 20 27 3
for r in 4 5 6; do "$T/tp" $r 20 50 3; done
"$T/tp" 7 24 27 3; "$T/tp" 8 24 25 3
