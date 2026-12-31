#!/bin/sh
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1; T=${T:-$(mktemp -d)}
g++ -O2 -o $T/final ../../../notes/proofs/check_long_stretches_fresh/final.cpp
python3 oddrow.py
go(){ rm -f $T/t.*; python3 tree.py $1 5 $2 56000 1.2 $T/t $3 $4 && [ -f $T/t.bin ] && $T/final $T/t; }
for s in $(seq 1 10); do go $s $((3+s%4)) 1 $((s%3)); done
for s in $(seq 11 16); do go $s $((3+s%3)) 2 $((s%2)); done
# the giving out of leaves alone (Lemma 3), 300 shapes with 3 to 12 leaves
for s in $(seq 1 300); do python3 tree.py $s 5 $((3+s%10)) 9000 1.2 LEMMA 1 $((s%3)); done | sort | uniq -c
true
