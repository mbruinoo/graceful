#!/bin/bash
# pmin.sh MOVES N...: paths on N nodes, every position of v: number of lines of the class; prints the smallest five and the median
for n in ${@:2}; do for a in $(seq 1 $(((n-1)/2))); do echo $a $((n-1-a)); done | xargs -P 4 -d '\n' -I{} sh -c "ALL=1 timeout 50 out/spi $1 9000000 {}" | awk '{print $6+0, $1"-"$2}' | sed 's/ -/ /' | sort -n > out/pm; echo "$1 n=$n: smallest $(head -5 out/pm | awk '{printf "%s (%s) ",$1,$2}') median $(awk '{a[NR]=$1} END{print a[int((NR+1)/2)]}' out/pm)"; done
