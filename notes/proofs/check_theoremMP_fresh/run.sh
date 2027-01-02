#!/bin/sh
# about 6 minutes, one thread; about 1 GB. Binaries and the tree list go to a temporary folder.
# ALL=1 adds the slower whole trees (5 to 8 minutes each, 2 GB): all nodes of even degree at the start; shortened edges.
set -e
cd "$(dirname "$0")"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 constants_fresh.py
python3 average_fresh.py
g++ -O2 -std=c++17 -o "$T/start" start_fresh.cpp
for n in 12 13 14 15; do python3 ../../../src/gentrees.py $n; done > "$T/trees"; "$T/start" < "$T/trees"
g++ -O2 -std=c++17 -o "$T/whole" whole_fresh.cpp
for s in "1 plain" "2 plain" "5 onehub" "6 onehub"; do "$T/whole" $s; done
echo "control: the helpers are forgotten in the parity (B1); these seeds must stop at 5.5:"
for s in 2 4 8; do CONTROL=1 "$T/whole" $s plain | tail -1; done
if [ -n "$ALL" ]; then for s in "1 long" "16 inner" "17 inner"; do "$T/whole" $s; done; fi
