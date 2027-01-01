#!/bin/sh
# usage: run.sh BUILDDIR   (a scratch folder outside the repository); about 3 minutes
set -e
H=$(cd "$(dirname "$0")" && pwd); B=$1; mkdir -p "$B"
python3 "$H/trees.py" 9 > "$B/trees.txt"
g++ -O2 -std=c++17 "$H/holes.cpp" -o "$B/holes"; g++ -O2 -std=c++17 "$H/two.cpp" -o "$B/two"
"$B/holes" 8 8 < "$B/trees.txt"
python3 "$H/arith.py"
"$B/two" 8 3 < "$B/trees.txt"
