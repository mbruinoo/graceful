#!/bin/sh
# Rebuild the outputs in lobster2/ (python3 + networkx). Run from this directory.
set -e
python3 gwalk.py 300000 < ../lobster/e5_fail_all.txt > f1.out              # F1 (spine seed; 3 of 4)
SEEDS=rich python3 sweep.py 0 0 0 1000000 ones all f4_hard.txt > f4.out     # F4 hard case
python3 single.py 0 0 0 5000000 ../lobster/e5_fail_all.txt > f8_fail4.out  # all 4 from ONE vertex (~1 min)
python3 rook.py 50 30 1 > z_50.out; python3 rook.py 100 30 1 > z_100.out; python3 rook.py 200 30 1 > z_200.out   # F6 (~5 min)
for N in 50 100 200; do python3 stairdp.py $N 30 1 big; python3 stairdp.py $N 30 1 rand; done > stairdp.out      # F13
python3 single.py 50 20 3 200000 > f8_50.out; python3 single.py 100 10 3 200000 > f8_100.out                       # F8 (~4 min)
python3 gtree.py 1000000 < f11_in.txt > f11.out                                                                   # F11 (slow)
