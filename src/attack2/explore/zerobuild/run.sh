#!/bin/bash
# run.sh INSTFILE MOVES CAP OUTBASE [SEED] : 4 parallel shards; out/OUTBASE.out, chains/OUTBASE.chain.
# Search settings come from the environment (HEUR, RESERVE, ...).
f=$1; M=$2; C=$3; b=$4; S=${5:-11}; rm -f out/$b.out.? chains/$b.chain.?
for i in 0 1 2 3; do awk -v i=$i 'NR%4==i' $f | ./zb $M $C $S chains/$b.chain.$i > out/$b.out.$i & done; wait
cat out/$b.out.? > out/$b.out; cat chains/$b.chain.? > chains/$b.chain 2>/dev/null; rm -f out/$b.out.? chains/$b.chain.?
