#!/bin/sh
# The one command: builds and remakes every table of notes/reserve_scan_27dec.md (some hours on 4 cores;
# success counts move a little from run to run because the time limits are wall-clock).
cd "$(dirname "$0")"; set -e
g++ -O2 -std=c++17 -o reserve reserve.cpp
g++ -O2 -std=c++17 -o allcores allcores.cpp
python3 unavoidable.py 18 > tables/unavoidable.txt
for n in 7 8 9 10; do python3 -c "
from unavoidable import trees
for l in trees($n): print(*l)" | ./allcores; done > tables/allcores_small.txt
sh rates.sh
sh sink.sh
python3 rate.py
python3 scan.py
# tables/comb_lfg.txt and tables/spider2_leaf.txt: single cells
for a in "120 25 1 100" "250 48 3 200" "500 95 5 200"; do set -- $a; echo "comb $1 $2 $(PER=$3 ./reserve leaf comb $1 $2 lfg 40 1 2 $4 | cut -d" " -f6-)"; done > tables/comb_lfg.txt
for a in "60 15" "120 30" "250 41" "500 83"; do set -- $a; echo "spider2 $1 $2 $(PER=2 ./reserve leaf spider2 $1 $2 lfm 20 1 2 40 | cut -d" " -f6-)"; done > tables/spider2_leaf.txt
