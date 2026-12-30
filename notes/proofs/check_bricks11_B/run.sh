#!/bin/sh
# Reader B's check of bricks11_B_30dec.md. Needs g++ and python3; 4 processes; under 10 minutes on 4 cores.
set -e
cd "$(dirname "$0")"
g++ -O2 -march=native -o lab lab.cpp -lpthread
python3 -u small.py
python3 -u check89.py 0.4
python3 -u check10.py
