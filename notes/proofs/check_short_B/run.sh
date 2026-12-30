#!/bin/sh
# Reader B's check of notes/proofs/short_B_30dec.md.  sh notes/proofs/check_short_B/run.sh   (about half a minute, 4 processes)
# Needs python3 with numpy.  Prints ALL PASSED only if every check passed and every control failed as it should.
cd "$(dirname "$0")" || exit 2
D=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
one() { o=$1; shift; python3 "$@" > "$D/$o" 2>&1 || touch "$D/failed"; }
{ one 1 constants.py; one 2 small.py; one 3 whole.py diff:2 diff:3 diff:4 diff:6 2 3; } & one 4 whole.py 4 5 2x2 6 & one 5 whole.py 2x3 2x4 & one 6 whole.py 2x2x2 3x3 & wait
cat "$D"/[1-6]
if [ -e "$D/failed" ]; then echo "SOMETHING FAILED"; exit 1; fi
echo "ALL PASSED"
