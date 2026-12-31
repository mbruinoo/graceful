#!/bin/sh
# from the repository root:  sh notes/proofs/check_leafy_B/run.sh      (about 2 minutes; needs numpy, networkx)
export OMP_NUM_THREADS=2 OPENBLAS_NUM_THREADS=2
cd "$(dirname "$0")"
for p in ranges law modes counts finish start; do echo "== $p.py"; python3 $p.py; done
