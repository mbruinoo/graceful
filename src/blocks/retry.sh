#!/bin/bash
# second try, larger budget, for the bushes left open by hubs.sh.  usage: retry.sh N RT DM T < bushes   (4 at a time)
one(){ f=out/re.$$; r=$(RT=$3 DM=$4 TR=40 LIM=3000 TX=6 T=$5 OMP_NUM_THREADS=1 out/spine $f $2 255 "()" "$1" 2>/dev/null | head -1 | cut -c1-140)
 case "$r" in *HOLDS*) echo "$1 HOLDS $(python3 check.py replay $f | tail -1 | cut -d'|' -f1 | cut -c1-90)";; *) echo "$1 open: $r";; esac; rm -f $f; }
export -f one; xargs -d '\n' -P 4 -I{} bash -c 'one "$@"' _ {} $1 $2 $3 $4
