#!/bin/sh
# usage: run.sh <new empty build folder outside the repository>.  One thread, about 20 seconds.
set -e
here=$(cd "$(dirname "$0")" && pwd); out=${1:?give a build folder outside the repository}
export PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
python3 "$here/moves.py"
python3 "$here/exchange.py"
g++ -O2 -o "$out/count" "$here/count.cpp"
"$out/count" 400 1
