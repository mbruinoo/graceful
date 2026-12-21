#!/bin/sh
# benchgen.sh: the fixed benchmark sets (bench/SIZE_KIND.txt), gen.py seed = SIZE*10 + kind index.
# 20 random trees, 10 caterpillars, 10 spiders (3..6 legs), 10 lobsters, 10 T(a,b,L) at 30, 50, 100, 200 dots.
cd "$(dirname "$0")"; mkdir -p bench
for N in 30 50 100 200; do
  i=0
  for KC in random:20 caterpillar:10 spider:10 lobster:10 tab:10; do
    K=${KC%%:*}; C=${KC##*:}; i=$((i+1))
    python3 gen.py $K $N $C $((N*10+i)) > bench/${N}_$K.txt
  done
done
