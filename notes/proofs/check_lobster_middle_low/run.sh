#!/bin/sh
# sh run.sh DIR          the check of the theorem at distance 23 (ends on opposite sides) and 17 (both on one side); other distances: OPP=.. SAME=..
#                        it does: room sums, end pieces, endings, jump (about 25 seconds; small.txt comes from the scratch store, needs SCRATCH_URL)
# MAKE=1 sh run.sh DIR   makes small.txt, end.txt and jump.txt anew first (about 1 minute)
# TABLES=1 ..            my checker on the two large tables of the writer (about 1 minute)          TESTS=1 ..   whole labellings (about 2 minutes on 4 cores)
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/lobster_low_B}; mkdir -p $D; T=../../../tools/scratch/scratch.py; G="g++ -O2 -std=c++20 -march=native -pthread -w"
labels() { for f in blocks labels; do [ -f $D/$f ] || { python3 $T get lobster/lob_anyletters_B_$f.gz $D/$f.gz; gunzip -f $D/$f.gz; }; done; }
python3 room.py; $G -o $D/check check.cpp
if [ -n "$MAKE" ]; then labels; $G -o $D/ms make_small.cpp; $G -o $D/mt make_tree.cpp; $G -o $D/mj make_jump.cpp; $D/mj > jump.txt
  for i in 0 1 2 3; do $D/ms $D/blocks $D/labels 11 18 $i 4 > $D/s$i 2> $D/o$i & done; wait; sort $D/s0 $D/s1 $D/s2 $D/s3 > $D/small.txt
  python3 start_heavy.py > $D/hs & python3 start_good.py $D/o0 $D/o1 $D/o2 $D/o3 > $D/gs; wait; { CMAX=24 BUD=1000000 DEP=6 $D/mt G < $D/gs; $D/mt H < $D/hs; } > end.txt
elif [ ! -f $D/small.txt ]; then python3 $T get lobster/lob_middle_low_B_small.txt.xz $D/small.txt.xz; xz -df $D/small.txt.xz; fi
$D/check $D
[ -z "$TABLES$TESTS" ] || [ -f $D/l18.core ] || { python3 $T get lobster/lob_middle_low32.tar.xz $D/t.tar.xz; tar xJf $D/t.tar.xz -C $D; }
HV="h0 h13 h16 h19 h23"; LI="l0 l12 l14 l15 l16 l17 l18"
[ -z "$TABLES" ] || { $G -o $D/ct check_tables.cpp; $D/ct H 32 25 $D $HV & $D/ct L 32 18 $D $LI; wait; }
[ -z "$TESTS" ] || { labels; $G -o $D/build build.cpp; $G -o $D/oroute original_route.cpp; X="$D/blocks $D/labels $D/small.txt"
  $D/check $D spoil | grep -i "exchanged\|changed"; $D/build $X pairs 23 110 400 1 & $D/build $X pairs 23 98 3000 11 & $D/build $X pairs 32 160 200 2 & $D/build $X pairs 32 138 1200 12 & wait
  $D/build $X endings 23 0 4 13 & $D/build $X same 17 80 4000 14 & $D/build $X same 17 90 300 4 & wait
  for s in 21 22 23; do python3 original_rule.py $s 32 $((110+s)) 40 > $D/nr$s & done; wait; cd ../check_lobster_middle; cat $D/nr21 $D/nr22 $D/nr23 | $D/oroute $D/blocks $D/labels $D $HV $LI; }
