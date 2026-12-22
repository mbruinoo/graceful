#!/bin/sh
# again.sh list part parts lim : retry undecided trees of w3hub.py, 6 at a time
grep '^u' $1 | awk '{print length($3),$0}' | sort -n | cut -d' ' -f2- | awk "NR%$3==$2" > out/ag$2; split -l 6 out/ag$2 out/ag$2.; for f in out/ag$2.*; do LIST=$f LIM=$4 python3 w3hub.py 3 0 0 0 1; done; rm out/ag$2.*
