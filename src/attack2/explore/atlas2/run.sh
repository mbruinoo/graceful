#!/bin/sh
# Rebuild the atlas and every .out file in this directory (about 10 minutes on 4 cores, ~1.1 GB of data).
set -e
g++ -O2 -march=native -o atlas atlas.cpp
mkdir -p data_ld data_g
ALL=1 ./atlas 12 data_g 2> run_all12.log      # every graceful placement m <= 12, LD/L/D flags: ~2.5 min
./atlas 13 data_ld 2> run_ld13.log            # LD-buildable placements m <= 13: ~5 min
python3 verify_closure.py 9 data_ld           # brute-force closure, m <= 9
python3 verify_fields.py data_ld 9            # stored fields against Python recomputation
python3 universal.py data_g 12 LD L D G > universal_g12.out
python3 universal.py data_ld 13 LD L D > universal_ld13.out
python3 describe.py data_g 12 > describe_g12.out
python3 describe.py data_ld 13 > describe_ld13.out
python3 tight.py data_g 12 LD > tight_g12.out
python3 single.py data_ld 13 > single_ld13.out
python3 zero.py data_ld LD > zero_ld13.out; python3 zero.py data_g G > zero_g12.out; python3 zero.py data_ld D > zero_ld13_D.out
python3 hered.py data_ld 12 > hered_ld12.out    # ~8 min
python3 hered2.py data_ld 10 > hered2_ld10.out
