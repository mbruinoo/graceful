#!/bin/sh
# Build outside the repository, then the scans. One thread; each python line under 9 minutes
# (the 14-node line took 531 s). Needs networkx and python-sat.
set -e
export PAIRS_BUILD="${PAIRS_BUILD:-/tmp/pairs_build}"; mkdir -p "$PAIRS_BUILD"
cd "$(dirname "$0")"
g++ -O3 -march=native -w -o "$PAIRS_BUILD/pgrid" pgrid.cpp
python3 scan.py 12            # P for all rooted trees to 12 nodes; the tournament
python3 more.py 12            # sharper column properties; the two moves as inclusions
python3 join.py 12            # is P of a join determined?
python3 classes.py 9          # how many trees P, and P with two spares, tell apart
python3 big.py 20 450 1       # survivors on larger trees (SAT)
python3 big.py 30 220 2
python3 big.py 50 220 3
python3 allb.py 13 0 1        # survivors on all rooted trees with 13 nodes
python3 allb.py 14 0 1        # and 14
