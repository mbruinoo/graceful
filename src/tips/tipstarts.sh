#!/bin/sh
# tipstarts.sh : the exact start lines behind section 2 of WRITEUP.md -> tipstarts.txt (about a minute on 4 cores; a part that is cut by the time limit keeps its finished lines)
for a in "3 13 1 1 1" "7 11 3 1 1" "10 8 3 1 1" "7 11 3 2 2" "8 9 3 2 2" "10 6 4 2 2"; do timeout 60 out/tipstart $a > out/ts_$(echo $a | tr ' ' _) & done; wait
grep -h '| exact | least t [0-9]' out/ts_* | sort -u > tipstarts.txt
grep -h '| exact |' out/ts_* | cut -d'|' -f1-3 | sort -u > out/ts_exact
