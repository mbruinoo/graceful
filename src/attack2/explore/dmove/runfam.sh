#!/bin/bash
# runfam.sh CAP SUFFIX [ENV...]: D only on every family sample at n = 100, 200
CAP=$1; SUF=$2; shift 2
for N in 100 200; do for f in struct thin unif leafy cater sp3r; do
  ./par.sh $CAP samples/$f$N.txt samples/$f${N}_$SUF.out "$@"
done; done
