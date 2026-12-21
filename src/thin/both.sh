#!/bin/bash
# both.sh TREES SEC1 SEC2 [SEED]: P(T, root) for bracket strings: rug.cpp for SEC1 s a tree, then parg.cpp for SEC2 s from its best line; every found line checked by pchk.py. THREADS=4
f=$1; b=out/both_$(basename $f); LIM=${LIM:-3000} SEED=${4:-1} SHOW=1 SPARES=1 FIRST=1 SEC=$2 ./rug < $f > $b.r; python3 tochk.py < $b.r > $b.ok
grep ' ug 0 ' $b.r | python3 -c "
import sys
from split_lib import parse
for l in sys.stdin:
    h,_,o=l.partition('|');P,_=parse(l.split()[0]);print(0,-1,*('%d-%d'%(P[i],i) for i in range(1,len(P))),('|'+o.rstrip()) if o.strip() else '')" > $b.in
rm -f $b.g; [ -s $b.in ] && OUTF=$b.g ./parg $3 ${4:-1} < $b.in > $b.p; cat $b.g 2>/dev/null | grep FOUND >> $b.ok
echo "$(basename $f): trees $(wc -l < $f), found by random search $(grep -vc ' ug 0 ' $b.r), then by population search $(grep -c FOUND $b.g 2>/dev/null); $(python3 pchk.py $b.ok)"; [ -s $b.in ] && grep -v FOUND $b.p | awk '{print "   left: n",$3,"served",$10,"of",$12}'
