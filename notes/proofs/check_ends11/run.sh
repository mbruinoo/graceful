#!/bin/sh
# Reader B's own programs: walk (all 65 pairs), cut, base, controls.  sh run.sh [workdir]   (2 threads; about 2.5 hours)
# Passes if walk2 prints 65 lines all CLOSED, the control prints OPEN, and cut2 reports open 0 / 0 missed.
set -e
here=$(cd "$(dirname "$0")" && pwd); W=${1:-/tmp/ends11_B}; mkdir -p "$W"; cd "$W"
F="-O3 -march=native -std=c++17 -pthread"
g++ $F -o walk2 "$here/walk2.cpp"; g++ $F -o cut2 "$here/cut2.cpp"
pairs() { for p in 0 1 2 3 4; do for q in 0 1 2 3 4 5 6 7 8 9; do [ $p -gt $q ] && continue; [ $p -eq 0 ] && [ $q -lt 5 ] && continue
  [ $1 -eq 0 ] && { [ $p -eq $q ] && continue; [ $p -eq 4 ] && [ $q -eq 8 ] && continue; }; echo -n "$p $q "; done; done; }
THREADS=2 ./walk2 0 6 4 $(pairs 0) 2>err0.txt > walk.txt
THREADS=2 ./walk2 1 7 4 $(pairs 1) 2>err1.txt >> walk.txt
echo "walk: $(grep -c ': CLOSED;' walk.txt) of 65 CLOSED"
THREADS=2 ./walk2 0 6 4 3 3 2>ctl.txt | grep -o 'pair (3,3): [A-Z]*'
./cut2 cut 60 | tail -1
seq 0 15 | xargs -P 2 -I{} sh -c './cut2 base 22 43 16 {} > part_{}.txt'
echo "base: $(cat part_*.txt | grep -c ' 0 missed') of 16 parts clean"
