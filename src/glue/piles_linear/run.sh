#!/bin/sh
# Checks for notes/zero_piles_linear.md. About 4 minutes, one thread. two_linear.py reads ../many_piles/build.py; three_piles.py needs ortools, networkx.
set -e; cd "$(dirname "$0")"
python3 -B starts.py 20000
python3 -B moves.py 300
python3 -B two_linear.py 60 5 40
python3 -B two_linear.py 40 8 20
python3 -B three_piles.py 60 1
