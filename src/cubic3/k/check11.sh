#!/bin/sh
# All eleven letters (the full fork k included): the whole class of ../THREE_STEPS.md from rows11.txt.xz alone: no scratch
# store.  About 8 minutes on 4 cores, under 1 GB (most of it the Python small-tree check).  sh src/cubic3/k/check11.sh
set -e
S=$(cd "$(dirname "$0")" && pwd); C="$S/.."; A=eabcdfghijk
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
xz -dc "$S/rows11.txt.xz" > "$W/rows"
for p in small walk indep; do g++ -O3 -march=native -pthread -std=c++17 -o "$W/$p" "$C/$p.cpp"; done
"$W/small" 22                                             # every tree of at most 22 nodes, complete search
python3 -I "$C/check.py" rows "$W/rows" | tail -1         # every row from the definition
Q0=16 "$W/walk" $A "$W/rows"                              # every word
"$W/indep" $A "$W/rows"                                   # every word, second program
python3 -I "$C/check.py" build 1000 1000 $A "$W/rows"     # 1,000 whole trees built from the rows and tested
python3 -I "$C/check.py" small 22 $A "$W/rows"            # small trees by the second route
