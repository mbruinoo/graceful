#!/bin/bash
# exact.sh "CLASSES" "SIZES" SMAX: exact verdict of every opening of every tree (op --opening), as feature tables out/x_CLASS_n.tsv
cd "$(dirname "$0")"
for C in $1; do for n in $2; do echo "$C $n"; done; done | xargs -P 4 -L 1 bash -c './op $0 --opening '$3' < out/trees$1.txt | python3 op2tsv.py $0 > out/xr_$0_$1.tsv; ./feats < out/xr_$0_$1.tsv > out/x_$0_$1.tsv; wc -l out/x_$0_$1.tsv'
