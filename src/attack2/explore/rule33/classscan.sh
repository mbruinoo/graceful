#!/bin/bash
# classscan.sh -- which S(K,2,M) have a rule-33 build in the "section 20 class": centre at 0, every mid among the top
# 2K labels, every hub in 1..2K (exhaustive dfs33.py, 300 s cap per case).
for K in 3 4 5 6 7; do for M in 1 2 3 4 5 6 7 8; do m=$((K*(M+2)));
  r=$(timeout 300 python3 dfs33.py $K $M 0 $((m-2*K+1)) $m 1 $((2*K)) || echo "TIMEOUT $K $M")
  echo "K=$K M=$M $r"; done; done
