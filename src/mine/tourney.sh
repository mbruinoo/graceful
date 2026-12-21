#!/bin/bash
# tourney.sh CLASS NLO NHI RULE..: first failing size of each rule (all trees), with the failing trees there: out/ty_CLASS.txt
cd "$(dirname "$0")"; C=$1; lo=$2; hi=$3; shift 3
one() { for n in $(seq $2 $3); do o=$(./chain $1 $4 3 ${SMIN:-2} < out/trees$n.txt); k=$(echo "$o" | grep -c ^NONE); u=$(echo "$o" | grep -c ^UNDEC); if [ $k -gt 0 ]; then echo "$1 $4 FAILS n=$n trees=$k undec=$u :: $(echo "$o" | grep ^NONE | head -40 | cut -d' ' -f4- | tr '\n' ';')"; exit; fi; [ $u -gt 0 ] && echo "$1 $4 undec=$u at $n"; done; echo "$1 $4 holds n=$2..$3"; }
export -f one; printf '%s\n' "$@" | xargs -P 4 -I{} bash -c "one $C $lo $hi {}" | tee out/ty_$C.txt | cut -c1-230
