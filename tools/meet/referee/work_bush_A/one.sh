#!/bin/bash
# one bush: try a few search budgets; accept only what ref's own replay accepts
h="$1"; f=out/o.$$; r=open
for cfg in "20 2 4 20 1000 12" "24 3 4 20 1000 20" "26 2 5 40 3000 60"; do set -- $cfg
 if RT=$2 DM=$3 TR=$4 LIM=$5 TX=4 T=$6 OMP_NUM_THREADS=1 timeout 200 out/spine $f $1 255 "()" "$h" >/dev/null 2>&1; then
  if ./ref replay $f > $f.r && ./ref words $f 24 >> $f.r && ./ref rand $f 40 300 3 >>$f.r; then r="HOLDS N=$1 r=$2 $(grep -c '^  from' $f.r) sets; $(grep '^replay' $f.r)"; break; else r="REF-REJECTS $(grep WRONG $f.r)"; fi; fi; done
echo "$h $r"; rm -f $f $f.r
