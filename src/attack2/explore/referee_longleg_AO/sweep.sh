#!/bin/sh
# sweep.sh m bmax l1 .. : b in [2,bmax] with no block for (l1..,b) at offset m
m=$1; bmax=$2; shift 2; fail=""; to=""
b=2; while [ $b -le $bmax ]; do
 r=$(timeout 900 ./tb $m 0 $* $b | cut -c1-5)
 [ "$r" = "UNSAT" ] && fail="$fail $b"; [ -z "$r" ] && to="$to $b"; b=$((b+1)); done
echo "m=$m ($*, b) b<=$bmax: no block at$fail ; timeouts:$to"
