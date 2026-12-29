#!/bin/sh
# Reruns the checks of src/lobster/GUESTS.md (about 10 minutes, one core).  Controls must read "0 right".
here=$(cd "$(dirname "$0")" && pwd); W=${1:-/tmp/guests}; mkdir -p "$W"; cd "$W"
g++ -O3 -march=native -std=c++17 -pthread -o check "$here/check.cpp"; g++ -O3 -march=native -std=c++17 -pthread -o junction "$here/junction.cpp"
for M in 1 2 5 9 10; do ./check a $M 3 100 $M; ./check b $M 2 100 $((M+50)); done
./check a 14 3 60 14; ./check b 14 2 60 64; ./check a 17 3 15 17; ./check b 17 2 15 67; ./check a 8 8 30 7; ./check b 16 5 20 9
./check a 16 3 20 3 x; ./check b 8 2 20 4 x
./junction 8 1 20 1; ./junction 12 2 12 5; ./junction 8 1 10 2 x
