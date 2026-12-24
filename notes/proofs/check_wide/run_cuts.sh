#!/bin/bash
# 32..64 nodes: pairs without a usable cut (sweep), their demands through every cut, then search (dem). 65..97: no pair is left.
mkdir -p big
for n in $(seq 64 -1 41); do bin/sweep out/bad.txt $n big/s$n.txt >> out/sweep.txt; bin/dem big.bad $n big/s$n.txt >> out/dem.txt; done
for n in $(seq 65 97); do bin/sweep out/bad.txt $n big/s$n.txt >> out/sweep.txt; done
for n in $(seq 40 -1 32); do bin/dem big.bad $n all >> out/dem.txt; done
