#!/bin/bash
# 32..64 nodes: pairs without a usable cut (sweep), their demands through every cut, then search (dem).
# 65..84: no pair is left. 85..97: only pairs whose cut by Lemma 2 has an unsettled piece (short mode of sweep); none is left.
mkdir -p big
for n in $(seq 64 -1 41); do bin/sweep out/bad.txt $n big/s$n.txt >> out/sweep.txt; bin/dem big.bad $n big/s$n.txt >> out/dem.txt; done
for n in $(seq 65 84); do bin/sweep out/bad.txt $n big/s$n.txt >> out/sweep.txt; done
for p in 24 18; do for n in $(seq 65 97); do [ $p = 18 ] && [ $n -lt 85 ] && continue
  bin/sweep out/bad.txt $n big/p$n.txt $p | sed "s/$/  pieces from $p/" >> out/sweep_part.txt; done; done
for n in 52 56 60; do for p in 18 24; do bin/sweep out/bad.txt $n big/p$n.txt $p; python3 part_check.py $n $p big/s$n.txt big/p$n.txt; done; done > out/part_check.txt
for n in $(seq 40 -1 32); do bin/dem big.bad $n all >> out/dem.txt; done
