#!/bin/sh
# Coordinator, unit 45: for legs (2^j, b) at offset m, which b have no top block (own_tb, 60 s cap each).
# Usage: own_longleg.sh m j bmax
m=$1; j=$2; bmax=$3; twos=""; i=0; while [ $i -lt $j ]; do twos="$twos 2"; i=$((i+1)); done
fail=""; to=""
b=2; while [ $b -le $bmax ]; do
  r=$(timeout 60 ./own_tb $m $twos $b | head -1 | cut -c1-5)
  [ "$r" = "UNSAT" ] && fail="$fail $b"; [ -z "$r" ] && to="$to $b"
  b=$((b+1)); done
echo "m=$m (2^$j, b), b<=$bmax: no block at b =$fail ; timeouts:$to"
