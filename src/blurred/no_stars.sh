#!/bin/sh
# runs behind NO_STARS.md: 8 trees; for each up to 12 draws of the placing until every long length has a place, then exchanges (5 minutes at most). 4 threads.
cd "$(dirname "$0")" && g++ -O2 -std=c++17 -o "${TMPDIR:-/tmp}/ns" no_stars.cpp && export NS="${TMPDIR:-/tmp}/ns" SEC=300 PC=.6
for a in "gw 100000 5 800 .4 1" "gw 100000 5 800 .4 2" "gw 100000 5 800 .4 3" "gw 100000 5 800 .4 4" "gw 100000 5 800 .4 5" "gw 100000 5 800 .4 6" "rec 100000 5 800 .42 1" "gw 200000 6 2500 .4 1"; do echo "$a"; done |
 xargs -P 4 -I{} sh -c 'for t in 1 2 3 4 5 6 7 8 9 10 11 12; do r=$(TRY=$t $NS {}); [ $? -eq 3 ] || break; done; echo "== {} : draw $t
$r"'
