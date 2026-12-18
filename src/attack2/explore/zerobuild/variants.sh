#!/bin/bash
# variants.sh FILE CAP settings... : compare search settings on an instance file
f=$1; C=$2; shift 2
for v in "$@"; do
  for i in 0 1 2 3; do awk -v i=$i 'NR%4==i' $f | env $v ./zb LD $C 11 > out/var.$i & done; wait
  echo "$v : $(cat out/var.? | awk '{print $5}' | sort | uniq -c | tr '\n' ' ')"
done
rm -f out/var.?
