#!/bin/sh
# Rebuild every output in this directory (g++, python3; leafy validation needs ../leafy3/leafy_*.txt, cv*.out).
# 4 cores.  Wall-clock times measured 8 Dec 2026 with another job sharing the machine.
set -e
g++ -O2 -march=native -o wfind wfind.cpp
# [1] validation against the exact search (all leafy trees n = 16..20; < 1 min in total)
for n in 16 17 18 19 20; do ./wfind runs 10 < ../leafy3/leafy_$n.txt > v$n.out; python3 verify.py v$n.out; python3 cmp.py ../leafy3/cv$n.out v$n.out; done
awk '{printf "m%d", NR; for(i=1;i<=NF;i++) printf " %s",$i; print ""}' ../leafy/missing17.txt > miss17.txt
./wfind any 3 < miss17.txt > vm17.out                                     # all 998: exhausted-none (8 s)
shuf -n 2000 --random-source=<(yes) ../leafy/g17_shapes.txt | awk '{printf "%s", $1; for(i=3;i<=NF;i++) printf " %s",$i; print ""}' > g17s.txt
./wfind any 5 < g17s.txt > vg17.out; python3 verify.py vg17.out          # 2000 of 2000 found
awk -F'|' '{split($3,a," "); s=""; for(i=1;i<=length(a);i+=2) s=s" "a[i]"-"a[i+1]; split($1,h," "); print "h15_"NR"_core"h[2] s}' ../seeds/hard15.out > hard15.txt
python3 stuckpaths.py 9 > seeds.txt; python3 stuckbig.py > seeds_big.txt
head -24 hard15.txt > h15a.txt; ./wfind seed 5 seeds.txt < h15a.txt > h15a.out    # seed found = exact smallest core (24/24)
# [2] leafy samples, cap 30 s (~25 min)
mkdir -p samples
for n in 25 30 40 50; do python3 gen_large.py leafy $n 24 1 > samples/leafy$n.txt; done; python3 gen_large.py leafy 80 12 1 > samples/leafy80.txt
for f in leafy25 leafy30 leafy40 leafy50 leafy80; do ./par.sh runs 30 samples/$f.txt samples/$f.out; done
# [3a] prufer / thin, cap 30 s (~12 min)
for n in 25 30 40; do python3 gen_large.py prufer $n 16 1 > samples/prufer$n.txt; python3 gen_large.py thin $n 16 1 > samples/thin$n.txt; done
for f in prufer25 prufer30 prufer40 thin25 thin30 thin40; do ./par.sh any 30 samples/$f.txt samples/$f.out; done
# [3b, 3c] seeds for those not built from an edge (~8 + 4 min)
cat samples/prufer25.out samples/prufer30.out samples/prufer40.out samples/thin25.out samples/thin30.out samples/thin40.out | grep -v status=found | awk '{print $1, substr($0, index($0,"tree=")+5)}' > samples/noedge.txt
./par.sh seed 30 samples/noedge.txt samples/noedge_seed.out seeds.txt
grep -v status=found samples/noedge_seed.out | awk '{print $1, substr($0, index($0,"tree=")+5)}' > samples/noseed.txt
./par.sh seed 30 samples/noseed.txt samples/noseed_big.out seeds_big.txt
# [2c] leafy retries, 4 rng seeds each (~15 min)
cat samples/leafy40.out samples/leafy50.out samples/leafy80.out | awk '{split($4,a,"="); if (a[2]<0 || a[2]>=3) print $1, substr($0, index($0,"tree=")+5)}' > samples/leafyhard.txt
./retry.sh samples/leafyhard.txt samples/leafyhard_retry.out 30
python3 verify.py samples/*.out
# [4] pictures
for f in leafy40 leafy50 leafy80; do python3 describe.py samples/$f.out --stats; done > buildstats.out
python3 draw.py samples/leafy50.out leafy50_21_k8min1 > draw_leafy50_21.out
python3 draw.py samples/leafy50.out leafy50_9_k13min1 > draw_leafy50_9.out
# dead ends (tuning, kept): tune_*.out, hk*.out, hla*.out, c_*.out, c2_leafy50.out (see EXPECTED.txt)
python3 summary.py > leafy_summary.out; python3 draw.py samples/noedge_seed.out thin30_11_l3 > draw_thin30_11.out
