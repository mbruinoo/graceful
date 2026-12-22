#!/bin/bash
# formg.sh: universal sweep of all rooted trees on 18 dots with two spares (finder, then exact on its misses), form G on the exceptions, on the 59 trees that fail LAST(2) and on the killer trees
# needs out/leg22_2.res .. out/leg28_2.res (WRITEUP section 5)
python3 roots.py 18 > out/roots18.txt; python3 killers.py 40 > out/g3.in
for n in $(seq 22 28); do awk '$19<$17-1' out/leg${n}_2.res; done | python3 fromb.py > out/g2.in
export W=20 NE=15
ORB=1 ./par 1.5 < out/roots18.txt > out/o18.res
python3 br.py out/o18.res out/roots18.txt > out/omiss18.txt; echo sweep18 $(date +%T) misses $(wc -l < out/omiss18.txt)
timeout 1500 ./fam32 < out/omiss18.txt > out/fam18.txt; echo exact18 $(date +%T)
cat out/fam16.txt out/fam17.txt out/fam18.txt | grep "orb 0 " | python3 fromb.py > out/g4.in; ./gsa 40 1 < out/g4.in > out/g4.res; echo g4 $(date +%T)
./gsa 40 1 < out/g3.in > out/g3.res; echo g3 $(date +%T)
./gsa 40 1 < out/g2.in > out/g2.res; echo g2 $(date +%T)
./par 15 < out/g3.in > out/k3.res; echo done $(date +%T)
