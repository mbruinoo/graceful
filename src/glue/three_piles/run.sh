#!/bin/sh
# three_piles: the list of notes/zero_three_piles.md carried out. One thread; each line under 9 minutes and under 3 GB; about 50 minutes in all.
cd "$(dirname "$0")"
for n in 3 4 5; do python3 -B build.py all $n 3 20000; done
for i in 0 1 2 3; do python3 -B build.py all 6 3 20000 $i 4; done
python3 -B build.py all 4 4 0
python3 -B build.py all 5 4 0 0 3          # a third of the cases; "1 3" and "2 3" are the rest
python3 -B build.py 200 1
python3 -B build.py 200 2
python3 -B build.py linear 80 1
python3 -B build.py linear 80 2
python3 -B build.py 200 3                  # seed 3: first used after the last change
python3 -B build.py linear 60 3
