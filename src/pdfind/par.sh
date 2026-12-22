#!/bin/bash
# par.sh FILE J CMD...: run CMD on J interleaved parts of FILE at once; results in FILE.r
f=$1;j=$2;shift 2;rm -f $f.p.* 
awk -v j=$j -v f=$f '{print > (f ".p." (NR%j))}' $f
for p in $f.p.*; do "$@" < $p > $p.out & done; wait; cat $f.p.*.out > $f.r; rm -f $f.p.*
