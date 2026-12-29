#!/bin/sh
# Reader B's check of ../long_arms_8_B_29dec.md. About 15 minutes on 4 cores. Sizes and counts are in the output lines.
cd "$(dirname "$0")"; D=${1:-/tmp/long_arms_8_B}; mkdir -p "$D"
g++ -O3 -march=native -std=c++17 -pthread -o "$D/oracle" oracle.cpp || exit 1
export ORACLE="$D/oracle"
ulimit -s unlimited                      # the piece search recurses deeply on long pieces
python3 check.py rough 200 1 > "$D/1"
python3 check.py rough 200 2 > "$D/2"
python3 check.py rough 24 3 onecolour > "$D/3"   # control: pieces of one colour, end places must fall out of range
python3 check.py rough 40 4 lopsided > "$D/4"    # control: one branch far over 2.9 times the other; the bound must break
python3 check.py real 1 8 1 > "$D/5" &
python3 check.py real 1 8 2 > "$D/6" &
python3 check.py real 2 1 5 > "$D/7" &
python3 check.py real 1 4 1 noD > "$D/8" &       # control: colour counts ignored in the joining edges; must be wrong
wait
cat "$D"/[1-8]
