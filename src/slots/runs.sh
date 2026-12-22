#!/bin/sh
# the long exact runs, one after another (three threads, about 10 minutes together)
export OMP_NUM_THREADS=3 BAL=1
DEG=3 PC=2 out/sets 14 17 > out/cut3_17.txt 2> out/cut3_17.log
DEG=4 PC=2 out/sets 4 16 > out/cut4_16.txt 2> out/cut4_16.log
DEG=4 out/sets 17 17 > out/d4_17.txt 2> out/d4_17.log
