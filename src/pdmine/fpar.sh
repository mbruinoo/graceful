#!/bin/bash
# fpar.sh FILE JOBS ARGS..: fsat.py on interleaved parts; FILE.f, counts, checked by fchk.py
f=$1;j=$2;shift 2;for p in $(seq 0 $((j-1))); do awk "NR%$j==$p" $f | python3 fsat.py "$@" > $f.f$p & done; wait; cat $f.f[0-9]* > $f.f; rm -f $f.f[0-9]*; awk '{print $3}' $f.f | sort | uniq -c; grep "NO\|TIMEOUT" $f.f; python3 fchk.py $B < $f.f
