#!/bin/bash
# cpb.sh N DMIN: CP(b) for all pairs (T, v) on N nodes with v of degree at least DMIN, over all P lines; pairs, then the misses for b = 3..7 by degree of v
out/trees $1 r | awk -v d=$2 '{t=$1;h=0;k=0;for(i=1;i<=length(t);i++){if(substr(t,i,1)=="("){h++;if(h==2)k++}else h--} if(k>=d) print t}' > out/cp$1.t
out/lines < out/cp$1.t | out/cpb > out/cp$1.r
awk '{t=$1;h=0;k=0;for(i=1;i<=length(t);i++){if(substr(t,i,1)=="("){h++;if(h==2)k++}else h--} if(k>6)k=6; n[k]++;for(b=3;b<8;b++) m[k,b]+=!$(b)} END{for(k in n) print "degree " k (k==6?"+":""), "pairs", n[k], "missed", m[k,3], m[k,4], m[k,5], m[k,6], m[k,7]}' out/cp$1.r | sort; wc -l < out/cp$1.t
