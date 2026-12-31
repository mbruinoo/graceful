#!/bin/bash
# Exact labellings by the method of TWO_STARS.md; every line GRACEFUL is an independent check from the definition.
# "stars 0.2" and the controls are meant to show where the practical constants give out; odd n changes the special nodes.
cd "$(dirname "$0")"; B=${TMPDIR:-/tmp}/exact_bin; g++ -O2 -std=c++17 -o $B exact.cpp
run(){ timeout 175 $B "$@" > $B.$1.$2.$7 2>&1; }
for s in 1 2; do for k in rec bin deg5; do run $k 2000000 .25 .1 .015 .1 $s & done; run path2 2000000 .25 .1 .025 .1 $s & wait; done
run rec 1000000 .25 .1 .015 .1 3 & run path2 1000000 .25 .1 .03 .1 3 & run bin 2000000 .2 .08 .015 .1 6 & run deg5 2000000 .2 .08 .02 .1 6 & wait
run rec 40000 .25 .05 .015 .1 4 & run bin 1000000 .25 .1 .002 .1 5 & run path2 2000000 .25 .1 .015 .1 7 & wait
for s in 1 2; do for k in rec bin deg5 path2; do cat $B.$k.2000000.$s; done; done
cat $B.rec.1000000.3 $B.path2.1000000.3; echo "stars 0.2, cherries 0.08"; cat $B.bin.2000000.6 $B.deg5.2000000.6
echo "odd n"; $B rec 1000001 .25 .1 .015 .1 8 2>&1
echo "control: small n"; cat $B.rec.40000.4; echo "control: spare numbers too few"; cat $B.bin.1000000.5 $B.path2.2000000.7
