#!/bin/sh
# from the repository root:  sh notes/proofs/check_weave_B/run.sh > notes/proofs/check_weave_B/run.out     (about 7 minutes, one thread, 5 GB)
export PYTHONDONTWRITEBYTECODE=1 WEAVE_TMP=$(mktemp -d)
D=notes/proofs/check_weave_B
echo '--- the small statements'; python3 $D/hand.py
for a in '3 40 1' '4 90 2' '5 60 3'; do echo "--- random shapes, w = 3^k; k, seconds, seed: $a"; python3 $D/trees.py own $a | tail -n 3 | cut -c1-900; done
echo '--- three legs at the width of the page, w = 729'; python3 $D/trees.py w729 '[(16000001,16000001,16000001),(9000001,70000,40000001)]'
echo '--- trees of the other builders'; python3 $D/compare.py A2; python3 $D/compare.py writer; python3 $D/compare_A1.py
rm -r "$WEAVE_TMP"
