#!/bin/sh
# Referee A's own checks of THREELEGS.md.  Python 3 and g++ only (no z3).  At most 4 threads; a few minutes.
set -e
cd "$(dirname "$0")"
export TLBIN=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1
g++ -O2 -o $TLBIN/ex exhaust.cpp
g++ -O2 -std=c++17 -o $TLBIN/arr arr.cpp
python3 otest.py          # own integer solver against brute force
python3 wit.py            # exact polyhedra (cut points affine in the legs)
python3 cover.py | tee cover.log   # coverage
python3 fam.py            # equal even legs >= 28, legs 2,2,c
python3 points.py         # every single triple left
python3 small.py          # exhaustive n <= 22, the twelve, the 18
python3 control.py        # coverage controls
python3 glue.py           # joining; twelve.py recounted
python3 e2e.py 80         # whole labellings, soundness of polyhedra
rm -rf polys.pkl wit.pkl $TLBIN
