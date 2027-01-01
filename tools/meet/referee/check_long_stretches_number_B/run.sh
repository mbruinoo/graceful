#!/bin/sh
# usage: run.sh.  One thread, python3 with numpy and ortools; about 4 minutes. Nothing is compiled or written.
# join_exceptions.py takes a seed and the number of trees.
set -e
here=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
for f in constants finite width layer; do python3 "$here/$f.py"; done
python3 "$here/join_exceptions.py" 1 2
