#!/bin/sh
# Rebuild every output in this directory (g++, python3 with networkx for ../../../gentrees.py). 4 cores.
# Wall clock 8 Dec 2026: [1] ~10 s, [2] ~2 min, [3] ~6 min, [4] ~25 s, [5] ~12 min.
set -e
g++ -O2 -march=native -o lfind lfind.cpp
# [1] criteria by brute force over every tree placement, m <= 7 (SUB, IC2, decomposability) and dconv
python3 brute.py 7 > brute.out; python3 dconv.py 6 > dconv.out
# [2] hard trees (no buildable placement), n = 12..17, from one edge, cap 10 s
for f in 12 13 14 15 16 17; do awk -v f=$f '{printf "m%d_%d", f, NR; for(i=1;i<=NF;i++) printf " %s",$i; print ""}' ../leafy/missing$f.txt > hard$f.txt; done
for mv in LS LP LD; do for f in 12 13 14 15 16 17; do ./par.sh $mv 10 hard$f.txt h${f}_$mv.out; done; done
echo "P3 0-2 1-2" > p3.txt
./lfind D 10 < hard12.txt > h12_D.out; ./par.sh D 10 hard15.txt h15_D.out p3.txt
# [3] samples, cap 30 s (thin30/40 = the large2 samples; the rest generated here with rng seed 2)
mkdir -p samples; cp ../large2/samples/thin30.txt ../large2/samples/thin40.txt samples/
cp ../large2/samples/prufer40.txt samples/prufer40_old.txt
grep -v status=found ../large2/samples/noseed_big.out | awk '{print $1, substr($0, index($0,"tree=")+5)}' > samples/noseed19.txt
G=../large2/gen_large.py
python3 $G thin 50 16 2 > samples/thin50.txt; python3 $G thin 100 16 2 > samples/thin100.txt
python3 $G prufer 40 16 2 > samples/prufer40.txt; python3 $G prufer 100 16 2 > samples/prufer100.txt
python3 $G leafy 50 16 2 > samples/leafy50.txt; python3 $G leafy 80 16 2 > samples/leafy80.txt
for mv in LP LD LS LPD; do for n in 30 40; do ./par.sh $mv 30 samples/thin$n.txt samples/thin${n}_$mv.out; done; done
for f in thin50 thin100 prufer40 leafy50 noseed19 prufer40_old leafy80 prufer100; do ./par.sh LD 30 samples/$f.txt samples/${f}_LD.out; done
for f in thin30 thin40 thin50 prufer40 leafy50 thin100 leafy80; do ./par.sh D 30 samples/$f.txt samples/${f}_D.out; done
# [4] D alone, every tree n = 4..17 (edge start for even n, path 0-2-1 for odd n), cap 10 s
for n in $(seq 4 17); do python3 ../../../gentrees.py $n | awk -v n=$n '{s="t"n"_"NR; for(i=1;i<NF;i+=2) s=s" "$i"-"$(i+1); print s}' > all$n.txt
  if [ $((n%2)) = 0 ]; then ./par.sh D 10 all$n.txt all${n}_D.out; else ./par.sh D 10 all$n.txt all${n}_D.out p3.txt; fi; done
# [5] replay every witness; statistics; drawings
python3 verify.py h*.out samples/*.out all*_D.out > verify.out
for f in samples/*.out all*_D.out h*.out; do printf "%s " $f; grep -o 'status=[a-z-]*' $f | sort | uniq -c | tr '\n' ' '; echo; done > summary.out
python3 dstats.py samples/thin*_LD.out > dstats_LD.out; python3 dstats.py samples/thin*_D.out > dstats_D.out
for f in h12_D.out h15_D.out samples/thin30_D.out samples/thin40_D.out samples/thin50_D.out all12_D.out; do echo $f; python3 dnew.py $f; done > dnew.out
python3 draw.py h12_D.out m12_1 > draw_m12_1_D.out; python3 draw.py samples/thin30_D.out thin30_11_l3 > draw_thin30_11_D.out
