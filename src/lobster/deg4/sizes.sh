#!/bin/bash
# sizes.sh DIR N1 N2 ROWS...: for each number of nodes, which trees do the rows not label in any reading, and does a direct search label them?
# needs ./tree ./blocks (compiled) and names.py;  DIR/left<n>: tree code, then its readings
D=$1; A=$2; B=$3; shift 3; H=$(dirname "$0")
for n in $(seq $A $B); do ALL=$n ./tree 0 $D/no$n /dev/null "$@"; grep " no" $D/no$n | cut -d' ' -f1 > $D/q$n; python3 $H/names.py < $D/q$n > $D/c$n; awk '{print $3,-1,-1}' $D/c$n > $D/r$n; rm -f $D/v$n; [ -s $D/r$n ] && VERD=$D/v$n DEMAND=$D/r$n ./blocks 0 0 0 1000 - 600 > $D/t$n 2>/dev/null; touch $D/v$n; awk '{print $2}' $D/v$n | python3 $H/names.py > $D/left$n; echo "n=$n trees asked directly $(wc -l < $D/r$n), left $(wc -l < $D/left$n)"; done
