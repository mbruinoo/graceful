#!/bin/bash
# Referee A: everything in bush_A.md. Works in a scratch folder given as $1 (tables are 20 MB, not kept). About 25 minutes on 4 cores.
set -e; W=${1:?scratch folder}; H=$(cd "$(dirname "$0")"; pwd); S=$H/../../../../src/blocks; mkdir -p $W/out; ulimit -s unlimited
g++ -std=c++17 -O3 -march=native -fopenmp -w -o $W/out/spine $S/spine.cpp; g++ -std=c++17 -O2 -o $W/ref $H/ref.cpp; cp $S/bushes.py $H/one.sh $W; cd $W
RT=3 DM=3 TR=20 LIM=1000 TX=4 out/spine out/c3 20 255 "()" "(())" "(()())" "((()))"
RT=2 DM=3 TR=20 LIM=1000 TX=4 out/spine out/c3v 20 1 "()" "(())" "(()())" "((()))"
RT=2 DM=4 TR=20 LIM=1000 TX=4 T=1800 out/spine out/c8 22 255 "()" "(())" "(()())" "((()))" "((())())" "((()()))" "(((())))" "(()()())"
./ref replay out/c3; ./ref replay out/c8; ./ref words out/c8 21; ./ref trees out/c8 18; ./ref rand out/c8 3000 300 5
./ref homes out/c3v; ./ref exc out/c3v 9; ./ref endless out/c8; ./ref tip out/c3 60 5; ./ref tip out/c8 80 3
python3 $H/law.py; python3 $H/zero.py
(python3 -c "
for c in range(1,8):
    for d in range(1,c+1): print('('+'('*c+')'*c+'('*d+')'*d+')')"; python3 -c "
from bushes import rooted
for n in range(4,10):
    for s in rooted(n): print(s)") | xargs -d '\n' -P 4 -I{} ./one.sh {} > all.txt; grep -c HOLDS all.txt; grep -v HOLDS all.txt
