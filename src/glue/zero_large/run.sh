#!/bin/sh
# Everything for notes/zero_anywhere.md (needs networkx, ortools, matplotlib).  About 10 minutes, one thread.
cd "$(dirname "$0")"
python3 rows.py                                   # the table, every class of N mod 48
python3 build.py 10 1500 40 2                     # the proof as a program, on all small and many random cores
for s in 3 4 5 6; do python3 pile.py $s 2 14; done   # exact search: all v that are not p, no leaf or next to one
python3 pile.py 5 15 30; python3 pile.py 6 15 30
python3 pile.py 7 2 12; python3 pile.py 7 13 24; python3 pile.py 8 2 16
for k in K1 K2 K3 K4 K5 K6 K7 K9; do python3 kernel.py $k 1,3,5,7 8 first | cut -c1-400; done   # how the odd rows were found
python3 ../../figs/zero_anywhere.py
