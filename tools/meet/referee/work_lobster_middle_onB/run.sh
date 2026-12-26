#!/bin/sh
# sh run.sh DIR   all programs of the second referee on reader B; DIR holds B's end tables (made by notes/proofs/check_lobster_middle/run.sh DIR).  About 3 minutes on 4 cores
set -e; cd "$(dirname "$0")"; H=$PWD; A=$H/../work_lobster_middle_A; D=$1; CC="g++ -std=c++20 -O3 -march=native -pthread -w"
$CC -o $D/windowB windowB.cpp; $CC -I$A -o $D/piece piece.cpp
# copy of referee A's builder: main renamed, and a separator put into two cache keys (without it (…0, side 1, place 2) and (…, side 0, place 12) share a key)
sed -e 's/^int main(/int bmain(/' -e "s/string key=w+char('0'+s)+to_string(P)/string key=w+char('0'+s)+\",\"+to_string(P)/" -e "s/char('0'+s0\*2+sy)+to_string(P)/\"|\"+char('0'+s0*2+sy)+\",\"+to_string(P)/" $A/buildA.cpp > $D/buildA_nomain.cpp; $CC -I$D -I$A -o $D/conc conc.cpp
python3 roomB.py ../../../../notes/proofs/check_lobster_middle/room.txt
for a in "10 6" "12 6" "13 6" "14 6" "12 99" "14 99" "14 8"; do $D/windowB $a; done
$D/piece 22020210201 1 8 0  12201210101 1 6 0  2111010101012 0 14 1
sh dump.sh $D $D/dump.txt; cd $A
echo "layouts: D = damaged and accepted (all), N = damaged and refused (sample), U = undamaged (sample)"
for j in 0 1 2 3; do awk -v j=$j 'NR%4==j' $D/dump.txt | $D/conc L $D 60 1 > $D/lay$j.log 2>&1 & done; wait
grep -h '^  ' $D/lay?.log | head -12 | cut -c1-330 || true; grep -h '^[DNU]' $D/lay?.log | awk '{n=$NF; $NF=""; s[$0]+=n} END{for(k in s) print k, s[k]}' | sort
for a in "1000 4400 6000 11" "1000 5500 5000 12" "125 700 60000 13" "125 700 1500 15 B"; do $D/conc S $a > $D/s"$(echo $a | tr ' ' _)".log & done; wait; cat $D/s1*.log
