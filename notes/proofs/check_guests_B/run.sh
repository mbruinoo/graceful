#!/bin/sh
# Reader B's check of guests_B_29dec.md. One command: sh notes/proofs/check_guests_B/run.sh  (a few minutes, 4 cores)
set -e
cd "$(dirname "$0")"
T=$(mktemp -d)
g++ -O2 -std=c++17 -w -o "$T/check" check.cpp
# MODE SEED TREES [guests per stretch | most junctions]
"$T/check" t1 1 400 6      > $T/1 &
"$T/check" t2 2 400 6      > $T/2 &
"$T/check" j 4 200 3       > $T/3 &
"$T/check" j 5 80 6        > $T/4 &
wait
"$T/check" lead1 3 400 10  > $T/5 &
"$T/check" t1 6 40 20      > $T/6 &
"$T/check" j 7 10 12       > $T/7 &
wait
cat $T/?
# controls: every damaged labelling must be refused
for d in 1 2 3; do for m in t1 t2; do DAMAGE=$d "$T/check" $m 9 100 4; done; done
DAMAGE=1 "$T/check" j 9 40 3
rm -rf "$T"
