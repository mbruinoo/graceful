#!/bin/sh
# Checks for notes/zero_two_piles.md, one thread, no binaries. Needs networkx for the exhaustive parts.
set -e; cd "$(dirname "$0")"
# 1. the list as written: one pass, no second try, huge piles
for n in 3 4 5 6 7; do python3 -B written.py all $n; done
for s in 1 2; do python3 -B written.py random 1000 $s; done
for s in 1 2 3 100; do python3 -B written.py ways 1000 $s; done
for s in 1 2 3; do python3 -B written.py odd 1500 $s; done
for s in 1 2 100 101; do python3 -B written.py even 3000 $s; done
python3 -B written.py full 150 1
python3 -B shallow.py 1000
# 2. moderate piles, free numbers drawn again after a clash, labellings tested from the edges
python3 -B flip.py
for n in 3 4 5 6 7; do python3 -B two_piles.py all $n 200; done
python3 -B two_piles.py all 8 200 0 2; python3 -B two_piles.py all 8 200 1 2
python3 -B two_piles.py 1500 1
for s in 1 2 100 101; do python3 -B two_piles.py ways 1000 $s; done
python3 -B two_piles.py linear 1000 1
python3 -B two_piles.py small 3 16 16; python3 -B two_piles.py small 4 20 20; python3 -B two_piles.py small 5 14 14; python3 -B two_piles.py small 6 8 8
