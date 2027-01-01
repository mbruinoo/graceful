#!/bin/sh
# Referee A's checks of notes/path_mean.md. Standard-library Python and g++; one thread; about 7 minutes.
# ./run.sh <scratch dir for the binary>
set -e
here=$(cd "$(dirname "$0")" && pwd); out=${1:?scratch directory}; mkdir -p "$out"; cd "$here"
python3 -B exact.py 14                      # A, B (and every d), identity (1), bound (2); fast count = brute force to 8
python3 -B reverse.py 4:1 5:1 6:1 7:1 8:1   # identity for f, naming weights, blocked pairs, reversal, preimages
python3 -B reverse.py 9:12                  # every 12th shift on 9 nodes
python3 -B estimates.py                     # path counts behind the 1/N bounds; arithmetic of (3) and the table
python3 -B jtop.py 9                        # C by brute force
g++ -O2 -o "$out/sets" sets.cpp
python3 -B sets.py "$out/sets" 7 8 9 10 11  # D and the "what does not work" claims
