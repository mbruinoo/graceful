# Reader B, Statement T: the check of lobster_anyletters_26dec.md.   sh run.sh DIR     (needs SCRATCH_URL for the two lists; check: about 1 minute on 4 cores)
# TESTS=1: the tests of section 6 too (about 2 minutes more).   MAKE=1: make the two lists anew (referee A's blocksA first, 11 minutes; then about 3)
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/anyletters_B}; mkdir -p $D; S=../../../tools/scratch/scratch.py; A=../../../tools/meet/referee/work_anyletters_A
for f in check tests below; do g++ -std=c++20 -O3 -march=native -pthread -w -o $D/$f $f.cpp; done
if [ -n "$MAKE" ]; then g++ -std=c++20 -O3 -march=native -pthread -w -o $D/make make.cpp; g++ -O3 -march=native -pthread -w -o $D/blocksA $A/blocksA.cpp; $D/blocksA 16 $D/B16
  rm -f $D/BLOCKS $D/LABELS; touch $D/BLOCKS $D/LABELS; $D/make $D/B16 $D/BLOCKS $D/LABELS 26 25 19; $D/make $D/B16 $D/BLOCKS $D/LABELS
else [ -f $D/BLOCKS ] || { python3 $S get lobster/lob_anyletters_B_blocks.gz $D/b.gz; gunzip -c $D/b.gz > $D/BLOCKS; python3 $S get lobster/lob_anyletters_B_labels.gz $D/l.gz; gunzip -c $D/l.gz > $D/LABELS; }; fi
$D/check $D/BLOCKS $D/LABELS                                    # the proof's computations; last line must be ALL SHOWN (0 open)
[ -z "$TESTS" ] || { cd $D; ./tests BLOCKS LABELS spoil; ./tests BLOCKS LABELS build 7 160 160 | tail -2; ./tests BLOCKS LABELS brute 26 | tail -2; ./tests BLOCKS LABELS brute 27 | tail -2; ./tests BLOCKS LABELS far 62 | tail -4
  awk 'NR%400!=0' BLOCKS > fewer; ./check fewer LABELS | grep -E "38:|open \(|NOT" || true      # one block in 400 left out: must not be complete
  ./below BLOCKS LABELS; }                                      # section 8
