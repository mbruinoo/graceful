#!/bin/sh
# Rebuild every output in lobster/ (python3 only). Run from this directory. A few minutes in total
# except e3_100.out (~4 min).
set -e
for N in 30 50 100; do python3 stair.py $N 30 1 2 small | tail -1; python3 stair.py $N 30 2 2 mixed | tail -1; done > stair.out  # E1
python3 walkany.py < e2_input.txt > walkany.out                        # E2: exhaustive on E1 failures
python3 walkrand.py 50 30 1 40 50000 > e3_50.out                       # E3
python3 walkrand.py 100 30 2 40 50000 > e3_100.out                     # E3
python3 readwalk.py 50 8 7 40 50000 > readwalk.out                     # E3 reading
python3 walkrand.py 50 30 3 40 50000 small > e4_50.out                 # E4
python3 walkany.py < e4_hard.txt > e4_hard.out                         # E4 misses, exhaustive
python3 walkrand.py 50 30 4 40 50000 ones > e5_50.out                  # E5
python3 walkrand.py 100 20 5 40 50000 ones > e5_100.out                # E5
python3 walkany.py < e5_none.txt > e5_exh.out                          # E5 misses, exhaustive
cat e5_fail_all.txt | while read l; do echo "$l" | python3 extend.py; done | python3 tocheck.py > e5_timeouts.out  # every seed incl. end-arm spines; 0 timeouts
