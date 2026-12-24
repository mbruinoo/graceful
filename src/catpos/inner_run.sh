#!/bin/sh
# numbers of INNER2.md. sh inner_run.sh DIR ; about 1 minute on 4 cores
set -e; O=${1:-/tmp/inner}; mkdir -p $O; C=../../notes/proofs/check_aprime; F="-O3 -march=native -std=c++17 -fopenmp -I $C"
g++ $F -o $O/tables $C/tables.cpp; for p in top build corner corner_cut pieces; do g++ $F -o $O/$p inner_$p.cpp; done; [ -f $O/T ] || $O/tables 25 400 3 $O/T >/dev/null 2>&1
for z in "44 200" "52 200" "64 200" "80 150" "100 100" "130 50"; do set -- $z; (python3 inner_words_rnd.py $1 $2 5; python3 inner_words_adv.py $1 $2 5; python3 inner_words_fam.py $1) | python3 inner_nonu.py > $O/w$1; done
for n in 44 52 64 80 100 130; do echo "== $n"; CK=1 HS=1 FOUR=1 $O/top $O/T 5 3 12 < $O/w$n; done
for n in 60 90; do (python3 inner_words_rnd.py $n 60 8; python3 inner_words_adv.py $n 60 8) > $O/b$n; $O/build $O/T 6 1 < $O/b$n; done
