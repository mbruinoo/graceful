#!/bin/bash
# turntest.sh ROWFILE CAP: verdict of each common-gap line against the verdict of its turned-over line, by dots missing
F=$1; B=out/tt_$(basename $F .tsv); python3 turn.py < $F > $B.t; split -n l/4 $B.t $B.p_; for f in $B.p_??; do ./decide $2 < $f > $f.o & done; wait; cat $B.p_??.o > $B.o; rm $B.p_*
paste <(cut -f2,3,5 $B.t) <(cut -f2 $B.o) | awk -v f=$F '{r=$3-$2; if(r>8)r="9+"; if($4=="U"){u[r]++;U++;next} N[r]++; if($1==$4)a[r]++; else if($1==1)x[r]++; else y[r]++} END{print f; for(r in N) printf "  missing %s: lines %d agree %.3f live-dead %d dead-live %d undecided %d\n", r,N[r],a[r]/N[r],x[r],y[r],u[r]}'
