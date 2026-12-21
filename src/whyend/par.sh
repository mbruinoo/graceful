#!/bin/bash
# par.sh CLASS CAP FILE [args of rbig]: run rbig on FILE, 4 processes; per-tree rows go to FILE.CLASS.res
cd "$(dirname "$0")"; c=$1; cap=$2; f=$3; shift 3; T=$(mktemp -d out/par.XXXX); split -n r/4 $f $T/p
for q in $T/p??; do ./rbig $c $cap "$@" < $q > $q.r & done; wait
for q in $T/p??; do awk 'NR==FNR{b[$1]=($8!="FOUND"); next} b[FNR-1]' $q.r $q; done > $f.left
paste -d'\n' $T/p??.r | grep . > $f.$c.res; awk -v t="$c $f $*" '{c[$8]++; s+=$10; if ($8!="FOUND") d=d" "$2-$16} END{printf "%s: ",t; for(k in c) printf "%s:%d ",k,c[k]; print "mean time",s/NR, "most dots reached on the undecided (as -m):" d}' $f.$c.res; rm -r $T
