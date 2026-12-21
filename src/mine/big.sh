#!/bin/bash
# big.sh CLASS FILE CAP RULE..: rules on a tree file (one tree per line), 4 processes: chains found / none / undecided per rule
cd "$(dirname "$0")"; C=$1; F=$2; CAP=$3; shift 3; B=out/big_$C.$$; split -n r/4 $F $B.p
for r in "$@"; do for f in $B.p??; do ./chain $C $r $CAP < $f > $f.o & done; wait; cat $B.p??.o | grep ^class | awk -v x="$C $r $(basename $F)" '{for(i=1;i<=NF;i++){if($i=="trees")t+=$(i+1);if($i=="chain")c+=$(i+1);if($i=="NONE")q+=$(i+1);if($i=="UNDEC")u+=$(i+1)}} END{print x": trees "t" chain "c" NONE "q" UNDEC "u}'; done; rm $B.p*
