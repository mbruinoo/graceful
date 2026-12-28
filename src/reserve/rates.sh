#!/bin/sh
# tables/rate_lfg.txt: share of single loose cores (rule lfg) that finish, random trees. ~40 min on 4 cores.
cd "$(dirname "$0")"; : > tables/rate_lfg.txt
cell(){ echo "$1 $2 $3 $(PER=$4 timeout 1800 ./reserve leaf $1 $2 $3 lfg 60 1 2 $5 | cut -d' ' -f6-)" >> tables/rate_lfg.txt; }
(for r in 9 11 13 15 18; do cell random 60 $r 1 120; done; for r in 15 18 21 25 30; do cell random 120 $r 1 200; done) &
(for r in 25 30 36 43 52; do cell random 250 $r 2 300; done) &
(for r in 40 48 57 68 81; do cell random 500 $r 5 600; done) &
(for r in 75 95 120 150; do cell random 1000 $r 15 900; done) &
wait
