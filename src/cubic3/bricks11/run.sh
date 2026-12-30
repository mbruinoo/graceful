#!/bin/sh
# BRICKS11 checks. One command: sh src/cubic3/bricks11/run.sh  (4 threads)
set -e
cd "$(dirname "$0")"
for f in table check8 check9; do g++ -O2 -std=c++17 -pthread -o $f $f.cpp 2>/dev/null; done
./table
T=$(mktemp -d)
# 43.8: SEED TREES SHAPE MAXJ CAP [MINJ]
./check8 11 400 0 6 3000     > $T/1 &
./check8 12 200 0 12 8000    > $T/2 &
./check8 13 40 1 12 8000    > $T/3 &
./check8 14 100 2 12 3000    > $T/4 &
wait
./check9 1 1500 > $T/5 &
./check9 2 1500 > $T/6 &
CONTROL=noshift ./check8 21 100 0 4 2000 > $T/7 &
CONTROL=swap ./check8 22 100 0 4 2000 > $T/8 &
wait
CONTROL=noshift ./check9 3 300 > $T/9
DZERO=1 ./check8 31 300 0 6 3000 > $T/a
cat $T/?
rm -rf $T table check8 check9
