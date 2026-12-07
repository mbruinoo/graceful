#!/bin/sh
# Rebuild every output in this directory (g++, python3 with networkx). Times on 4 cores, Dec 2026.
set -e
g++ -O2 -march=native -o cvsearch cvsearch.cpp
g++ -O2 -march=native -o twinnable twinnable.cpp
for n in 8 10 12 13 14 15 16 17 18 19 20; do python3 gen.py $n > leafy_$n.txt; done      # all leafy trees
for n in 12 13 14 15 16 17; do ./cvsearch 2 < leafy_$n.txt > cv$n.out; done              # least runs (<= 13 s)
./cvsearch 3 < leafy_18.txt > cv18.out                                                    # ~45 s
./cvsearch 3 < leafy_19.txt > cv19.out; ./cvsearch 3 < leafy_20.txt > cv20.out            # ~10 / ~40 min
for n in 12 13 14 15 16 17 18 19 20; do python3 verify.py cv$n.out; done                 # replay every witness
python3 tabulate.py 12 20 > tab12_20.out; python3 tabulate2.py 12 20 > tab2_12_20.out
python3 describe.py 16 20 star,spider,caterpillar,other > multirun_described.out
python3 genstar.py 8 22 > star_8_22.txt; ./cvsearch 3 < star_8_22.txt > star_8_22.out    # star skeletons (~4 min)
python3 verify.py star_8_22.out star_8_22.txt
python3 gengrid.py 3 4 10 > k3.txt; python3 gengrid.py 4 2 6 > k4.txt     # three / four arms (~2 / ~20 min)
./cvsearch 2 < k3.txt > k3.out; ./cvsearch 3 5000000 < k4.txt > k4.out
python3 verify.py k3.out k3.txt; python3 verify.py k4.out k4.txt
python3 three.py 40; python3 threearm.py 8 16 > threearm.out; python3 spider3.py > spider3.out
python3 ladder.py > ladder.out; python3 examples.py > examples.out
python3 topup.py > topup.out; python3 topup2.py > topup2.out
./twinnable < coronas.txt > twinnable_coronas.out; ./twinnable < base1.txt > twinnable_base1.out
python3 twinarms.py 12 > twinarms.out; python3 twinset.py 11 > twinset.out
# dead end, partial (killed after ~20 min): SINGLE=1 ./cvsearch 6 < star_8_18.txt > single_8_18.out
