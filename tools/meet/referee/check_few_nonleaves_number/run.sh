#!/bin/sh
# usage: run.sh.  One thread, python3 with numpy, about a minute. Nothing is compiled or written.
set -e
here=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
for f in constants seed two_piles ends restore walk; do python3 -I "$here/$f.py"; done
