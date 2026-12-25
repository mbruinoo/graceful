#!/bin/sh
# numbers of INNER3.md. sh run.sh DIR ; about 3 minutes on 4 cores. Everything uses the threshold of A'-26 (MM, CA, CB).
set -e; cd "$(dirname "$0")"; O=${1:-/tmp/inner3}; mkdir -p $O; C=../../../notes/proofs/check_aprime; F="-O3 -march=native -std=c++17 -fopenmp"; export MM=27 CA=26 CB=100
g++ $F -I $C -o $O/tables $C/tables.cpp; [ -f $O/T ] || $O/tables 25 400 3 $O/T >/dev/null 2>&1
for p in direct_check blemma small_t small_m hand direct wall middle recipes edge; do g++ $F -o $O/$p $p.cpp; done
python3 build.py 25                                                        # the eight layouts, built and tested from the definition
pairs() { python3 ../three/allpairs.py $1 $2 1 | awk '{if($3!=p){print $3;p=$3}}'; }
for z in "120 25" "200 10"; do set -- $z; pairs $1 $2 > $O/q$1; echo "== $1 nodes"; ML=8 CM=40 EX=11 $O/direct_check $O/T 13 100 1 < $O/q$1; done
echo "== the word left at 90 nodes, B to 16"; echo 1111111111111111111111111111111001001001001001001001 | ML=8 CM=40 EX=16 $O/direct_check $O/T 16 90 1
