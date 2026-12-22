#!/bin/bash
# attack.sh FILE [THREADS] [BEAMSEC] : try to find a P line for every tree in FILE ("tag code" lines). First plines with random restarts, then beam on what is left; every hit goes through check.py.
f=$1; t=${2:-2}; s=${3:-15}
./plines -t $t -first -max ${M:-50000} -rs ${RS:-40} -nofull <$f >$f.p; awk '$4==0{print $1,$2}' $f.p >$f.r; awk '$4>0{print $2,$NF}' $f.p >$f.hit
[ -s $f.r ] && ./beam -t $t -sec $s -w ${WIDTH:-300} <$f.r >$f.b && grep FOUND $f.b | awk '{print $(NF-1),$NF}' >>$f.hit && grep -v FOUND $f.b >$f.left
echo "$f: $(wc -l <$f) pairs, $(wc -l <$f.hit) found [$(python3 $W/check.py <$f.hit)], left $( [ -s $f.r ] && wc -l <$f.left || echo 0) $(date +%T)"
