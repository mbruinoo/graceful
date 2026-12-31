#!/bin/sh
# referee A1: everything, a few minutes on 4 threads
D=${TMPDIR:-/tmp}/a1; mkdir -p $D; python3 quick.py; python3 lemma1.py; python3 tab.py > $D/tab.txt; g++ -O2 -o $D/build build.cpp
for a in "3 9007 1e-6" "3 36013 1e-7" "4 27011 1e-7" "4 108017 1e-8" "5 81013 1e-7"; do for m in 0 1; do $D/build $D/tab.txt $a $m; done; done
