#!/bin/sh
# checks for notes/proofs/middle_case.md; a few seconds
cd "$(dirname "$0")" && for f in budget laws parity height; do echo "== $f"; python3 -B $f.py || exit 1; done
