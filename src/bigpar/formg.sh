#!/bin/bash
# formg.sh: form G (gsa) and universal sweeps, after the benchmark: 59 trees that fail LAST(2), killer trees, all rooted trees on 18 dots
while pgrep -f 'bench.sh 17' > /dev/null; do sleep 5; done
export W=20 NE=15; ./gsa 40 1 < out/g2.in > out/g2.res; ./gsa 40 1 < out/g3.in > out/g3.res; ./par 15 < out/g3.in > out/k3.res
ORB=1 ./par 1.5 < out/roots18.txt > out/o18.res
python3 br.py out/o18.res out/roots18.txt > out/omiss18.txt; timeout 1500 ./fam32 < out/omiss18.txt > out/fam18.txt
grep ' orb 0 ' out/fam18.txt | python3 fromb.py > out/g4.in; ./gsa 40 1 < out/g4.in > out/g4.res; echo done
