#!/bin/sh
# Referee A, midpoint rule. About 15 seconds, one thread, no build.
# Optional argument: the OEIS b-file of A006967, fetched separately (not kept here).
cd "$(dirname "$0")" || exit 1
python3 -B alltrees.py 4 11 && python3 -B nums.py "$@"
