#!/bin/sh
# own check for every_depth_B_31dec.md; numpy, scipy; about 75 s on 4 cores
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1; T=$(mktemp -d)
python3 sort.py 1 20 > $T/a & python3 sort.py 2 20 > $T/b & python3 plan.py 0 25 > $T/c & python3 plan.py 1 25 > $T/d & wait
python3 deep.py four 18 > $T/e & python3 deep.py five 18 > $T/f & python3 deep.py kinds 18 > $T/g & python3 deep.py control 1 > $T/h & wait
cat $T/a $T/b $T/c $T/d $T/e $T/f $T/g $T/h > run.out; rm -r $T
