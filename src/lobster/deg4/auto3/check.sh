#!/bin/sh
# The letter set 0123abcde from the repository alone: every row from the definition, two walks, 2,500 built trees.
# Usage: sh src/lobster/deg4/auto3/check.sh      (about 10 minutes, most of it indep_b; under 4 GB)
set -e
S=$(cd "$(dirname "$0")" && pwd); W=$(mktemp -d); trap 'rm -rf "$W"' EXIT
xz -dc "$S/rows_0123abcde.txt.xz" > "$W/rows.txt"
python3 -I "$S/../check_rows.py" "$W/rows.txt" | tail -1
g++ -O3 -march=native -std=c++17 -pthread -o "$W/collect" "$S/collect.cpp"
REFUSED="$W/ref" "$W/collect" "$W/rows.txt" walk edabc0123 | tail -1
g++ -O3 -march=native -std=c++17 -o "$W/indep_b" "$S/indep_b.cpp"
"$W/indep_b" 0123abcde "$W/rows.txt" | tail -1
python3 -I "$S/../auto/trees.py" "$W/rows.txt" 0123abcde 2000 500 | tail -1
