#!/bin/bash
# bigruns.sh : the sampled checks of the forced-arc rule P(1) at 20 to 80 nodes (writeup section 2), 4 at a time.
# U = uniform random branches (src/deg3/gen3.py), R = random recursive trees with at most 3 edges per node (big.cpp).
cd "$(dirname "$0")"; mkdir -p out; g++ -O3 -march=native -std=c++17 -o out/big big.cpp
job(){ k=$1; shift; if [ $k = U ]; then python3 ../deg3/gen3.py $1 $2 $3 2>/dev/null | FROM=1 out/big $1 $2 $3 3000000 | tail -n1 | sed "s/^/U seed $3 /"; else out/big $1 $2 $3 2000000 | tail -n1 | sed "s/^/R seed $3 /"; fi; }
export -f job
printf '%s\n' "R 20 3000 11" "R 22 6000 23" "U 24 6000 21" "R 26 1500 12" "U 28 6000 31" "U 28 6000 32" "U 30 400 3" "R 32 1000 4" "U 36 2500 41" "U 36 2500 42" "R 40 300 5" "R 50 150 6" "R 60 100 7" "R 80 60 8" | xargs -P 4 -I{} bash -c 'job {}'
