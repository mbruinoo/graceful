#!/bin/bash
# for every spider not reached with pieces of size <= 2 (spidermap.out), try pieces of size <= 3
grep -o "([0-9,]*)" spidermap.out | tr -d '()' | tr ',' ' ' | while read a b c; do
  n=$((a+b+c+1)); [ $n -le $1 ] || continue
  r=$(timeout 900 ./spiderbuild $a $b $c 3 | sed 's/.*labellings \([0-9]*\).*/\1/'); echo "n=$n S($a,$b,$c) with pieces up to 3: ${r:-timeout}"
done
