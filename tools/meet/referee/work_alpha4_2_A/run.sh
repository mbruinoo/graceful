#!/bin/sh
# Referee A on 0123abcde, from the repository alone. Needs python-sat (pip install python-sat) for decide.py.
# About 20 minutes; the word check up to 27 nodes is most of it. Under 8 GB.
set -e
S=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); trap 'rm -rf "$W"' EXIT; cd "$S"
xz -dc "$S/../../../../src/lobster/deg4/auto3/rows_0123abcde.txt.xz" > "$W/rows.txt"
python3 -B check.py "$W/rows.txt"                       # every row from the definition
python3 -B words.py 20                                  # trees of the class against words, 5 to 20 nodes
g++ -O3 -march=native -std=c++17 -o "$W/walk" walk.cpp
"$W/walk" "$W/rows.txt" walk                            # all words, all lengths
"$W/walk" "$W/rows.txt" words 27 "$W/missed27.txt"      # words of at most 27 nodes without a chain
python3 -B decide.py "$W/missed27.txt"                  # parity, or SAT: the 30 trees
python3 -B build.py "$W/rows.txt"                       # joins, 1,000 each; 1,000 whole words
python3 -B extra.py "$W/rows.txt" "$W/missed27.txt"     # parity = family; builder = walk program
