#!/bin/bash
# sgcheck.sh N : check the sorted-gap evolution rule (WRITEUP section 3) on every single insert from every line reachable
# by T2 + near-miss for all trees on N dots; also counts sorted gaps that near-miss moves create away from the new dots.
cd "$(dirname "$0")"; mkdir -p out
python3 ../gentrees.py $1 | awk '{s=""; for(i=1;i<=NF;i+=2) s=s $i "-" $(i+1) " "; print s}' > out/trees$1.txt
SGCHECK=1 ./eg N --classify 0 --noext < out/trees$1.txt 2>&1 >/dev/null | tail -1
