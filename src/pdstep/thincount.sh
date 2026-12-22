#!/bin/bash
# thincount.sh: number of lines with cycles <= C on two thin families; "x" = search not finished
for f in p2 broom; do for C in 2 3 4 5 6; do EXACT=1 COUNT=1 timeout 28 out/c4 $C 7 < out/$f | sort -k2n | awk -v C=$C -v f=$f 'BEGIN{s=f " C=" C ":"} {s=s " " $2 ":" ($3=="all"?$4:"x")} END{print s}'; done; done
