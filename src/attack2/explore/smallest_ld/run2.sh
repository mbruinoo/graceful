#!/bin/bash
# usage: run2.sh n OUTDIR [P=2]  -- fast randomised L+D search (HEUR 4, 1 s cap, W=1000) on all trees on n vertices,
# split round-robin into P parallel parts. Writes OUTDIR/all{n}_{k}.sum (status counts, total time) and .left (not built).
n=$1; D=$2; P=${3:-2}; H=$(dirname $0)
for k in $(seq 0 $((P-1))); do
  ( python3 $H/gen_part.py $n $k $P | $H/ldsearch 1 1000 4 | awk -v L=$D/all${n}_$k.left '{c[$5]++; split($6,a,"="); t+=a[2]; if ($5!="status=built") print > L}
      END {for (s in c) print c[s], s; print "sumtime", t}' > $D/all${n}_$k.sum ; touch $D/all${n}_$k.left ) &
done; wait
