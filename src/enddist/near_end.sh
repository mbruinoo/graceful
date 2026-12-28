#!/bin/sh
# All runs of notes/near_end_28dec.md. From this folder: sh near_end.sh   (about 45 minutes on 4 cores; most is n=15)
set -e
F="-O2 -std=c++17"
g++ $F -o near_end near_end.cpp; g++ $F -o cands cands.cpp; g++ $F -o dprime dprime.cpp; g++ $F -o bigv bigv.cpp
./near_end 15 dump               # decisive count, end(T,v), irreducible lists irrsome_N.txt, places.jsonl
./cands 13                       # candidates b, c, d, e, f on all trees to 13 nodes
timeout 900 ./cands 13 spider || true   # candidate d on spiders with legs of 2
timeout 500 ./dprime 18 || true  # end(T,v) for Van Bussel's D' with a path
./bigv 50 1; ./bigv 50 2         # candidate a on random trees of 50 to 100 nodes
