#!/bin/bash
# bench.sh NAME CLASS SIZES CAP "OP OPTIONS" : run op (eg + opening rules) on the bigbuild benchmark trees (all five families), 4 at a time.
# Writes out/h_NAME.res in the bigbuild bench.sh format (size family tree ...), readable by ../bigbuild/summarize.py.
cd "$(dirname "$0")"; mkdir -p out; NAME=$1; CLS=$2; SIZES=$3; CAP=$4; OPT=$5
for S in $SIZES; do for K in random caterpillar spider lobster tab; do i=0; while read -r T; do echo "$S $K $i $T"; i=$((i+1)); done < ../bigbuild/bench/${S}_$K.txt; done; done |
  xargs -P ${JOBS:-4} -L 1 sh -c 'S=$0; K=$1; I=$2; shift 2; echo "$@" | ./op '"$CLS"' --cap '"$CAP"' --seed 1 '"$OPT"' --tag ${S}_${K}_${I}_ | sed "s/^/$S $K /"' > out/h_$NAME.res
grep -c FOUND out/h_$NAME.res
