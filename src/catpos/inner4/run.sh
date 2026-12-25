#!/bin/sh
# INNER4: all programs but the long part of the size certificate. run.sh OUTDIR (about 8 minutes on 4 processors)
set -e; D=$(cd "$(dirname "$0")" && pwd); O=${1:-/tmp/inner4}; mkdir -p "$O"; F="-O3 -march=native -std=c++17 -fopenmp -w"; REF="$D/../../../tools/meet/referee/inner3_A"
for p in lemma1 lemma2 lemma3 follow; do g++ $F -o "$O/$p" "$D/$p.cpp"; done
python3 "$D/layouts.py" 40                                        # section 2: joints against the definition
for q in "L0 S I" "L1 L2 R2" "L4 L7" "L6 W"; do python3 "$D/test_conds.py" 20000 $q & done; wait     # section 2: size conditions against the joints
"$O/lemma1" 5 30 1200 | cut -c1-400                               # Lemma 1; about 3 minutes
"$O/lemma2" 0 27 20 60; "$O/lemma2" big 24 120                    # Lemma 2
"$O/lemma3" 0 12 14 60; "$O/lemma3" 13 inf 14 60                  # Lemma 3
for s in 3 4 5 6; do python3 "$D/test_sizes.py" 300 $s & done; wait     # section 5: hypotheses of the certificate on real words
sh "$D/chain.sh" 14000 "$O/n14" 900 1000 1500 2000 2200 2500 # section 5, t from 900 to 2,500
python3 "$D/bounds.py" 900                                        # section 6
t(){ python3 "$D/pairs.py" $1 $2 $3 $4 | "$O/follow" 20 | tail -1; }
t 40000 90 130 21; t 40000 150 250 22; t 40000 300 400 1; t 6000 300 3000 5; t 6000 900 1100 2; t 3000 2800 3200 3; t 400 13500 14500 11       # section 7
(cd "$REF"; python3 words_y.py 300 1000 3000) | "$O/follow" 20 | tail -1
