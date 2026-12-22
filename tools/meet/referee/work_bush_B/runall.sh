#!/bin/sh
# Repeats every number in ../bush_B.md.  Needs g++ with OpenMP and python3; nothing is written into the repository.  usage: ./runall.sh OUTDIR
set -e; O=${1:?give a directory outside the repository}; H=$(cd "$(dirname "$0")" && pwd); S=$H/../../../../src/blocks; mkdir -p "$O"; ulimit -s unlimited
export PYTHONDONTWRITEBYTECODE=1
g++ -std=c++17 -O3 -march=native -fopenmp -w -o "$O/spine" "$S/spine.cpp"
g++ -std=c++17 -O3 -march=native -w -o "$O/depth" "$H/depth.cpp"; g++ -std=c++17 -O3 -march=native -fopenmp -w -o "$O/comb" "$H/comb_ref.cpp"
"$O/depth" 14                                   # a second; 16 takes 90 s
# Theorem 1: the table (6 to 8 minutes on 4 cores; a threaded search writes a different table each time), then the referee's checker
RT=2 DM=4 TR=20 LIM=1000 TX=4 T=900 "$O/spine" "$O/c8" 22 255 "()" "(())" "(()())" "((()))" "((())())" "((()()))" "(((())))" "(()()())"
cd "$H"; python3 spine_ref.py "$O/c8" replay; python3 spine_ref.py "$O/c8" small 12; python3 spine_ref.py "$O/c8" grow 1000 300 1; python3 spine_ref.py "$O/c8" grow 60 3000 2; python3 damage.py "$O/c8"
# four-legged spiders: one table for each pair c, d
for c in 1 2 3 4 5 6 7; do for d in $(seq 1 $c); do b=$(python3 -c "print('('+'('*$c+')'*$c+'('*$d+')'*$d+')')")
 for t in "20 2" "24 3" "26 3"; do set -- $t; RT=$2 DM=4 TR=20 LIM=1000 TX=4 T=20 timeout 40 "$O/spine" "$O/L$c$d" $1 255 "()" "$b" >/dev/null 2>&1; python3 spine_ref.py "$O/L$c$d" replay && break; done; done; done
# Theorem 2 and the trunk; the formula; the literature classes
"$O/comb" 10 12 7 0; "$O/comb" 10 8 10 0; "$O/comb" 10 60 4 0; "$O/comb" 14 1 1 24; python3 delta.py; python3 known.py 13; python3 big36.py
