#!/bin/bash
# How the base was made (about 2 hours on 4 cores). Expects the programs built into out/.
#  for p in base basew tab jn jn64 hard sweep pre win lem1 hand lead inclass one why; do g++ -O3 -march=native -std=c++17 -fopenmp -o out/$p $p.cpp; done     (python3 jpatch.py; python3 j64.py first)
out/base 31 60 30000 out/open31.txt                                        # 31 nodes by search only; the 26 left: out/hard 100 300 < out/open31.txt
out/tab 18 32 32 16 8000 out/tab32.txt                                     # which pairs of 18..32 nodes are settled
for n in $(seq 22 32); do awk -v n=$n '$1=="BAD"&&$2==n{print $3}' out/tab32.txt | sort -u > out/bw$n.txt; done
for n in $(seq 24 30); do WORDS=out/bw$n.txt out/basew $n 24 8000 out/r$n.txt; done
for n in 28 29 30; do out/hard 3 < out/r$n.txt > out/h$n.txt; done; python3 mkbad.py   # bad_18_30.txt; then take off the pair in settled_extra.txt
mkdir -p /tmp/tabs; export DUMP=/tmp/tabs
out/jn 17 32 41 16 8000 out/jn41.txt 33                                    # all words of 33..41 nodes
for n in $(seq 32 38); do ./opens.sh out/jn41.txt $n 25; done              # the few demands left
for n in $(seq 42 64); do out/sweep bad_18_30.txt $n out/s$n.txt; done     # pairs without a usable cut
out/jn 17 32 47 16 8000 out/jn47.txt 42 out/s%d.txt
out/jn64 17 32 64 16 8000 out/jn64.txt 48 out/s%d.txt
out/pre bad_18_30.txt 65 106 5; out/win run                                # Lemma 2
