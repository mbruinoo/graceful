#!/bin/bash
# nearall.sh a b c : LD closure of S(a,b,c), dump placements of the three one-short shapes, summarise with near.py
a=$1; b=$2; c=$3
python3 sp.py $a $b $c | DUMPSHAPE="$((a-1)) $b $c,$a $((b-1)) $c,$a $b $((c-1))" MOVES=LD ./gm count | grep DUMP > near_${a}_${b}_${c}.txt
echo "== S($a,$b,$c)"; python3 near.py near_${a}_${b}_${c}.txt $a $b $c
