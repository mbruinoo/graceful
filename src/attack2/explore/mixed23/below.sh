#!/bin/sh
# Exhaustive (own_tb) for a + b = 2m and 2m-1, a, b >= 0: expect UNSAT.  Usage: sh below.sh MMAX
for m in $(seq 1 $1); do for s in $((2*m-1)) $((2*m)); do for a in $(seq 0 $s); do
  b=$((s-a)); args=""; i=0; while [ $i -lt $a ]; do args="$args 2"; i=$((i+1)); done
  i=0; while [ $i -lt $b ]; do args="$args 3"; i=$((i+1)); done
  r=$(timeout 600 ./own_tb $m $args | tr '\n' ' '); echo "$m $a $b $r"
done; done; done
