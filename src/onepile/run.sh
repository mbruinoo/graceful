#!/bin/sh
# Rebuild everything behind notes/one_pile.md.  One thread, about 25 minutes in all.
set -e
D=$(cd "$(dirname "$0")" && pwd); B=${1:-${TMPDIR:-/tmp}/onepile}; mkdir -p "$B"
python3 "$D/height3.py"
python3 "$D/gadgets.py"
for p in leastM anneal gadget split; do g++ -O2 -std=c++17 -include array -include algorithm -o "$B/$p" "$D/$p.cpp"; done
timeout 400 "$B/leastM" 16 || true          # s <= 13 in a few minutes; s = 14 does not finish in time
"$B/anneal" 4
for k in 2 3 4 5 6; do "$B/gadget" $k; done  # closure: none up to 5 edges, found at 6
for k in 4 5 6 7; do "$B/split" $k 0.005 0.8 0.05 0.06; done   # split: 6 edges serve 381 of 480 samples, 7 serve all
