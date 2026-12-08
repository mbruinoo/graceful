#!/bin/sh
# retry.sh IN OUT CAP: each tree with WSEED=1..4 in parallel (runs mode); all four lines kept in OUT
IN=$1; OUT=$2; CAP=$3; : > $OUT
while read -r line; do
  for s in 1 2 3 4; do echo "$line" | WSEED=$s ./wfind runs $CAP > $OUT.s$s & done; wait
  cat $OUT.s1 $OUT.s2 $OUT.s3 $OUT.s4 >> $OUT
done < $IN; rm -f $OUT.s?
