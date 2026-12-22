#!/bin/bash
# second try, larger budget, for the bushes left open by hubs.sh.  usage: retry.sh N RT DM T < bushes   (4 at a time)
# A table whose replay fails is reported as REPLAY FAILED and makes the exit status nonzero.
one(){ f=out/re.$$; r=$(RT=$3 DM=$4 TR=40 LIM=3000 TX=6 T=$5 OMP_NUM_THREADS=1 out/spine $f $2 255 "()" "$1" 2>/dev/null | head -1 | cut -c1-140)
 case "$r" in *HOLDS*) if o=$(python3 check.py replay $f 2>&1); then echo "$1 HOLDS $(echo "$o" | tail -1 | cut -d'|' -f1)"; else echo "$1 REPLAY FAILED: $(echo "$o" | tail -1)"; rm -f $f; return 1; fi;; *) echo "$1 open: $r";; esac; rm -f $f; }
export -f one; xargs -d '\n' -P 4 -I{} bash -c 'one "$@"' _ {} $1 $2 $3 $4
