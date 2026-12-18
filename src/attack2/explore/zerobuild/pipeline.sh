#!/bin/bash
# pipeline.sh INSTFILE MOVES TAG : pass 1 (HEUR=2 RESERVE=1, 30 s, seed 11); pass 2 on the rest (seed 23, 60 s);
# pass 3 without RESERVE (60 s) on anything still not built, so that "exhausted" is a true verdict for the full tree.
f=$1; M=$2; t=$3
HEUR=2 RESERVE=1 ./run.sh $f $M 30 ${t}_p1 11
awk '$5!="built"{print $1}' out/${t}_p1.out > /tmp/zb_rest_$t; grep -F -w -f /tmp/zb_rest_$t $f > inst/rest_${t}_2.txt
[ -s inst/rest_${t}_2.txt ] && HEUR=2 RESERVE=1 ./run.sh inst/rest_${t}_2.txt $M 60 ${t}_p2 23
cat out/${t}_p1.out out/${t}_p2.out 2>/dev/null | awk '$5=="built"{print $1}' | sort -u > /tmp/zb_b_$t
awk '{print $1}' $f | grep -v -x -F -f /tmp/zb_b_$t > /tmp/zb_rest3_$t; grep -F -w -f /tmp/zb_rest3_$t $f > inst/rest_${t}_3.txt
[ -s inst/rest_${t}_3.txt ] && HEUR=2 ./run.sh inst/rest_${t}_3.txt $M 60 ${t}_p3 37
echo done $t
