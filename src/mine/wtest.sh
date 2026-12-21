#!/bin/bash
# wtest.sh FILE CAP [PLUS=1] [CLASS=A]: rule waiting = pathwidth + PLUS, each tree with its own bound; 4 processes
cd "$(dirname "$0")"; P=out/w_$$; python3 pathwidth.py < $1 > $P.t
for k in $(cut -f1 $P.t | sort -u); do awk -F'\t' -v k=$k '$1==k{print $2}' $P.t > $P.k$k; bash big.sh ${4:-A} $P.k$k $2 waiting=$((k + ${3:-1})) | sed "s/^/pathwidth $k: /"; done; rm $P.*
