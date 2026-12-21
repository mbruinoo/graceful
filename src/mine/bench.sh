#!/bin/bash
# bench.sh CAP SEED JOBS NAME BINARY "OPTIONS" [SIZE=100] [CLASS=A]: one configuration on the 60 bigbuild benchmark trees -> out/b_NAME_sSEED.res
# table: python3 ../bigbuild/summarize.py out/b_*_s1.res     binaries: ./op, out/op_qs, out/op_bur (WRITEUP §8)
cd "$(dirname "$0")"; S=${7:-100}; for K in random caterpillar spider lobster tab; do i=0; while read -r T; do echo "$S $K $i $T"; i=$((i+1)); done < ../bigbuild/bench/${S}_$K.txt; done |
  xargs -P $3 -L 1 sh -c 'S=$0; K=$1; I=$2; shift 2; echo "$@" | '"$5"' '${8:-A}' --cap '$1' --seed '$2' '"$6"' --tag ${S}_${K}_${I}_ | sed "s/^/$S $K /"' > out/b_$4_s$2.res; echo "$4 seed $2 cap $1 found $(grep -c FOUND out/b_$4_s$2.res)"
