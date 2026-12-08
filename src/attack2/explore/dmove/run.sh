#!/bin/bash
# Rebuild everything in this folder (4 cores).  Nothing here is committed; samples/*.out are run logs (< 1 MB each).
set -e
g++ -O2 -march=native -o dfind dfind.cpp; g++ -O2 -march=native -o dexh dexh.cpp
# spiders, D only, cap 5 s; exact confirmation of every non-found one by the plain search dexh
for N in 20 21 30 31 40 50; do python3 gen.py spiders3 $N > samples/sp3_$N.txt; ./par.sh 5 samples/sp3_$N.txt samples/sp3_$N.out; done
for N in 32 33 34 35 36 37 38 39; do python3 gen.py spiders3 $N; done > samples/sp3_32to39.txt; ./par.sh 5 samples/sp3_32to39.txt samples/sp3_32to39.out
grep sp6_13_20 samples/sp3_40.txt > sp6_13_20.txt; ./dexh < sp6_13_20.txt
grep -F -w -f <(grep -v status=found samples/sp3_50.out | awk '{print $1}') samples/sp3_50.txt > samples/sp3_50_nf.txt
./dexh < samples/sp3_50_nf.txt > samples/sp3_50_nf_dexh.out
grep thin100_15 ../legmove/samples/thin100.txt > t15.txt; ./dexh < t15.txt > t15_dexh.out          # ~15 min
cp ../legmove/samples/thin100.txt /tmp/legthin100.txt; ./par.sh 30 /tmp/legthin100.txt samples/legthin100_D.out
# families at n = 100, 200 (seed 3), D only, cap 30 s; then L+D at 100; heuristics test
for N in 100 200; do for f in thin prufer leafy cater; do g=$f; [ $f = prufer ] && g=unif; python3 gen.py $f $N 16 3 > samples/$g$N.txt; done
  python3 gen.py spiders3r $N 16 3 > samples/sp3r$N.txt; done
(for N in 100; do python3 gen.py path 100; python3 gen.py path 101; python3 gen.py binary 100; python3 gen.py binary 99; python3 gen.py binary 127; done) > samples/struct100.txt
(python3 gen.py path 200; python3 gen.py path 201; python3 gen.py binary 200; python3 gen.py binary 199; python3 gen.py binary 255) > samples/struct200.txt
./runfam.sh 30 D
for h in 1 2; do ./par.sh 30 samples/unif100.txt samples/unif100_D_h$h.out HEUR=$h; done
for f in thin100 unif100 leafy100 sp3r100; do ./par.sh 30 samples/$f.txt samples/${f}_LD.out MOVES=LD; done
# spider ladder; recipes by formula
(for N in 10 20 40 80; do k=$(( (N-2)/2 )); python3 gen.py spider 1,$k,$((N-2-k)); k=$(( (N-1)/3 )); python3 gen.py spider $k,$k,$((N-1-2*k)); python3 gen.py spider 2,$(( (N-3)/2 )),$((N-3-(N-3)/2)); done) > samples/ladder.txt
./par.sh 30 samples/ladder.txt samples/ladder_D.out; python3 showspider.py samples/ladder_D.out > ladder_show.out
python3 pathrule.py 4 5 6 7 10 11 20 21 40 80 501 502 1000 1001 > pathrule.out
python3 spiderrule.py grid 100,200,201 300,100,101 1,249,250 250,1,2 167,166,167 333,333,334 500,250,251 7,75,76 > spiderrule.out
head -1 samples/unif200.txt | CHECK=1 ./dfind 40 > /dev/null; head -1 samples/thin100.txt | CHECK=1 MOVES=LD ./dfind 20 > /dev/null
python3 ../legmove/verify.py samples/*.out > verify.out
