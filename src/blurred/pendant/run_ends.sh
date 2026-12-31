#!/bin/sh
# checks of PENDANT.md, part 7; from the repository root: sh src/blurred/pendant/run_ends.sh (about 25 minutes, one thread)
D=$(dirname "$0"); T=$(mktemp -d); g++ -O2 -o $T/final $D/../../../notes/proofs/check_long_stretches_fresh/final.cpp
for s in 1 2 3 4 5 6; do rm -f $T/u.*; python3 $D/tree_ends.py $s 4 4 40000 1.1 $T/u 4 0 | cut -c1-420; $T/final $T/u; done
python3 $D/ends.py 95 6 11 2; python3 $D/ends.py 95 6 12 4; python3 $D/ends.py 95 14 21 3
for c in A B C D; do for s in 1 2 3; do python3 $D/tree_cut.py $c $s | cut -c1-520; done; done
