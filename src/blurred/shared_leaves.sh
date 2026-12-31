#!/bin/sh
# four jobs side by side, then one table (output: shared_leaves.out)
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1; t=$(mktemp -d)
python3 shared_leaves.py 100,5 100,200 400,500 > $t/1 & python3 shared_leaves.py 400,20 > $t/2 &
python3 shared_leaves.py 1200,3 > $t/3 & python3 shared_leaves.py 1200,100 > $t/4 & wait
head -1 $t/1; for i in 1 2 3 4; do tail -n +2 $t/$i; done
