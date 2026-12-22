#!/bin/bash
# rest.sh: after formg.sh: longer second try on trees left open there, form G on the benchmark's missed trees (all at 30 dots, first 3 a family at 50), exact decision of the missed 30-dot trees where possible
# a TREES RES : the trees of TREES that RES leaves open
a() { grep ' OPEN ' $2 | sort -n | cut -d' ' -f1 | while read i; do sed -n "$((i+1))p" $1; done; }
python3 misses.py; cut -d' ' -f1 out/miss30b.txt | CAPL=12000000 timeout 1200 ./fam32 > out/miss30b.res & M=$!
export W=20 NE=15
ORB=1 ./par 10 < <(a out/g3.in out/g3.res) > out/k3o.res; echo k3o $(date +%T)
./gsa 40 1 < out/g5.in > out/g5.res; echo g5 $(date +%T); ./gsa 40 1 < out/g6.in > out/g6.res; echo g6 $(date +%T)
a out/g2.in out/g2.res > out/g7.in; ./gsa 90 2 < out/g7.in > out/g7.res; echo g7 $(date +%T); wait $M; echo done $(date +%T)
