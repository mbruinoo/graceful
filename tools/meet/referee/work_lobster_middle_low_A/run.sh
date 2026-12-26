#!/bin/sh
# sh run.sh DIR     referee A's programs for notes/proofs/lobster_middle_low.md.  Nothing here uses the writer's code; jumpnum.py reads jump.txt, cmp_empty.py reads the writer's tables (TABLES=...).
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/low_A}; mkdir -p "$D"; C="g++ -O3 -march=native -std=c++20 -pthread -w"
python3 roomown.py; python3 jumpnum.py ../../../../notes/proofs/check_lobster_middle/jump.txt; python3 seven.py
for f in endown short sec3 lemmaA nine empty; do $C -o "$D/$f" $f.cpp; done
if [ -n "$FULL" ]; then "$D/endown" H 0 25 34; "$D/endown" L 1 18 34; exit; fi    # both end tables in full: about 10 minutes on 4 cores; every line must say OPEN 0
"$D/endown" H 0 12 34; "$D/endown" H 19 25 34; "$D/endown" L 1 10 34; "$D/endown" L 18 18 34
"$D/lemmaA" 12; "$D/nine" 9 7
"$D/sec3" 32 64 90 3000 1; AIM=1 "$D/sec3" 32 120 190 130 4; AIM=2 "$D/sec3" 32 90 150 220 11
"$D/short" 32 1000000 3
"$D/empty" 5 > "$D/empty.txt"; [ -z "$TABLES" ] || python3 cmp_empty.py "$TABLES" "$D/empty.txt"
