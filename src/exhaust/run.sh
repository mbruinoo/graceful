#!/bin/bash
# run.sh : the whole job, in order; every step resumes from its .ck file when run again.  Summary lines go to out/log.
cd "$(dirname "$0")"; mkdir -p out
g++ -O3 -march=native -fopenmp -w -o out/zero zero.cpp check.cpp; g++ -O3 -march=native -fopenmp -w -o out/ready ready.cpp check.cpp; g++ -O3 -march=native -fopenmp -w -o out/exact exact.cpp check.cpp
r(){ "$@" 2>&1 | tail -1 | tee -a out/log; }
for n in $(seq 4 20); do r out/zero $n 2 2; done
for n in $(seq 6 18); do r out/ready R $n; done
for n in $(seq 6 20); do r out/ready W $n; done
r out/ready R 19; r out/zero 21 2 2; r out/zero 22 2 2; r out/ready R 20; r out/ready W 21; r out/zero 23 2 2; r out/zero 24 2 2
for n in $(seq 4 25); do r out/zero $n 3 99; done
r out/ready R 21; r out/zero 26 3 99
