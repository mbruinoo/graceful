#!/bin/bash
# run.sh N : exact two-node tables for all trees on N nodes, 4 processes
set -e -o pipefail
cd "$(dirname "$0")"; mkdir -p out; [ -x out/survey ] || g++ -O3 -march=native -std=c++17 -o out/survey survey.cpp
n=$1; [ -s out/t$n ] || python3 trees.py $n > out/t$n
rm -f out/part$n.*; split -n r/64 out/t$n out/part$n.
ls out/part$n.* | xargs -P 4 -I{} sh -c 'out/survey < {} > {}.s && rm {}'
cat out/part$n.*.s > out/s$n && rm out/part$n.*
