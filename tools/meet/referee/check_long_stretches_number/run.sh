#!/bin/sh
# usage: run.sh.  One thread, python3; cover.py needs ortools. Nothing is compiled or written.
set -e
here=$(cd "$(dirname "$0")" && pwd)
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1
python3 "$here/constants.py"; python3 "$here/pieces.py"; python3 "$here/cover.py"
