#!/bin/sh
# Rebuild and rerun the unit-step measurement (n = 9..14). n=14 takes ~6 min and ~2-3 GB.
set -e
g++ -O2 -march=native -o unitstep unitstep.cpp
for n in 9 10 11 12 13 14; do ./unitstep $n u$n 2> u$n.log; cat u${n}_summary.txt; done
for n in 12 13 14; do python3 describe.py u${n}_unbuildable.txt sk > u${n}_unbuildable_described.txt; done
