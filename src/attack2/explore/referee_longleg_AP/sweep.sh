#!/bin/bash
# usage: sweep.sh m bmax legs...  -> prints b with no block
m=$1; bmax=$2; shift 2
none=""
for b in $(seq 1 $bmax); do
  r=$(./tb $m 0 "$@" $b | sed 's/.*blocks=\([0-9]*\).*/\1/')
  if [ "$r" = "0" ]; then none="$none $b"; fi
done
echo "m=$m legs=$* : no block at b =$none"
