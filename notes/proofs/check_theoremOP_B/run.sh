#!/bin/sh
# Reader B's check of Theorem OP. Python 3 only, one thread, about two minutes.
set -e
cd "$(dirname "$0")"
PYTHONDONTWRITEBYTECODE=1; export PYTHONDONTWRITEBYTECODE
python3 rows.py                          # the 82 rows, first program
python3 ../check_theoremZ_B/rows.py      # the same table, second program (reader B of Theorem Z)
python3 test_lemma1.py 300 20000         # Lemma 1 alone, F = 2^226 s
python3 run_small.py 12 9                # all small rests, both theorems
python3 run_build.py 0 12000 200 1       # Theorem 1, random
python3 run_build.py 0 6000 200 2        # Theorem 2, random
python3 run_build.py 0 12000 120 2+      # Theorem 2+, random (own lead)
python3 run_long.py 1                    # long thin trees: m and u at every place of a long path
