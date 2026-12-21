#!/bin/bash
# tables.sh N: tables for split.py: out/tl$n (throat dots of every rooted tree, >= 2 spares, spares not asked for) and out/hh$n (all rooted trees H: does one line with the root on slot 0 serve every leaf)
for n in $(seq 2 $1); do [ $n -ge 3 ] && { [ -s out/r$n.2.txt ] || python3 ../bigpar/roots.py $n 2 | python3 ../bigpar/br.py ALL /dev/stdin > out/r$n.2.txt; AT=all LIST=1 ./alp < out/r$n.2.txt | grep '^(' > out/tl$n; }
python3 ../bigpar/roots.py $n 0 | python3 ../bigpar/br.py ALL /dev/stdin > out/r$n.all.txt; SPARES=1 FIRST=1 ./ug < out/r$n.all.txt > out/hh$n; done
