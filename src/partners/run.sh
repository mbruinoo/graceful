#!/bin/sh
# Rebuilds the numbers in notes/partners.md.  usage: run.sh BUILDDIR   (outside the repository). About 45 minutes, one thread.
# expected.md was written before any run.
set -e
S=$(cd "$(dirname "$0")" && pwd); B=${1:?build directory}; mkdir -p "$B"; cd "$B"
export PYTHONDONTWRITEBYTECODE=1
g++ -O3 -march=native -std=c++17 -o partners "$S/partners.cpp"
# all trees, every leaf: 4..10 nodes for the four metrics; 11 and 12 for nodes
python3 "$S/jobs.py" trees 4 10 > j10.txt
for m in nodes strict conn len; do ./partners $m < j10.txt > $m.txt; echo "== $m"; python3 "$S/sum.py" $m.txt; done
for n in 11 12; do python3 "$S/jobs.py" trees $n $n > j$n.txt; ./partners nodes < j$n.txt > nodes$n.txt; python3 "$S/sum.py" nodes$n.txt; done   # 12 takes ~17 min
# all leaves pooled, each labelling of T used at most (number of leaves) times
python3 "$S/jobs.py" trees 4 10 pool > pool.txt; ./partners nodes < pool.txt > pooln.txt; echo "== pooled"; python3 "$S/sum.py" pooln.txt
# paths (SHARES lines go to shares.txt); 16 nodes takes ~4 min
: > paths.txt; : > shares.txt
for n in $(seq 4 16); do python3 "$S/jobs.py" path $n > jp.txt; SHARES=1 ./partners nodes 64 < jp.txt >> paths.txt 2>> shares.txt; done
cat paths.txt shares.txt
for m in strict conn len; do echo "== paths $m"; for n in $(seq 6 15); do python3 "$S/jobs.py" path $n > jp.txt; ./partners $m 128 < jp.txt; done; done
# random trees on 13 and 14 nodes (time-limited, so the counts depend on the machine)
PARTNERS="$B/partners" timeout 520 python3 "$S/sample.py"
python3 "$S/../figs/partners.py"
