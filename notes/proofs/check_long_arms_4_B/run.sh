#!/bin/sh
# Reader B's check of long_arms_4_B_29dec.md. One command: sh notes/proofs/check_long_arms_4_B/run.sh  (a few minutes, 4 cores)
set -e
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o check check.cpp
T=$(mktemp -d)
# SEED TREES SHAPE MAXJ CAP [MINJ]; shape 0 random, 1 row of junctions, 2 row with free arms outweighed
./check 11 400 0 6 8000      > $T/1 &
./check 12 200 0 12 30000    > $T/2 &
./check 13 100 1 30 40000    > $T/3 &
./check 14 200 2 30 8000     > $T/4 &
wait
./check 15 40 2 30 40000 25  > $T/5 &
./check 16 40 0 30 60000 10  > $T/6 &
wait
cat $T/?
# the tester must refuse a labelling with two places exchanged
for s in 1 2 3 4 5 6 7 8 9 10; do if DAMAGE=1 ./check $s 1 0 4 3000 >/dev/null 2>&1; then echo "DAMAGE NOT NOTICED, seed $s"; exit 1; fi; done; echo "10 damaged labellings, all refused"
rm -rf $T check
