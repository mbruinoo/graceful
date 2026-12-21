#!/bin/bash
# cg.sh N: Cg on all trees on N dots
n=$1; [ -s out/trees$n.txt ] || python3 ../gentrees.py $n | awk '{for(i=1;i<NF;i+=2)printf "%s-%s ",$i,$(i+1); print ""}' > out/trees$n.txt
python3 centroid.py < out/trees$n.txt > out/cg$n.tsv; cut -f1 out/cg$n.tsv | sort -u | SPARES=1 FIRST=1 ./ug > out/cg$n.res
awk 'NR==FNR{u[$1]=$7;s[$1]=$5" lines, served "$11"/"$9;next}{t[$2]=1;r++;if(u[$1]>0)ok[$2]=1;else{b++;w[$2]=w[$2]"\n   "$1" "s[$1]}}END{for(i in t){n++;if(!ok[i]){x++;S=S w[i]}else if(w[i]!="")one++} print '$n',"trees",n,"centroids",r,"centroids without P",b+0,"TREES WITHOUT",x+0 S}' out/cg$n.res out/cg$n.tsv
