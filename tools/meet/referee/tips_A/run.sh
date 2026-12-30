#!/bin/sh
# Referee A, GUESTS.md "Third part". The labeller (reader B's oracle) only proposes; every whole tree is tested in tips.py.
cd "$(dirname "$0")"; D=${1:-/tmp/tips_A}; mkdir -p "$D"
g++ -O3 -march=native -std=c++17 -o "$D/oracle" ../../../../notes/proofs/check_long_arms_8_B/oracle.cpp || exit 1
export ORACLE="$D/oracle"; ulimit -s unlimited
python3 lem.py                                                        # the lemma's table, exhaustive on small integers
for s in $(seq 1 40); do python3 tips.py 1 $s; done                   # height 1
for s in $(seq 201 224); do F=24000 TIPS=starC,starL,one ZTOP=1 AR=IV python3 tips.py 1 $s; done   # arrangement IV
for s in $(seq 301 308); do MU=700 F=45000 DMAX=280 TIPS=starC,starL python3 tips.py 1 $s; done    # large colour difference
for s in $(seq 1 26); do python3 tips.py 2 $s; done                   # height 2
for c in flipG offbyone; do for s in $(seq 1 10); do python3 tips.py 1 $s $c; done; done          # controls
