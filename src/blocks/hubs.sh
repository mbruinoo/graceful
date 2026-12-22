#!/bin/bash
# one bush h (or two short legs c,d) at arbitrary spine nodes, all other spine nodes bare.  usage: hubs.sh bush K | hubs.sh legs K
# A table whose replay fails (an unserved word included) is reported as REPLAY FAILED and makes the exit status 1.
if [ $1 = bush ]; then python3 -c "
from bushes import rooted
for n in range(${LO:-4},$2+1):
    for s in rooted(n): print(s)"; else python3 -c "
for c in range(${LO:-1},$2+1):
    for d in range(1,c+1): print('('+'('*c+')'*c+'('*d+')'*d+')')"; fi | { bad=0; while read h; do
 f=out/hub.$$; r=""
 for cfg in "20 2" "24 3"; do set -- $cfg; r=$(RT=$2 DM=4 TR=20 LIM=1000 TX=4 T=12 timeout 25 out/spine $f $1 255 "()" "$h" 2>/dev/null | head -1 | cut -c1-130); case "$r" in *HOLDS*) break;; esac; done
 case "$r" in *HOLDS*) if o=$(python3 check.py replay $f 2>&1); then echo "$h HOLDS $(echo "$o" | tail -1 | cut -d'|' -f1)"; else echo "$h REPLAY FAILED: $(echo "$o" | tail -1)"; bad=1; fi;; *) echo "$h open: $r";; esac; done; rm -f out/hub.$$; exit $bad; }
