#!/bin/sh
# usage: run.sh.  One thread, python3 with numpy, about a minute; nothing is compiled or written.
set -e
here=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 "$here/check.py"; python3 "$here/repair.py"
