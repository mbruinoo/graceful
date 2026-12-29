#!/bin/sh
# Reader B's check of ../long_arms_12_B_29dec.md. g++ only.  sh run.sh        small trees and controls (about 20 minutes)
#                                                         sh run.sh big     one tree at the theorem's sizes (51M nodes)
cd "$(dirname "$0")"; D=${D:-/tmp/long_arms_12_B}; mkdir -p "$D"
g++ -O3 -std=c++17 -o "$D/build" build.cpp || exit 1
B="$D/build"
if [ "$1" = big ]; then exec "$B" 7600 1 1 2; fi
for t in 200 400; do for s in 1 2 3 4; do echo "== top parent $t, seed $s"; "$B" $t 3 $s 4; done; done
for s in 1 2 3 4 5 6 7 8; do echo "== top parent 100 (below what works reliably), seed $s"; "$B" 100 3 $s 4; done
for s in 1 2 4; do echo "== control noD, seed $s (must be wrong)"; "$B" 100 3 $s 2 noD; done
for s in 1 2 3; do echo "== control two pieces only, seed $s (must FAIL)"; "$B" 100 3 $s 0 two; done
