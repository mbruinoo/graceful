#!/bin/sh
# usage: run.sh.  One thread, python3 with numpy; nothing is compiled or written.
set -e
here=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for p in constants selection pairs passes; do python3 "$here/$p.py"; done
