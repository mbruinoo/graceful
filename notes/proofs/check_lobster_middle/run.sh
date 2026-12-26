#!/bin/sh
# sh run.sh DIR          fetches the tables (scratch store; needs SCRATCH_URL) and runs the proof's computations; the last line of `check` must be ALL SHOWN
# MAKE=1 sh run.sh DIR   makes the end tables anew instead (about 5 minutes on 4 cores)          TESTS=1 also builds whole labellings (1 to 2 minutes)
set -e; cd "$(dirname "$0")"; H=$PWD; D=${1:-/tmp/lobster_middle_B}; mkdir -p $D; T=$H/../../../tools; CC="g++ -std=c++20 -O3 -march=native -pthread -w"
$CC -o $D/check check.cpp; $CC -o $D/build build.cpp; N="e0 e13 e16 e19 e23"
if [ -n "$MAKE" ]; then A=$T/meet/referee/work_lobster_middle_A; $CC -I$A -o $D/make_end make_end.cpp; (cd $A; for r in "0 12" "13 15" "16 18" "19 22" "23 37"; do set -- $r; $D/make_end $1 $2 $D/e$1; done)
  $CC -I$T/meet/referee/work_middle_cut_A -o $D/make_jump make_jump.cpp; $D/make_jump 12 13 | cmp - jump.txt
elif [ ! -f $D/e23.core ]; then python3 $T/scratch/scratch.py get lobster/lob_middle_B_end.tgz $D/end.tgz; tar xzf $D/end.tgz -C $D; fi
$D/check $D 37 $N
[ -z "$TESTS" ] || { $D/check $D 37 $N spoil=2 | grep damaged; BIG=124 BIGF=98 $D/check $D 37 $N | tail -1            # the remark on 125
  for f in blocks labels; do [ -f $D/$f ] || { python3 $T/scratch/scratch.py get lobster/lob_anyletters_B_$f.gz $D/$f.gz; gunzip -f $D/$f.gz; }; done; B="$D/build $D/blocks $D/labels $D"
  t() { o=$1; shift; "$@" > $D/$o.log 2>&1; }
  t t1 $B 4300 1000 200 11 $N & t t2 $B 5700 1000 120 12 $N & t t3 $B 3700 1000 240 13 $N & t t4 $B 4100 1000 200 16 $N & wait
  t t5 $B 540 125 3000 21 $N & t t6 $B 1000 125 1000 23 $N & OTHER=40 SAME=1 t t7 $B 2150 1000 160 14 $N & OTHER=250 t t8 $B 2750 1000 160 15 $N & wait; cat $D/t?.log; }
