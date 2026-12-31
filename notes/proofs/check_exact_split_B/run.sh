#!/bin/sh
# at most 4 processes; about a minute and a half. Output: run.out
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1
t=$(mktemp -d)
(python3 check.py small; python3 check.py big 60; python3 check.py big 150; python3 thm_a.py) >$t/1 2>&1 &
(python3 check.py rand 700 1; python3 check.py control) >$t/2 2>&1 &
python3 check.py rand 900 2 >$t/3 2>&1 &
python3 check.py big 400 >$t/4 2>&1 &
wait; cat $t/1 $t/2 $t/3 $t/4 >run.out; rm -r $t
