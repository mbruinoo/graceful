#!/bin/bash
# Reader B's third set of programs for surplus 2 (after widen.sh). Order: what matters most first. Resumable: finished sizes are skipped.
export OMP_NUM_THREADS=${T:-4}
for n in $(seq 14 31); do grep -qs '^n=' out/b$n.txt || bin/base $n > out/b$n.txt; done
tail -qn1 out/b[0-9]*.txt | grep '^n=' > out/base.txt
cat out/b1[4-9].txt out/b2?.txt out/b30.txt | grep ^BAD > big/bad.all; python3 ../check_wide/mkbad.py
has(){ grep -qs "^n=$1 " $2; }
for n in $(seq 85 97); do has $n out/sweep_part.txt || bin/sweep out/bad.txt $n big/p$n.txt 18 >> out/sweep_part.txt; done
for n in $(seq 64 -1 41); do has $n out/sweep.txt || bin/sweep out/bad.txt $n big/s$n.txt >> out/sweep.txt; has $n out/dem.txt || bin/dem big/bad.all $n big/s$n.txt >> out/dem.txt; done
for n in $(seq 65 84); do has $n out/sweep.txt || bin/sweep out/bad.txt $n big/s$n.txt >> out/sweep.txt; done
for n in $(seq 32 40); do has $n out/dem.txt || bin/dem big/bad.all $n all >> out/dem.txt; done
echo done >> out/dem.txt
