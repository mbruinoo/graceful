#!/bin/sh
# Rebuild every output in this directory (needs g++, python3; reads ../leafy/g<n>_shapes.txt from leafy/run.sh).
set -e
g++ -O2 -march=native -o orders orders.cpp
for M in F0 F1 F2 F3 F4; do ./orders 14 $M > orders_$M.out; done       # restricted build orders, n <= 14
./orders 17 F1 > orders_F1_17.out                                       # leafy-hereditary builds, n <= 17 (~10 s)
g++ -O2 -march=native -o recv2 recv2.cpp && ./recv2 16 > recv2.out      # receivers inside leafy trees (~35 s)
g++ -O2 -march=native -o zero2 zero2.cpp && ./zero2 15 > zero2.out      # who carries 0 (leafy except at z)
ANCHORED=1 ./zero2 16 > anchor0.out                                     # same, builds with no gap-0 insertion
g++ -O2 -march=native -o starcorona starcorona.cpp && ./starcorona 7 > starcorona.out
g++ -O2 -march=native -o conveyor conveyor.cpp
./conveyor 13 > conveyor.out; ./conveyor 17 > conveyor17.out            # ends + one conveyor
./conveyor 17 twins > conveyor_twins17.out                              # ... + adjacent-sibling insertions
./conveyor 17 k2 > conveyor_k2_17.out                                   # at most two conveyors (~70 s, ~3 GB)
NOENDS=1 ./conveyor 16 > conveyor_noends.out                            # caterpillar seed, then one conveyor
STARSEED=1 NOENDS=1 ./conveyor 16 > conveyor_starseed.out               # star seed, then one conveyor
python3 sprout.py 10 > sprout.out                                       # twin then sprout
python3 checklemma.py 9 > checklemma.out                                # conveyor lemma on every placement
python3 dia4conv.py > dia4conv.out                                      # Theorem D construction, random checks
python3 dia4cover.py 18 > dia4cover.out                                 # coverage of Theorem D
python3 example.py > example.out                                        # worked example
python3 look8.py > look8.out
