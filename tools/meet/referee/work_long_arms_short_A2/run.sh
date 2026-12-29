#!/bin/sh
# Referee A2 on long_arms_short_B_29dec.md, sections 4 and 7. About 4 minutes.
cd "$(dirname "$0")" && g++ -O3 -o lab lab.cpp && python3 tableB.py && python3 count.py &&
python3 trees.py 4 40 1 && python3 trees.py 4 600 2 && python3 trees.py 4 600 3 &&
python3 trees.py 7 200 4 && python3 trees.py 7 200 5 &&
python3 boundary.py &&
python3 trees.py 4 100 9 BREAK && python3 trees.py 7 60 9 BREAK && python3 damage.py
