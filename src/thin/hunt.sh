#!/bin/bash
# hunt.sh FILE SEC SEED..: P(T, root) by rug.cpp, misses tried again with the next seed; every found line goes through pchk.py
f=$1; sec=$2; shift 2; b=out/h_$(basename $f .txt); cp $f $b.left; : > $b.ok
for s in $*; do [ -s $b.left ] || break; SEED=$s SHOW=1 SPARES=1 FIRST=1 SEC=$sec ./rug < $b.left > $b.r; python3 tochk.py < $b.r >> $b.ok; grep -v ' missing 0 ' $b.r > $b.m; cut -d' ' -f1 $b.m > $b.left; done
echo "$(basename $f): trees $(wc -l < $f), found $(wc -l < $b.ok), left $(wc -l < $b.left); $(python3 pchk.py $b.ok) $(awk '{printf " [n %s, classes %s, missing %s]",$3,$9,$13}' $b.m)"
