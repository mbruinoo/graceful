#!/bin/bash
# scan.sh TREES OUT : run ./closed (env passes through) on 4 cores, 100 s limit; reports lines read against lines answered
i=$1; o=$2; rm -f $o.p?; for k in 0 1 2 3; do awk -v k=$k 'NR%4==k' $i | timeout ${LIM:-100} ./closed > $o.p$k & done; wait; cat $o.p? > $o; rm -f $o.p?
echo "$(basename $o) read $(wc -l <$i) answered $(wc -l <$o) no-build $(grep -c "^0" $o) capped $(grep -c "^?" $o) no-0-on-any-largest $(grep -vc ":1M" $o) some-largest-node-fails $(grep -c ":0M" $o) undecided-largest $(grep -c ":?M" $o)"
