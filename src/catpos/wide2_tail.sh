#!/bin/sh
# Surplus 2, sizes $1 to $2: fill lists the pairs without a simple cut (all words up to 62 nodes; from 63 on only words with a small or listed piece near the balance point, the rest is the window check), mid settles them (first with reader B's search, WB=1; from 50 nodes on).
export RUN3=1 TM=8 YM=27 WB=1
for n in $(seq $1 $2); do
  if [ $n -le 62 ]; then export ALL=1; else unset ALL; fi
  out/fill out/badU2.txt $n $n 2 out/t$n.a >> out/tail_fill.txt 2>/dev/null || echo "n=$n fill FAILED" >> out/tail_fill.txt
  python3 listed.py out/badU2.txt $YM $n $n | out/cuts 2 $n $n 18 5 out/badU2.txt out/t$n.b -2 >> out/tail_listed.txt || echo "n=$n cuts FAILED" >> out/tail_listed.txt
  cat out/t$n.a out/t$n.b | cut -d' ' -f1 | python3 -c 'import sys; print("\n".join(sorted({min(w,w[::-1]) for w in map(str.strip,sys.stdin) if w})))' | grep . > out/t$n.in
  if [ -s out/t$n.in ]; then BADOUT=out/t$n.bad out/mid 2 16 24 out/badU2.txt 65536 < out/t$n.in >> out/tail_mid.txt 2>/dev/null; else echo "n=$n nothing left after cuts" >> out/tail_mid.txt; fi
  # pairs still open: reader B's search alone, longer
  if [ -s out/t$n.bad ]; then out/b2/base $n 3000 30000 out/t$n.bad >> out/tail_long.txt 2>&1; fi
  rm -f out/t$n.a out/t$n.b out/t$n.in
done; echo done >> out/tail_mid.txt
