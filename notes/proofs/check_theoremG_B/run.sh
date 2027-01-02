#!/bin/sh
# about 4 minutes, one thread; the binary goes to a temporary folder. ends_B needs about 4 GB.
set -e
cd "$(dirname "$0")"; T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
python3 constants_B.py | tail -3
python3 start_B.py 13 1200
python3 loose_B.py 200
g++ -O2 -std=c++17 -o "$T/ends_B" ends_B.cpp
for i in 1 2 3 4; do "$T/ends_B" $i 32768 11000000 $((i%4)); done
