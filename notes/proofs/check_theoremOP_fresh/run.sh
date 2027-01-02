#!/bin/sh
# Fresh reader's check of Theorem OP. Python 3 only, one thread, about six minutes.
set -e
cd "$(dirname "$0")"
PYTHONDONTWRITEBYTECODE=1; export PYTHONDONTWRITEBYTECODE
python3 rows46.py                        # the 46 rows (rows46.py all: the 82; -v prints the lengths)
python3 table.py 16                      # does a tree fall through the table of section 5?
python3 table.py 12 norepair             # the same without repair R3: one tree does
python3 chain.py                         # heads stay high, chains of up to 1000 heads
python3 run_plus.py 0 20000 200 46 226   # Theorem 2+, real size
python3 run_plus.py 20000 20040 20000 46 226   # large rests
python3 run_plus.py 30000 33000 200 46 141     # room made tight on purpose
python3 run_plus.py 20000 20020 20000 46 142
python3 run_tag.py 0 9000 46 226         # tags at every place they can have
python3 run_tag.py 0 4000 46 141
python3 spoil.py                         # seven spoilt lines, each noticed
