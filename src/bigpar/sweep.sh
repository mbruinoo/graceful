#!/bin/bash
# sweep.sh N HMIN HMAX [J]: long stems (stems.py) through fam32; prints totals and every tree that fails LAST(j) or has fewest universal lines
n=$1; f=out/sw$1_$2_$3_${4:-2}; python3 stems.py $n $2 $3 ${4:-2} > $f.txt; ./fam32 < $f.txt > $f.res
awk -v n=$n -v T=$(wc -l < $f.txt) '/CAPPED/{c++;next}{d++; s+=$5; if($5==0){z=z "\n   NO LINE " $1} if(min==""||$5<min)min=$5; if($7==0)u++; if($9==0)p++; if($19<$17-1){l++; L=L "\n   LAST fails " $1 " lines " $5 " served " $19 " of " $17-1}} END{print n, "trees", T, "decided", d, "mean lines", s/d, "fewest", min, "| no universal", u+0, "| no par-universal", p+0, "| LAST fails", l+0 L z}' $f.res
