#!/bin/sh
# Usage: sweepg.sh m bmax l1 l2 ...  : b in [2,bmax] with no top block for legs (l1,...,b) at offset m (own_tb, 600 s cap).
m=$1; bmax=$2; shift 2; legs="$*"; fail=""; to=""
b=2; while [ $b -le $bmax ]; do
  r=$(timeout 600 ./own_tb $m $legs $b | head -1 | cut -c1-5)
  [ "$r" = "UNSAT" ] && fail="$fail $b"; [ -z "$r" ] && to="$to $b"; b=$((b+1)); done
echo "m=$m ($legs, b), b<=$bmax: no block at b =$fail ; timeouts:$to"
