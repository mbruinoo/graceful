#!/bin/sh
# As wide_base.sh, for surplus 2 (HALF.md): sizes $1 to $2; needs out/badU2.txt from unify (18 to 33 nodes, RUN3=1, margin 5).
export RUN3=1
for n in $(seq $1 $2); do out/cuts 2 $n $n 18 5 out/badU2.txt out/v$n.un 0 >> out/wide2_cuts.txt; awk '$1!=p{print $1; p=$1}' out/v$n.un > out/v$n.in; if [ -s out/v$n.in ]; then BADOUT=out/v$n.bad out/mid 2 16 24 out/badU2.txt 65536 < out/v$n.in >> out/wide2_mid.txt 2>/dev/null; else echo "n=$n nothing left after cuts" >> out/wide2_mid.txt; fi; rm -f out/v$n.un out/v$n.in; done; echo done >> out/wide2_mid.txt
