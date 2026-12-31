#!/bin/sh
set -e
cd "$(dirname "$0")"
g++ -O3 -march=native -o search search.cpp
python3 run.py
rm -f search
