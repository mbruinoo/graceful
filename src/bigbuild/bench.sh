#!/bin/bash
# bench.sh CLASS [SIZES]  : run bigbuild on the fixed benchmark sets (benchgen.sh), 4 trees in parallel.
#   writes out/CLASS.res (one result line per tree, prefixed by size and family) and out/CLASS.chains (replay.py format)
#   env: METHOD (default dfs), EXTRA (more bigbuild options), JOBS (default 4), CAP30 CAP50 CAP100 CAP200 (seconds)
cd "$(dirname "$0")"; CLS=$1; shift; SIZES=${*:-30 50 100 200}
mkdir -p out; RES=out/$CLS${TAGSUFFIX}.res; CH=out/$CLS${TAGSUFFIX}.chains; : > $RES; : > $CH; rm -rf out/tmp_$CLS; mkdir -p out/tmp_$CLS
for N in $SIZES; do
  eval CAP=\${CAP$N:-30}
  for K in random caterpillar spider lobster tab; do
    i=0; while read -r T; do echo "$N $K $i $CAP $T"; i=$((i+1)); done < bench/${N}_$K.txt
  done
done | xargs -P ${JOBS:-4} -L 1 sh -c 'N=$0; K=$1; I=$2; CAP=$3; shift 4; echo "$@" | ./bigbuild '"$CLS"' --method '"${METHOD:-dfs}"' --cap $CAP --seed 1 '"$EXTRA"' --tag ${N}_${K}_${I}_ --chain out/tmp_'"$CLS"'/$N.$K.$I.ch | sed "s/^/$N $K /" > out/tmp_'"$CLS"'/$N.$K.$I.res'
cat out/tmp_$CLS/*.res > $RES; cat out/tmp_$CLS/*.ch > $CH 2>/dev/null; rm -rf out/tmp_$CLS
python3 ../peelreplay/replay.py < $CH | wc -l | sed "s/^/chains passing replay.py: /"
