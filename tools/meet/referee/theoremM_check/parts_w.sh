#!/bin/sh
# usage: parts_w.sh PARTS MINUTES OUT  -- the parity runs in slices, one after another, each below 9 minutes.
# Slice k of the three runs A, B2, B3 in turn, until MINUTES have passed.
cd "$(dirname "$0")"
end=$(( $(date +%s) + $2 * 60 ))
k=0
while [ $k -lt $1 ]; do
  for m in A B2 B3; do
    [ $(date +%s) -ge $end ] && exit 0
    r=$(timeout 520 python3 -I shapes.py $m w any --part=$k/$1 2>/dev/null)
    echo "part $k/$1: ${r:-$m w any TIMEOUT}" >> "$3"
  done
  k=$((k+1))
done
