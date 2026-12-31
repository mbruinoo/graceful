#!/bin/sh
# all parts side by side, one thread each; about a minute
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1; T=$(mktemp -d)
pids=""; for p in AD E1 E2 E3; do python3 check.py $p > $T/$p 2>&1 & pids="$pids $!"; done
bad=0; for q in $pids; do wait $q || bad=1; done
cat $T/AD $T/E1 $T/E2 $T/E3; rm -r $T; echo "exit $bad"; exit $bad
