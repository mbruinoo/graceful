#!/bin/sh
# Rebuild every output in transfer/ (python3, g++).  Run from this directory.  Total a few minutes.
set -e
g++ -O2 -o peel peel.cpp
python3 xcheck.py                                   # peel engine vs brute force (400 placements, m <= 9)
python3 d4.py 300 100 300 1 mix   > d4_mix.out      # E1 diameter 4, H-H chain, 100-305 vertices
python3 d4.py 300 100 300 2 small > d4_small.out
python3 d4.py 300 100 300 3 big   > d4_big.out
python3 tstep.py 8 > tstep8.out                     # E2 every single transfer on buildable placements m <= 8
python3 safe.py 10                                  # diamond-lemma consequence, m <= 10
python3 inter.py 400 7 > inter.out                  # E3 chain intermediates, pair by pair
python3 inter2.py 100                               # E4 local removability before/after
python3 classes.py 300                              # E6 NEST classes
python3 cond_band.py 12 > cond_band.out             # E7 band transfers + NEST/OUTER, m <= 12
python3 d4rand.py 500 40 12 1; python3 d4rand.py 500 8 6 2; python3 d4rand.py 300 80 20 3   # E8 (~1 min)
python3 orient.py 300                               # E9
python3 d5.py 100 40 100 5 > d5_mid.out             # E10 diameter 5, 40-97 vertices (~2 min)
