#!/bin/bash
# run.sh : the whole job, in order; every step resumes from its .ck file when run again.  Summary lines go to out/log.
cd "$(dirname "$0")"; mkdir -p out
g++ -O3 -march=native -fopenmp -w -o out/zero zero.cpp check.cpp; g++ -O3 -march=native -fopenmp -w -o out/ready ready.cpp check.cpp; g++ -O3 -march=native -fopenmp -w -o out/exact exact.cpp check.cpp
r(){ "$@" 2>&1 | tail -1 | tee -a out/log; }
z(){ grep -q "^n $1 deg $2" out/log || r out/zero $1 $2 $3; }; y(){ grep -q "^$1 n $2 " out/log || r out/ready $1 $2; }   # skip what is already in out/log
for n in $(seq 4 20); do z $n 2 2; done
for n in $(seq 6 18); do y R $n; done
for n in $(seq 6 19); do y W $n; done
y R 19; z 21 2 2; z 22 2 2; y W 20; y R 20; for n in $(seq 4 24); do z $n 3 99; done
z 23 2 2; z 24 2 2; y W 21; z 25 3 99; y R 21; z 25 2 2; z 26 3 99
