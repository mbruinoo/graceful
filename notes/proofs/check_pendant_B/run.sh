#!/bin/sh
# about one minute; needs python3 with numpy, and g++.  Run from anywhere:  sh notes/proofs/check_pendant_B/run.sh
set -e
cd "$(dirname "$0")"
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
export BIN="$T" TMPDIR="$T" OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
g++ -O2 -o "$T/final" final.cpp
python3 rowcheck.py
python3 lemma3.py
python3 trees.py
