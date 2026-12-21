#!/bin/bash
# pd.sh N: PD on all trees on N dots, every dot of largest degree
n=$1; [ -s out/trees$n.txt ] || python3 ../gentrees.py $n | awk '{for(i=1;i<NF;i+=2)printf "%s-%s ",$i,$(i+1); print ""}' > out/trees$n.txt
python3 maxroot.py < out/trees$n.txt | cut -f1 > out/pd$n.txt; SPARES=1 FIRST=1 ./ug < out/pd$n.txt > out/pd$n.res; awk '{c++;if($7==0){z++;if(z<9)S=S"\n   "$0}}END{print "n '$n' trees '$(wc -l < out/trees$n.txt)' (tree, largest-degree dot) pairs",c,"without P",z+0 S}' out/pd$n.res
