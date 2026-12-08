#!/bin/sh
# par.sh MODE CAP IN OUT [SEEDFILE]: run wfind on IN split round-robin over 4 processes, merge to OUT
MODE=$1; CAP=$2; IN=$3; OUT=$4; SEED=$5
for i in 0 1 2 3; do awk -v i=$i 'NR%4==i' $IN > $IN.p$i; ./wfind $MODE $CAP $SEED < $IN.p$i > $OUT.p$i & done; wait
cat $OUT.p0 $OUT.p1 $OUT.p2 $OUT.p3 > $OUT; rm -f $IN.p? $OUT.p?
