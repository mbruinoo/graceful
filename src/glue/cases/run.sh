#!/bin/sh
# sh run.sh DIR : builds in DIR (outside the repository) and runs the checks of notes/gluing_cases.md; about 3 minutes, one thread.
set -e
D=${1:?give a build folder outside the repository}; H=$(cd "$(dirname "$0")" && pwd); mkdir -p "$D"; export PYTHONDONTWRITEBYTECODE=1
for p in low cover pairs; do g++ -O2 -std=c++17 -o "$D/$p" "$H/$p.cpp"; done
echo "Z_k = 0, by k"; "$D/low" 11
echo "leg of 2 nodes: which rule gives it"; "$D/cover" 11
echo "pushing inequality on all pairs, and T with no Z_k"; "$D/pairs" 13
echo "second program, and every built labelling verified"; python3 "$H/check.py" 9
echo "nearest labellings, leg of 2"; python3 "$H/near.py" 8
echo "two stars at the root"; python3 "$H/dstar.py" 14
