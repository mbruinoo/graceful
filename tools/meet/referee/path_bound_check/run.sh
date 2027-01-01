#!/bin/sh
# usage: ./run.sh [b006967.txt]   (the OEIS b-file, optional; not stored here). One thread, one step at a time.
set -e
D=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d)
g++ -O2 -o "$W/states" "$D/states.cpp"; g++ -O2 -o "$W/paths" "$D/paths.cpp"
"$W/states" ${J:-15}
"$W/paths" ${N:-16} > "$W/own.txt"; tr '\n' ';' < "$W/own.txt"; echo
python3 -I "$D/bounds.py" "$W/own.txt" $1
python3 -I "$D/leaves.py"
rm -rf "$W"
