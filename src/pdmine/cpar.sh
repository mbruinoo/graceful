#!/bin/bash
# cpar.sh FILE JOBS ARGS..: cpsat.py on JOBS interleaved parts, result FILE.s; counts; then the number of FOUND lines that pass out/cpb for b = 5 (column of B in $C, default 5)
f=$1;j=$2;shift 2;for p in $(seq 0 $((j-1))); do awk "NR%$j==$p" $f | python3 cpsat.py "$@" > $f.s$p & done; wait; cat $f.s[0-9]* > $f.s; rm -f $f.s[0-9]*
awk '{print $3}' $f.s | sort | uniq -c; grep "NO$" $f.s | head -20; echo "pass cpb: $(grep FOUND $f.s | out/cpb | awk -v c=${C:-5} '$c==1' | wc -l)"
