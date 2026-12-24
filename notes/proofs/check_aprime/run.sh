#!/bin/sh
# Everything the proof in ../aprime_24dec.md rests on, and its cross-checks. About 10 minutes on 4 cores. Usage: sh run.sh [builddir]
set -e; O=${1:-/tmp/aprime}; mkdir -p $O; F="-O3 -march=native -std=c++17 -fopenmp"
for p in direct tables small walk fam settle tails ends rnd carry tail_second; do g++ $F -o $O/$p $p.cpp; done
for n in 18 19 20 21 22 23 24; do $O/direct $n 20000000 | tail -1; done       # sizes 18-24, search alone
$O/tables 25 400 3 $O/T                                                      # tables of pieces, and their self-test
$O/small $O/T 25 42; LIST=1 $O/small $O/T 43 43 > $O/l43; tail -1 $O/l43; $O/settle $O/T $O/l43   # sizes 25-43, every word
$O/walk $O/T 44 107 > $O/w; grep -c "not closed 0" $O/w                      # sizes 44-107: 64 lines
$O/fam $O/T 110 $O/w                                                         # families C, Z, E, F, and the words the walk left
$O/tails $O/T 25 29 6; $O/tails $O/T 30 32 6 x                               # Tail Lemma
for n in 25 26 27 28 29 30 31 32; do $O/tail_second $n 600; done              # Tail Lemma, second program
$O/rnd $O/T 44 85 2000000                                                    # the walk against full random words
python3 recipe.py few 66 70; python3 recipe.py 4000 66 130 1; python3 recipe.py 1000 130 600 2   # the hand part, read literally
python3 recipe.py 1500 66 95 11 list > $O/c; $O/carry $O/T $O/c              # and carried out
$O/ends $O/T 18 26; $O/walk $O/T 27 107 E | grep -c "not closed 0"; python3 recipe_ends.py 400     # section 8
