#!/bin/sh
# Reruns the repaired walk on all 65 pairs; about 3 hours on 4 cores ((0,9) alone took up to 80 minutes).
# The file name cert64.txt is from before (0,9) closed; it now holds all 65.  Thread order varies, so rounds differ.
# Passes if the last line is "closed 65 of 65".  sh check.sh [workdir]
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
sed 's/out(4)/out(2)/; s/t<4;t++)th/t<2;t++)th/; s/time(0)-tp<1500/time(0)-tp<10600/g; s/round<200/round<100000/' "$here/multi.cpp" | sed "s#\"\.\./#\"$here/../#" > two.cpp
g++ -O3 -march=native -std=c++17 -pthread -I"$here" -o two two.cpp
RR=7 THR=64 ./two dgij 1 0 0 1500 2 all 0 9 2>>err.txt >> out.txt
echo "closed $(grep -c '^bad-coverers 0 .*CLOSED.*refused 0' out.txt) of 65"
