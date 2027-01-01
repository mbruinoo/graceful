#!/bin/sh
# usage: run.sh.  One thread, about four minutes, python3 (standard library) and g++. The binary goes to a temporary folder.
set -e
here=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1
t=$(mktemp -d); trap 'rm -rf "$t"' EXIT
python3 -I "$here/constants_B.py"
python3 -I "$here/tower_B.py"
g++ -O2 -o "$t/join" "$here/join_B.cpp"
for f in 0 1 2 3; do for s in 1 2; do "$t/join" $f $s 1400000; done; done
for s in 1 2 3 4 5 6 7 8; do python3 -I "$here/rest_B.py" $s; done
