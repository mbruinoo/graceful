#!/bin/sh
# Reader B's check of long_arms_short_B_29dec.md. One command: sh notes/proofs/check_long_arms_short_B/run.sh  (4 cores)
set -e
cd "$(dirname "$0")"
python3 count.py
g++ -O2 -std=c++17 -o tables tables.cpp
./tables A > table_A.txt
./tables B > table_B.txt
g++ -O2 -std=c++17 -o piece piece.cpp
T=$(mktemp -d)
for s in 1 2; do python3 check.py 1 600 $s > $T/1_$s & python3 check.py 2 600 $s > $T/2_$s & wait; done
for s in 1 2; do python3 check.py 3 200 $s > $T/3_$s & done
for s in 1 2; do python3 check.py 4 500 $s > $T/4_$s & done; wait
cat $T/*
python3 damage.py
# the second control: the skipping edge aimed one place off in order II must be refused
for m in 1 2 4; do BREAK=1 python3 check.py $m 40 7; done
rm -rf $T piece tables __pycache__
