#!/bin/bash
# ex2.sh CLASS RULE N [CAP]: every tree on N dots, two passes: exhaustive dive capped at CAP s per tree (default 1), then randomised restarts
# (rbig, 20 s) on the undecided ones. Prints FOUND / NONE / UNDECIDED totals and the trees without a chain.
cd "$(dirname "$0")"; C=$1; R=$2; n=$3; cap=${4:-1}; T=$(mktemp -d out/ex2.XXXX); split -n r/4 out/trees$n.txt $T/p
for f in $T/p??; do ./wy $C --exhaust --cap $cap --rule "$R" < $f > $f.r & done; wait
for f in $T/p??; do awk 'NR==FNR{b[FNR]=$6; next} b[FNR]!="FOUND"{print "-1 -1", $0}' $f.r $f; done > $T/left
echo "$C $R n=$n pass 1: found $(cat $T/p??.r | grep -c FOUND) of $(wc -l < out/trees$n.txt), left $(wc -l < $T/left)"
if [ -s $T/left ]; then ./par.sh $C 20 $T/left $R; sed 's/^/   no chain found: /' $T/left.left | head -5; fi; rm -r $T
