#!/bin/bash
# cent.sh N: rule C on all trees on N dots: per tree the best centroid. LAST and universal are asked of every leaf not hanging on the root
n=$1; python3 centroid.py < out/trees$n.txt > out/c$n.tsv; cut -f1 out/c$n.tsv | sort -u | ./fam32 > out/c$n.res
awk 'NR==FNR{l[$1]=$5;u[$1]=$7;L[$1]=$19;o[$1]=$17;next}{s=$1;d=0;sp=0;for(i=2;i<length(s);i++){c=substr(s,i,1);if(c=="("){d++;if(d==1&&substr(s,i+1,1)==")")sp=1}else d--} t[$2]=s; if(l[s]>0)A[$2]=1; if(L[s]>=o[s]-sp)B[$2]=1; if(u[s]>0)C[$2]=1; if(!l[s])x++; if(L[s]<o[s]-sp)w=w" "s}
END{for(i in t){n++; if(!A[i]){a++;S=S"\n  noline "t[i]} if(!B[i]){b++;S=S"\n  LASTfail "t[i]} if(!C[i]){c1++; if(c1<9)S=S"\n  nouniversal "t[i]}} print "'$n' trees",n,"no line",a+0,"LAST fails",b+0,"no universal",c1+0,"(single centroids without a line",x+0")" S}' out/c$n.res out/c$n.tsv
