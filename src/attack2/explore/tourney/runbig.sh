#!/bin/bash
# runbig.sh : heuristic builds of big.txt for the survivors, 20 s cap per tree, 4 in parallel
for c in "ANY LD" "BFSF LD" "BFSF D" "DPE D" "DEEP LD" "DEEP D"; do
  set -- $c
  ./bigsearch $1 $2 20 < big.txt > big_$1_$2.out 2>&1 &
  while [ $(jobs -r | wc -l) -ge 4 ]; do sleep 1; done
done
wait
