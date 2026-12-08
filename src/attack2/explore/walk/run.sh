#!/bin/sh
# Rebuild every output in this directory (python3 only; total about 2 minutes, sweeps at n = 200 ~5 min).
set -e
python3 check_queue.py 3000 1                       > check_queue.out   # [E1] queue model + ruler form vs Lemma IC replay
for f in lobster spider general; do python3 sweep.py $f 50 20 1 | tail -1; done > sweep50.out   # [E2]
for S in 1 2 3; do for f in lobster spider general; do CONST=$S python3 sweep.py $f 50 20 2 | tail -1; done; done > sweep_const.out  # [E3]
python3 spider_eq.py                                > spider_eq.out     # [E3] uniform spiders, lazy builder
python3 mtest.py general 50 10 1                    > multirun50.out    # [E4] greedy multi-run (stuck)
for n in 50 100 200; do for f in lobster spider general; do python3 sweep.py $f $n 12 5 > sw_${f}_$n.out; done; done   # [E5]
python3 lobper.py                                   > lobper.out        # [E8] one-sided priorities: nothing
python3 strand.py uniform                           > strand_uniform.out   # [E7]
python3 strand.py check 400 1                       > strand_check.out     # [E7]
for n in 50 100 200; do python3 lobster2.py $n 80 3 cond; done > lobster_cond.out     # [E11]
for n in 50 100 200; do python3 lobster2.py $n 80 4 arb; done  > lobster_arb.out
EVEN=0 python3 lobster2.py 100 80 5 cond            > lobster_oddL.out
for n in 100 200; do python3 mtest.py general $n 8 3 | tail -1; python3 mtest.py lobster $n 8 3 | tail -1; done > multirun_big.out  # [E12]
python3 strand_sizes.py                             > strand_sizes.out  # [E13]
python3 show.py                                     > show.out
