#!/bin/sh
# runbig.sh: step 3 sweep (WRITEUP section 4). Expected (written before the run): 30 dots random <= 25%, caterpillars
# >= 80%, spiders and T(a,b,L) 30-60%, lobsters ~20%; 50 dots about half of that; 100 dots near 0 except caterpillars.
# The two-step score is slow on trees with big stars, so T(a,b,L) and lobsters at 50 use 10 trees and a time cap.
for F in rand cat spider tab lob; do for C in u i g; do ./greedy S2C $C $F 30 20 1; done; done
for F in rand cat spider; do for C in u i g; do ./greedy S2C $C $F 50 20 1; done; done
for F in tab lob; do for C in u i g; do timeout 1200 ./greedy S2C $C $F 50 10 1; done; done
for F in rand cat spider tab lob; do for C in u i g; do timeout 900 ./greedy SC $C $F 100 10 1; done; done
for C in d u; do FINALBAND=1 ./greedy S2C $C rand 30 20 1; FINALBAND=1 ./greedy S2C $C rand 50 20 1; FINALBAND=1 ./greedy SC $C rand 100 10 1; done
for c in u d; do for s in PSC pSC SCP SCp NSC SNC LSC HSC SCN SCL SCH GPSC; do ./greedy $s $c rand 30 40 2; done; done
for F in rand spider tab; do for c in wnim uwnim; do ./greedy S2C $c $F 30 20 1; done; done
for c in g i d u; do ./greedy S2C $c rand 30 20 1; done      # mean_short column
