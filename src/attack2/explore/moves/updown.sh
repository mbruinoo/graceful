#!/bin/bash
# every spider not buildable by additions alone with pieces <= 2 (spidermap.out): try additions + removals, overshoot 0, 2, 4
grep "^n=" spidermap.out | while read line; do
  n=$(echo "$line" | sed 's/n=\([0-9]*\):.*/\1/'); [ $n -le $1 ] || continue
  tot=0; y0=0; y2=0; y4=0; still=""
  for t in $(echo "$line" | grep -o "([0-9,]*)" | tr -d '()'); do
    set -- $1 $(echo $t | tr ',' ' '); a=$2; b=$3; c=$4; tot=$((tot+1)); r=NO
    for ex in 0 2 4; do if ./spiderud $a $b $c 2 $ex 2000000 | grep -q YES; then r=$ex; break; fi; done
    case $r in 0) y0=$((y0+1));; 2) y2=$((y2+1));; 4) y4=$((y4+1));; *) still="$still ($a,$b,$c)";; esac
  done
  echo "n=$n: holes $tot; closed by up-and-down inside the target $y0; with overshoot 2: $y2; with overshoot 4: $y4; still not reached:$still"
done
