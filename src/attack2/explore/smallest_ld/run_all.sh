#!/bin/bash
# usage: run_all.sh n OUTDIR   -- fast randomised L+D search (HEUR 4, 1 s cap) on all trees on n vertices, 4 parts.
# Writes OUTDIR/all{n}_{k}.sum (status counts) and OUTDIR/all{n}_{k}.left (trees not built).
n=$1; D=$2; H=$(dirname $0)
for k in 0 1 2 3; do
  ( python3 $H/gen_part.py $n $k 4 | $H/ldsearch 1 1000 4 | tee >(awk '{print $5}' | sort | uniq -c > $D/all${n}_$k.sum) | grep -v status=built > $D/all${n}_$k.left ) &
done; wait
