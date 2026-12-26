#!/bin/sh
# sh run.sh DIR          room sums, then fetches the two end tables (scratch store; needs SCRATCH_URL) and checks them; each check must end with ALL SHOWN
# MAKE=1 sh run.sh DIR   makes the tables anew first (about 45 minutes on 4 cores)      TESTS=1 also builds whole labellings
set -e; cd "$(dirname "$0")"; H=$PWD; D=${1:-/tmp/lobster_low}; mkdir -p $D; T=$H/../../../tools; CC_="g++ -std=c++20 -O3 -march=native -pthread -w"
HV="h0 h13 h16 h19 h23"; LI="l0 l12 l14 l15 l16 l17 l18"
python3 room_low.py | tail -1; $CC_ -o $D/check check_low.cpp; $CC_ -o $D/build build_low.cpp
if [ -n "$MAKE" ]; then $CC_ -o $D/make make_low.cpp; cd $T/meet/referee/work_lobster_middle_A # types.txt is there
  for r in "0 12" "13 15" "16 18" "19 22" "23 25"; do set -- $r; CC=32 $D/make $1 $2 $D/h$1; done
  for r in "0 11" "12 13" "14 14" "15 15" "16 16" "17 17" "18 18"; do set -- $r; CC=32 LIGHT=1 $D/make $1 $2 $D/l$1; done
elif [ ! -f $D/l18.core ]; then python3 $T/scratch/scratch.py get lobster/lob_middle_low32.tar.xz $D/t.tar.xz; tar xJf $D/t.tar.xz -C $D; fi
CC=32 $D/check $D 25 $HV; CC=32 LIGHT=1 $D/check $D 18 $LI
[ -z "$TESTS" ] || { CC=32 $D/check $D 25 $HV spoil=2 | grep damaged; CC=32 LIGHT=1 $D/check $D 18 $LI spoil=2 | grep damaged
  for f in blocks labels; do [ -f $D/$f ] || { python3 $T/scratch/scratch.py get lobster/lob_anyletters_B_$f.gz $D/$f.gz; gunzip -f $D/$f.gz; }; done; cd $H/../../../notes/proofs/check_lobster_middle # jump.txt is there
  B="$D/build $D/blocks $D/labels $D"; $B 135 32 6000 1 $HV $LI; $B 170 32 3000 2 $HV $LI; $B 300 32 2000 3 $HV $LI; SAME=1 $B 100 21 3000 4 $HV $LI
  export ALL=1; $B 150 32 6000 11 $HV $LI; $B 200 32 1500 12 $HV $LI; $B 260 32 600 13 $HV $LI; $B 400 32 150 14 $HV $LI; }
