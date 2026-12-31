#!/bin/sh
# from the repository root:  sh notes/proofs/check_spread_B/run.sh > notes/proofs/check_spread_B/run.out     (about 5 minutes, one thread, 5 GB)
export PYTHONDONTWRITEBYTECODE=1 WEAVE_TMP=$(mktemp -d)
D=notes/proofs/check_spread_B
python3 $D/sorting.py
for a in 'random B 5 25 30000 7' 'random A 5 5 70000 4' 'spider A 5 9 2000000' 'spider B 6 24 2400000' 'random B 6 2 70000 3'; do echo "--- spread.py $a"; python3 $D/spread.py $a; done
rm -r "$WEAVE_TMP"
