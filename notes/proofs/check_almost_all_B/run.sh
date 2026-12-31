#!/bin/sh
# all checks of almost_all_B_31dec.md; about two minutes on 4 threads, 2 GB
cd "$(dirname "$0")"; T=$(mktemp -d); python3 table_B.py
g++ -O2 -march=native -fopenmp -o $T/law law.cpp && python3 tab.py > $T/tab.txt
for a in "4 40111 1e-8" "6 2430013 1e-9" "6 12150067 1e-10"; do $T/law $a < $T/tab.txt; done
for a in "3 3000" "3 3001" "9 9001" "9 20000"; do python3 ranges.py $a & done; wait
