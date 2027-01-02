#!/bin/sh
# Checks for notes/zero_one_pile_rest.md. About 5 minutes, one thread. "sh run.sh long": also a part of L = 4 and 5, and ways with one node with branches (an hour or more).
set -e
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
T=$(mktemp -d); trap 'rm -r "$T"' EXIT
g++ -O2 -w -o "$T/closeup" ../zero_finish/closeup.cpp; g++ -O2 -w -o "$T/openings" openings.cpp; O="$T/openings"; C="$T/closeup"
echo "== the closing tables"; python3 tables.py check
echo "== every word of contents, L = 2 and 3"; python3 words.py 2 $O $C; python3 words.py 2 $O $C 1 2078460; python3 words.py 3 $O $C
echo "== bare ways, L = 2 to 7"; for L in 2 3 4 5 6 7; do python3 words.py $L $O $C 1 1200000 bare; done
echo "== bare ways stretched, L = 6 to 53"; python3 stretch.py $O $C 6,7 all; python3 stretch.py $O $C 8 P
echo "== the moves E0, E1, O2 and the zones alone"; python3 build.py 4 $C 7
if [ "$1" = long ]; then python3 words.py 4 $O $C 29; python3 words.py 5 $O $C 1499; python3 stretch.py $O $C 6,7 all c0; python3 stretch.py $O $C 6,7 all 0c; fi
