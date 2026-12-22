#!/bin/bash
# hubpar.sh FILE JOBS ARGS..: hubsat.py on JOBS interleaved parts; result FILE.h, counts printed
f=$1;j=$2;shift 2;for p in $(seq 0 $((j-1))); do awk "NR%$j==$p" $f | python3 hubsat.py "$@" > $f.h$p & done; wait; cat $f.h[0-9]* > $f.h; rm -f $f.h[0-9]*; awk '{print $3}' $f.h | sort | uniq -c; grep "NO\|TIMEOUT" $f.h | head -${SHOW:-10}
