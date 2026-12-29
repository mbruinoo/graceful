#!/bin/sh
# All runs of referee A, in order. Work folder W (tables about 2 GB). About 4 cores.
W=${W:-/tmp/w}; D=$(cd "$(dirname "$0")" && pwd); mkdir -p $W; cd $W
if [ "$1" = build ]; then for p in tab dir sweep brute win lem2 build lead perm one; do g++ -O3 -march=native -std=c++17 -fopenmp -o $p $D/$p.cpp; done; fi
[ -f t30 ] || ./tab 18 30 t30 20 100 > tab.log 2>&1
for n in $(seq ${A:-31} ${B:-40}); do ./dir t30 $n >> dir.log 2>&1 || echo "n=$n dir FAILED" >> dir.log; done                        # all words, no lemma
for n in $(seq ${B1:-41} ${C:-64}); do ./sweep t30.open $n 0 > s$n.txt 2>> sweep.log || echo "n=$n sweep FAILED" >> sweep.log       # Lemma 1 into good pieces
  ./dir t30 0 < s$n.txt 2>&1 | sed "s/^n=0/rest n=$n/" >> dirrest.log; done                                                            # the rest: every demand of the whole word
for n in $(seq 65 97); do ./sweep t30.open $n 1 > p$n.txt 2>> pre.log || echo "n=$n pre FAILED" >> pre.log
  ./dir t30 0 < p$n.txt 2>&1 | sed "s/^n=0/pre n=$n/" >> dirrest.log; done
echo ALLDONE >> dirrest.log
# Run by hand besides this list (usage at the top of each file): win and lem2 (the cut lemma, no tables), brute (control of sweep, 36 and 38 nodes),
# build (whole labellings), perm (the eight demands left at 31 nodes, settled31_all8.txt), lead 24 26 28 30 31 (own lead), small.py (plain count).
# 41 to 56 nodes were run before pieceSearch was added to dir.cpp, 57 to 64 with it.
