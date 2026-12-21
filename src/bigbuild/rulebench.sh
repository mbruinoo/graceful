#!/bin/bash
# rulebench.sh [SIZES]: re-test the candidate rules of src/pairrule with bigbuild, class N (T2 + near-miss), on the
# benchmark sets random, spider, lobster, T(a,b,L) at 50 and 100 dots. Rules (rules.h):
#   maxtwo=1 (at most one N move), mindist=5 (N pairs at tree distance >= 5), diam (N pairs at the two ends of a
#   longest path), lastleaf=x (the last move adds a prescribed leaf x: one leaf per tree, drawn by pickleaf.py).
# writes out/rule_RULE.res; caps CAP50 (default 20) and CAP100 (default 30) seconds.
cd "$(dirname "$0")"; SIZES=${*:-50 100}; mkdir -p out
for R in maxtwo=1 mindist=5 diam lastleaf; do
  RES=out/rule_${R%%=*}.res; : > $RES; rm -rf out/tmpr; mkdir -p out/tmpr
  for N in $SIZES; do eval CAP=\${CAP$N:-$([ $N = 50 ] && echo 20 || echo 30)}
    for K in random spider lobster tab; do
      i=0; while read -r T; do
        RULE=$R; [ $R = lastleaf ] && RULE="lastleaf=$(echo "$T" | python3 pickleaf.py $N$i)"
        echo "$N $K $i $CAP $RULE $T"; i=$((i+1)); done < bench/${N}_$K.txt
    done
  done | xargs -P ${JOBS:-4} -L 1 sh -c 'N=$0; K=$1; I=$2; CAP=$3; RULE=$4; shift 4; echo "$@" | ./bigbuild N --cap $CAP --seed 1 --rule $RULE --tag ${N}_${K}_${I}_ --chain out/tmpr/$N.$K.$I.ch | sed "s/^/$N $K /" > out/tmpr/$N.$K.$I.res'
  cat out/tmpr/*.res > $RES; cat out/tmpr/*.ch > out/rule_${R%%=*}.chains 2>/dev/null
  python3 ../peelreplay/replay.py < out/rule_${R%%=*}.chains | wc -l | sed "s/^/$R chains passing replay.py: /"
done
rm -rf out/tmpr
