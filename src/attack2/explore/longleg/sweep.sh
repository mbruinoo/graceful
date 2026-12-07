#!/bin/sh
# For legs (2^j, b) at offset m: list the b in [2, bmax] with no top block (own_tb, 600 s cap; timeouts listed),
# cross-checking every UNSAT with the independent enumerator enum2 (count 0).  Usage: sweep.sh m j bmax
m=$1; j=$2; bmax=$3; twos=""; i=0; while [ $i -lt $j ]; do twos="$twos 2"; i=$((i+1)); done
fail=""; to=""; mism=""
b=2; while [ $b -le $bmax ]; do
  r=$(timeout 600 ./own_tb $m $twos $b | head -1 | cut -c1-5)
  if [ "$r" = "UNSAT" ]; then fail="$fail $b"
     c=$(timeout 600 ./enum2 $m 0 $b $twos | tail -1)
     [ "$c" = "count 0" ] || mism="$mism $b($c)"
  fi
  [ -z "$r" ] && to="$to $b"
  b=$((b+1)); done
echo "m=$m (2^$j, b), b<=$bmax: no block at b =$fail ; timeouts:$to ; enum2 mismatches:$mism"
