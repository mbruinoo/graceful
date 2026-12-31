#!/bin/sh
cd "$(dirname "$0")" && OMP_NUM_THREADS=1 python3 run.py 2>&1 | tee run.out
