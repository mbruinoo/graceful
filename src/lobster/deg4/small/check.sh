#!/bin/sh
# README 43.6 from the repository alone: the two machine lemmas' table part, with the small table rows.txt.xz.
# Runs reader B's unchanged row check and walk (tools/meet/referee/work_alpha4_B).  About 2 minutes on 4 cores, under 1 GB.
# Usage: sh src/lobster/deg4/small/check.sh
set -e
S=$(cd "$(dirname "$0")" && pwd); B="$S/../../../../tools/meet/referee/work_alpha4_B"
W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
xz -dc "$S/rows.txt.xz" > "$W/rows.txt"
python3 -I "$B/check.py" "$W/rows.txt"                                  # every row, from the definition
g++ -O3 -march=native -std=c++17 -pthread -o "$W/walk" "$B/walk.cpp"
"$W/walk" "$W/rows.txt" walk edabc012                                    # Machine Lemma A
"$W/walk" "$W/rows.txt" words 27 "$W/missed27.txt"                       # Machine Lemma B (i)
sort "$W/missed27.txt" > "$W/a"; sort "$B/missed27.txt" > "$W/b"
cmp "$W/a" "$W/b" && echo "the words to 27 nodes left over are exactly reader B's 269: (ii) to (iv) apply unchanged"
