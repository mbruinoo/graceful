#!/bin/bash
# every three-legged spider with nmin <= n <= nmax vertices; prints those not reached and the count
for n in $(seq $1 $2); do
  tot=0; miss=""
  for a in $(seq 1 $n); do for b in $(seq $a $n); do c=$((n-1-a-b)); [ $c -ge $b ] || continue
    tot=$((tot+1)); r=$(./spiderbuild $a $b $c $3 | sed 's/.*labellings \([0-9]*\).*/\1/'); [ "$r" = 0 ] && miss="$miss ($a,$b,$c)"
  done; done
  echo "n=$n: $tot spiders, not reached:$miss"
done
