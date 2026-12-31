#!/bin/sh
# from the repository root: sh notes/proofs/check_vanishing_B/run.sh   (about 3 minutes, one thread)
set -e
cd "$(dirname "$0")"
python3 exponents.py
python3 corner.py
