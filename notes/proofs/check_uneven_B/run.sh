#!/bin/sh
# own check for uneven_B_31dec.md; numpy, scipy, networkx; about a minute and a half on 4 cores
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1; T=$(mktemp -d)
python3 t_small.py 12 7 > $T/a & python3 t_more.py lemmas 25 > $T/b & python3 t_more.py adverse 40 > $T/c & python3 t_more.py families 35 > $T/d & wait
python3 t_more.py controls 1 > $T/e & for i in 0 1 2; do python3 t_big.py $i 40 > $T/f$i & done; wait
cat $T/a $T/b $T/c $T/d $T/e $T/f0 $T/f1 $T/f2 | sed 's/np.float64(\([0-9.]*\))/\1/g' > run.out; rm -r $T
