#!/bin/sh
# usage: run.sh.  One thread, python3 with numpy; nothing is compiled or written.  About 2 minutes.
set -e
here=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
for p in constants exact process heights; do python3 "$here/$p.py"; done
