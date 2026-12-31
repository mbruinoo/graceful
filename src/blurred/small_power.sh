#!/bin/sh
# SMALL_POWER.md section 6. About a minute, 4 at a time. Arguments: kind, size, k, M, seed
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1
printf '%s\0' "paths,3000,5,10,1" "paths,300,5,10,1" "paths,1500,5,10,1" "paths,1500,5,10,2" "one path,300000,8,10,1" "loaded paths,800,5,10,1" "loaded paths,2000,5,10,1" "loaded path,40000,8,10,1" "random,60000,6,10,1" "random,300000,6,10,1" "long random,100000,6,10,1" "long random,400000,6,20,1" | xargs -0 -P 4 -n 1 python3 small_power.py 2>small_power.err > small_power.tmp; rc=$?
sort small_power.tmp > small_power.out; rm small_power.tmp small_power.err; echo "exit code $rc (0 = every numbering one-to-one, every part touches at most 2 cut nodes, identity (1) holds)" >> small_power.out
