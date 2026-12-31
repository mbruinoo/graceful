#!/bin/sh
# three programs side by side, under a minute; python3 only
cd "$(dirname "$0")" || exit 1
o=$(mktemp -d)
python3 thm_a.py 14 9 > $o/a 2>&1 & a=$!
python3 thm_b.py > $o/b 2>&1 & b=$!
python3 controls.py > $o/c 2>&1 & c=$!
ok=0; wait $a || ok=1; wait $b || ok=1; wait $c || ok=1
cat $o/a $o/b $o/c; rm -r "$o"
[ $ok = 0 ] && echo ALL PASSED || { echo FAILED; exit 1; }
