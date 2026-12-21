#!/bin/bash
# big.sh CLASS CAP RULE FILES...: bigbuild benchmark trees, 4 at a time, chains re-checked by the tool
cd "$(dirname "$0")"; c=$1; cap=$2; r=$3; shift 3
for f in "$@"; do T=$(mktemp -d out/big.XXXX); split -n r/4 $f $T/p; for q in $T/p??; do ./wy $c --cap $cap --rule $r < $q > $q.r & done; wait
cat $T/p??.r | awk -v t="$c $r $(basename $f)" '{c[$6]++; if ($6!="FOUND") for(i=1;i<=NF;i++) if($i=="maxdots") d=d" "($4-$(i+1))} END{printf "%s: ",t; for(k in c) printf "%s:%d ",k,c[k]; print " short by:" d}'; rm -r $T; done
