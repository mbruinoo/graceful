#!/bin/sh
# Rebuild every output in band2/ (python3; bandsat/bigsat need ortools).  Run from this directory.
set -e
python3 deal.py > deal.out                                   # step 1: deal-copies recipes (all not graceful)
for v in "1 3 5 2 6" "4 1 1 6 2" "2 3 4 5 6 1" "6 6 1 1 2 3"; do python3 bandsat.py 1 "$v" - 60; done > bandsat_small.out
# python3 bigsat.py 12 6 3 1,2,6 120 > bigsat.out          # step 2 at k = 12 (slow, ~6 min)
for v in "2" "1 1 2" "2 2 2" "1 3 2" "3 3 4" "1 1 1 1 2" "2 2 2 2 2" "2 2" "1 2 2" "2 4"; do python3 walkbrute.py 1 "$v"; done > walkbrute.out
python3 sweep.py all 7 6 3 > sweep_all.out                   # every multiset k <= 7, sizes <= 6, beta = 0..3: simulate + peel
python3 plancheck.py 10 6 > plancheck.out                    # plan exists, beta = 1, k <= 10, sizes <= 6
python3 countgrid.py 40 > countgrid.out                      # plan from counts only, O, E <= 40
python3 sweep.py rand 7 10,30,60,100 6 20 1,2 > sweep_rand.out   # random large vectors (~1 min)
python3 sweep.py rand 9 30,60,100 30 10 1,3 >> sweep_rand.out    # sizes up to 30 (~3 min)
