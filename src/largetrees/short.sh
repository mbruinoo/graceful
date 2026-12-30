#!/bin/sh
# certificates for a shortest leg of 1..17 nodes: sh short.sh   (about 3 minutes on 4 cores)
for s in "17 13 9 5 1" "16 12 8 4" "15 11 7 3" "14 10 6 2"; do
  (for a in $s; do for q in 00 01 10 11; do p=$((a%2))$q; timeout 200 python3 -u cegar.py $p cert/short/$a-$p.txt 180 $a > /tmp/short-$a-$p.log 2>&1
     echo "$a $p $(tail -n 1 /tmp/short-$a-$p.log | cut -c1-80)"; done; done > /tmp/short-sum-${s%% *}.txt) &
done; wait; cat /tmp/short-sum-*.txt
