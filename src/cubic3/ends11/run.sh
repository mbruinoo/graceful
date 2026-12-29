#!/bin/sh
# Reruns everything src/cubic3/ENDS11.md rests on.  sh run.sh [workdir] [jobs]   (4 cores, 16 GB; about 2 hours;
# every single command is under 10 minutes).  Ends with a summary; anything other than "CLOSED ... refused 0",
# "open 0", "0 missed", "0 wrong" is a failure.
set -e
here=$(cd "$(dirname "$0")" && pwd); W=${1:-/tmp/ends11}; J=${2:-4}; mkdir -p "$W"; cd "$W"
F="-O3 -march=native -std=c++17 -pthread"
g++ $F -o walk "$here/walk.cpp"; g++ $F -o cut "$here/cut.cpp"; g++ $F -o cut48 "$here/cut48.cpp"; g++ $F -o assemble "$here/assemble.cpp"
# 1. the walk: 39 pairs (the walk itself uses 4 threads)
: > walk.txt
for pi in 0 1; do for p in 0 1 2 3 4; do for q in 0 1 2 3 4 5 6 7 8 9; do
  [ $p -gt $q ] && continue; [ $p -eq 0 ] && [ $q -lt 5 ] && continue; [ $pi -eq 0 ] && [ $p -eq $q ] && continue
  [ $pi -eq 0 ] && [ $p -eq 4 ] && [ $q -eq 8 ] && continue
  THR=4 ./walk dgij $pi $p $q 1500 2 all 2>>walk.err | head -1 >> walk.txt
done; done; done
# 2. the cut
./cut dgij 4 60 9 | tail -1 > cut.txt; ./cut48 dgij 3 60 9 | tail -1 >> cut.txt
# 3. the base, 22 to 43 nodes
seq 0 31 | xargs -P "$J" -I{} sh -c './assemble dgij all 22 43 32 {} > base_{}.txt'
./assemble dgij all48 22 43 1 0 > base48.txt
# 4. whole labellings of random long words
for s in 1 2 3 4 5 6 7; do ./assemble dgij 1000 6 150 $s | tail -1; done > random.txt
echo "walk: $(grep -c 'CLOSED.*refused 0' walk.txt) of 39"; cat cut.txt
echo "base: $(cat base_*.txt | grep -c ' 0 missed') of 32 parts clean; $(cat base48.txt | tail -1)"; cat random.txt
