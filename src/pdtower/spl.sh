#!/bin/bash
# spl.sh MOVES CAP K LO HI: exact closure for every spider with K legs on LO..HI nodes; prints counts of YES/NO/OPEN per size and the NOs
python3 - $3 $4 $5 > out/sp.$1.$3.in <<'P'
import sys
K,lo,hi=map(int,sys.argv[1:])
def f(s,k,mx):
    if k==0:
        if s==0: yield ()
        return
    for a in range(min(s,mx),0,-1):
        for r in f(s-a,k-1,a): yield (a,)+r
for n in range(lo,hi+1):
    for l in f(n-1,K,n): print(*l)
P
xargs -P 4 -a out/sp.$1.$3.in -d '\n' -I{} sh -c "out/spi $1 $2 {}" > out/sp.$1.$3
awk '{n=1;k="";for(i=1;i<=NF;i++){if($i+0>0&&!s){n+=$i}else{s=1;if($i=="YES"||$i=="NO"||$i=="OPEN")k=$i}}s=0;c[n" "k]++} END{for(x in c)print x,c[x]}' out/sp.$1.$3 | sort -n | awk '{a[$1]=a[$1]" "$2" "$3} END{for(i in a)print i":"a[i]}' | sort -n | tr '\n' ';'; echo; grep ' NO ' out/sp.$1.$3 | awk '{n=1;s="";for(i=1;$i+0>0;i++){n+=$i;s=s" "$i};print n":"s}' | sort -n | head -${6:-30} | tr '\n' ';'; echo
