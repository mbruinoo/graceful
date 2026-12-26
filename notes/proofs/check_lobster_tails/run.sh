# Reader B, lobster tails: every computation of section 8 of lobster_tails_26dec.md.   sh run.sh DIR   (needs SCRATCH_URL; about 1 minute on 4 cores; MAKE=1: about 15 more)
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/tails}; mkdir -p $D; S=../../../tools/scratch/scratch.py
for f in blocks cuts parity read small agree; do g++ -O2 -march=native -pthread -w -o $D/$f $f.cpp; done
for f in lob_tails_refA_blocks lob_tails_refA_blocks59 lob_tails_B_small; do [ -f $D/$f ] || { python3 $S get lobster/$f.gz $D/$f.gz; gunzip -f $D/$f.gz; }; done
$D/parity all 8 13; $D/parity turn 19 30; $D/agree 19 60; $D/parity ends 19 80                 # sections 1, 2
$D/cuts sides 19 80 | awk '{if($NF>m)m=$NF} END{print "sides: largest difference",m}'; $D/cuts same 19 60; $D/cuts cut 44 54 12                         # section 3
$D/cuts one 10020202020202020202020202020202020202001 9 | grep -E " 2 (9|10|11) |sum"           # section 5
$D/blocks 73 80 $D/lob_tails_refA_blocks || true                                                 # section 5: the three pairs not reached are printed
$D/blocks 59 72 $D/lob_tails_refA_blocks59 $D/lob_tails_refA_blocks 2> $D/open59                 # section 6
$D/read 19 58 11 44 $D/open59 $D/lob_tails_B_small                                               # section 6
[ -z "$MAKE" ] || $D/small 19 58 11 44 $D/open59 > $D/new_small                                  # makes that file anew
$D/cuts strip 47 64 14                                                                           # section 7
awk 'NR%97==0{t=$7;$7=$9;$9=t;print}' $D/lob_tails_refA_blocks > $D/spoilt; $D/blocks 73 73 $D/spoilt 2>/dev/null | head -1    # spoilt labellings must be refused
awk 'NR%97==0{$5+=1;print}' $D/lob_tails_refA_blocks > $D/shifted; $D/blocks 73 73 $D/shifted 2>/dev/null | head -1             # block marked one sum too late
