#!/bin/bash
# run.sh RULE MOVES CLASS ROOTQ [NMAX] : test n=4..NMAX, stop at first n with a failure
NMAX=${5:-13}
for n in $(seq 4 $NMAX); do
  out=$(./tourney $1 $2 $3 $4 < t$n.txt)
  s=$(echo "$out" | tail -1)
  if echo "$out" | grep -q FAIL; then echo "$1 $2 $3 $4 | FAILS $s"; echo "$out" | grep FAIL | head -2 | sed 's/^/    /'; exit; fi
done
echo "$1 $2 $3 $4 | SURVIVES n<=$NMAX  last: $s"
