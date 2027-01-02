#!/bin/sh
# Checks for notes/zero_giant_piles.md. About 40 minutes, one thread, no binaries. Needs networkx for the exhaustive parts.
set -e; cd "$(dirname "$0")"
for n in 3 4 5 6; do python3 -B three.py all $n 8; done
python3 -B three.py 100 7; python3 -B three.py 300 8
python3 -B three.py linear 300 1
for n in 3 4 5 6 7; do python3 -B two.py all $n 1; done
python3 -B two.py all 8 1 0 2; python3 -B two.py all 8 1 1 2
python3 -B two.py 2500 2; python3 -B two.py 2500 5
python3 -B leaves.py 13 24
