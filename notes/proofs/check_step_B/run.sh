#!/bin/sh
# Reader B's check of notes/proofs/step_B_30dec.md.  sh notes/proofs/check_step_B/run.sh   (about 30 seconds, at most 4 threads)
# Needs python3 with numpy.  Prints ALL PASSED only if every check passed and every control failed as it should.
# These are finite pieces at small k. The theorem's size (10^24 k^4 edges) is far beyond any program.
cd "$(dirname "$0")" || exit 2
D=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1
one() { python3 "$1.py" > "$D/$1" 2>&1 || touch "$D/failed"; }
one lattice & one lemma & one cov & wait
one llt & one whole & one constants & one attack & wait
for f in lattice lemma cov llt whole constants attack; do echo "--- $f"; cat "$D/$f"; done
if [ -e "$D/failed" ]; then echo "SOMETHING FAILED"; exit 1; fi
echo "ALL PASSED"
