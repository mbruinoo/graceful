#!/bin/sh
# Reruns the repaired walk on the 64 closed pairs (all but pi=1 (0,9)); about 2 hours on 4 cores.
# Passes if the last line is "closed 64 of 64".  sh check.sh [workdir]
set -e
here=$(cd "$(dirname "$0")" && pwd); W=${1:-/tmp/ends11_A}; mkdir -p "$W"; cd "$W"
g++ -O3 -march=native -std=c++17 -pthread -o walkfix "$here/walkfix.cpp"
g++ -O3 -march=native -std=c++17 -pthread -o multi "$here/multi.cpp"
: > out.txt; odd=""
for p in 0 1 2 3 4; do for q in 0 1 2 3 4 5 6 7 8 9; do
  [ $p -gt $q ] && continue; [ $p -eq 0 ] && [ $q -lt 5 ] && continue
  [ $p -eq 0 ] && [ $q -eq 9 ] || odd="$odd $p $q"
  [ $p -eq $q ] && continue; [ $p -eq 4 ] && [ $q -eq 8 ] && continue
  THR=64 ./walkfix dgij 0 $p $q 1500 2 all 2>>err.txt | head -1 >> out.txt
done; done
RR=6 THR=64 ./multi dgij 1 0 0 1500 2 all $odd 2>>err.txt >> out.txt
echo "closed $(grep -c '^bad-coverers 0 .*CLOSED.*refused 0' out.txt) of 64"
