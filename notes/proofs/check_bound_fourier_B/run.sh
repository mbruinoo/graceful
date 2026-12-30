#!/bin/sh
# Reader B's check of notes/proofs/bound_fourier_B_30dec.md.  sh notes/proofs/check_bound_fourier_B/run.sh   (about 1 minute, at most 4 processes)
# Needs python3 with numpy.  Prints ALL PASSED only if every check passed and every control failed as it should.
cd "$(dirname "$0")" || exit 2
D=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
one() { python3 "$1.py" > "$D/$1" 2>&1 || touch "$D/failed"; }
one lemma & one whole & one regions & { one constants; one counts; one averages; one conditional; } & wait
for f in constants lemma counts averages regions conditional whole; do echo "--- $f"; cat "$D/$f"; done
if [ -e "$D/failed" ]; then echo "SOMETHING FAILED"; exit 1; fi
echo "ALL PASSED"
