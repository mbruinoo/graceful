#!/bin/sh
# Reader B's check of ../top_junction_B_29dec.md: whole trees, tested from the definition. About an hour on 4 cores.
cd "$(dirname "$0")"; D=${1:-/tmp/top_junction_B}; mkdir -p "$D"
g++ -O3 -march=native -std=c++17 -o "$D/oracle" ../check_long_arms_8_B/oracle.cpp || exit 1
export ORACLE="$D/oracle"
ulimit -s unlimited                      # the piece search recurses deeply on long pieces
{ for s in JJJ-equal JEE-equal JEE-small-E JJE-small-E JEE-small-J JJJ-ratio KEE; do for k in 1 2 3; do echo "$s $k"; done; done
  echo "JEE-equal-20 1"; echo "JEE-small-E-20 1"
  for c in offbyone nocolour nohalf; do echo "JEE-equal 2 $c"; echo "JJJ-ratio 2 $c"; done; } |
  xargs -P 4 -I{} sh -c 'python3 check.py {}' | sort
