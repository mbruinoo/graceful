#!/bin/bash
# corpus.sh SIZE SEED CAP : run eg (class N) on the bigbuild benchmark trees of one size, dumping certified dead lines
# and live (chain) lines with at most 6 dots missing.  Output: out/corpus_SIZE_SEED.{res,dump}
cd "$(dirname "$0")"; mkdir -p out; S=$1; SEED=$2; CAP=$3; : > out/corpus_${S}_${SEED}.dump
for K in random caterpillar spider lobster tab; do i=0; while read -r T; do echo "$K $i $T"; i=$((i+1)); done < ../bigbuild/bench/${S}_$K.txt; done |
  xargs -P 4 -L 1 sh -c 'K=$0; I=$1; shift; echo "$@" | ./eg N --cap '"$CAP"' --seed '"$SEED"' --tag '"$S"'_${K}_${I}_ --dump out/tmp_'"$S"'_'"$SEED"'_$K.$I.dump 6' > out/corpus_${S}_${SEED}.res
cat out/tmp_${S}_${SEED}_*.dump > out/corpus_${S}_${SEED}.dump; rm -f out/tmp_${S}_${SEED}_*.dump
grep -c FOUND out/corpus_${S}_${SEED}.res
