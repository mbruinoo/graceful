#!/bin/bash
# ugall.sh N J: Ug over all rooted trees on N dots whose root has at least J leaf children (J = 0, 1: exactly J)
n=$1; j=$2; python3 ../bigpar/roots.py $n $j | python3 ../bigpar/br.py ALL /dev/stdin > out/r$n.$j.txt
[ $j -lt 2 ] && awk -v j=$j '{s=$1;d=0;k=0;for(i=2;i<length(s);i++){c=substr(s,i,1);if(c=="("){d++;if(d==1&&substr(s,i+1,1)==")")k++}else d--}if(k==j)print s}' out/r$n.$j.txt > out/x$n.$j && mv out/x$n.$j out/r$n.$j.txt
FIRST=1 ./ug < out/r$n.$j.txt > out/ug$n.$j; awk -v n=$n -v j=$j '{c++;if($7==0){z++;if($5==0)g++;if(z<7)S=S"\n   "$0}}END{print "n",n,"spares",j,"trees",c,"no Ug line",z+0,"of them no graceful line at all",g+0 S}' out/ug$n.$j
