#!/bin/sh
# Referee A's own check of GUESTS.md (about 30 minutes; the junction shapes are the slow part).
here=$(cd "$(dirname "$0")" && pwd); W=${1:-/tmp/guests_A}; mkdir -p "$W"; cp "$here"/*.py "$here"/s.cpp "$W"; cd "$W"
g++ -O3 -march=native -std=c++17 -o s s.cpp
python3 one.py a 1 60; python3 one.py b 2 60; python3 one.py a 5 60; python3 one.py b 5 60
for s in b0 bQ cut; do python3 j.py $s 7 8; done
