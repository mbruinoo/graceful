#!/bin/sh
# sh run.sh DIR : all programs of this referee (about 4 minutes on 4 cores). Nothing is read from anybody's tables.
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/lob_onB}; mkdir -p $D
for f in tables jump brute build s1; do g++ -O2 -march=native -std=c++17 -pthread -o $D/$f $f.cpp; done
python3 room_exact.py                                      # section 6, needs numpy and scipy
$D/jump; for C in 32 23 22 21; do $D/tables $C 4 | tail -1; done
$D/brute 12 1 & $D/brute r 20 32 32 & $D/brute r 20 23 23 & $D/s1 20 1 5 19 & wait
for a in "opp 40 11 32" "opp 40 12 32" "steep 40 13 32" "steep 40 14 32"; do $D/build $a & done; wait
for a in "opp 35 21 23" "opp 35 22 23" "steep 35 23 23" "one 35 24 17"; do $D/build $a & done; wait
for C in 32 23; do for s in 0 1 2 3; do $D/build tree 0 $s $C & done; wait; done
