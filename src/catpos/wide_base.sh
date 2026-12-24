#!/bin/sh
# Base for WIDE.md, sizes $1 to $2 (needs out/bad1.txt from unify, 16 to 34 nodes).  For each size: cuts lists the pairs without a simple cut among all words of the class, mid settles them.
export RUN3=1
for n in $(seq $1 $2); do out/cuts 1 $n $n 18 5 out/bad1.txt out/w$n.un 0 >> out/wide_cuts.txt; awk '$1!=p{print $1; p=$1}' out/w$n.un > out/w$n.in; if [ -s out/w$n.in ]; then CERT=out/w$n.cert BADOUT=out/w$n.bad out/mid 1 16 24 out/bad1.txt 65536 < out/w$n.in >> out/wide_mid.txt 2>/dev/null; else echo "n=$n nothing left after cuts" >> out/wide_mid.txt; fi; rm -f out/w$n.un out/w$n.in; done; echo done >> out/wide_mid.txt
