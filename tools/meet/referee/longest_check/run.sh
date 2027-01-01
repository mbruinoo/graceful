#!/bin/sh
# usage: ./run.sh [builddir]  -- one thread; about 10 minutes in all, each step under 9
cd "$(dirname "$0")" || exit 1
B=${1:-$(mktemp -d)}; export PYTHONDONTWRITEBYTECODE=1
g++ -O2 -o "$B/direct" direct.cpp || exit 1
python3 check_expand.py "$B/direct"
python3 check_B.py "$B/direct" 6 16
python3 check_B.py "$B/direct" 17 17
python3 check_steps.py
python3 check_B_large.py
python3 check_A_small.py "$B/direct"
