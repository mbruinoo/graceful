#!/bin/sh
# parts side by side, 4 threads in all; about a minute
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1; T=$(mktemp -d)
OPENBLAS_NUM_THREADS=2 python3 check.py T5 > $T/T5 2>&1 & a=$!
python3 check.py T4 > $T/T4 2>&1 & b=$!
( python3 check.py A > $T/A 2>&1 && python3 check.py T1 > $T/T1 2>&1 && python3 check.py T3 > $T/T3 2>&1 && python3 check.py T2 > $T/T2 2>&1 ) & c=$!
bad=0; for q in $a $b $c; do wait $q || bad=1; done
cat $T/A $T/T1 $T/T2 $T/T3 $T/T4 $T/T5; rm -r $T; echo "exit $bad"; exit $bad
