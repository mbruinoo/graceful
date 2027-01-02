#!/bin/sh
# sh run.sh DIR : builds in DIR (outside the repository) and repeats every number of notes/spare_leaf_plant.md. About 2 minutes, one thread.
set -e
H=$(cd "$(dirname "$0")" && pwd); D=$1; mkdir -p "$D"
for p in classes rule2 top twostars; do g++ -O3 -std=c++17 -o "$D/$p" "$H/$p.cpp"; done
python3 -B "$H/check.py" 7 "$D"
for n in 2 3 4 5 6 7 8 9 10 11 12; do "$D/classes" $n | tail -1; done
for a in "2 60" "3 60" "4 40" "5 30" "6 22" "7 17" "8 14" "9 12"; do "$D/rule2" $a; done
for a in "8 20" "9 16" "10 16" "11 12" "13 14"; do ODD=1 "$D/rule2" $a; done
for a in "2 30" "3 30" "4 24" "5 24" "6 22" "7 17"; do "$D/top" $a | tail -1; done
