#!/bin/bash
# sweep.sh N [LEAF]: all trees on N dots, every class of root (LEAF: leaf roots only): exact class A lines with the root on slot 0
n=$1; python3 allroots.py $2 < out/trees$n.txt > out/a$n.tsv; cut -f1 out/a$n.tsv | ./fam32 > out/a$n.res; awk -f tally.awk out/a$n.res out/a$n.tsv > out/a$n.tab
f() { awk "$1"'{t++; if($7==0)z++; if($8==0)u++; if($9<$10)L++} END{printf "%d noline %d nouniversal %d LASTfail %d", t,z,u,L}' out/a$n.tab; }
echo "$n | all roots $(f '') | leaf roots $(f '$3==1') | far tips $(f '$3==1&&$4==$5')"
