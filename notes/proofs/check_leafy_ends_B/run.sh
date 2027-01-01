#!/bin/sh
# sh run.sh        everything, two processes at a time, about 17 minutes
# sh run.sh 1|2|3|4|5|6   one part, each below 9 minutes
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
part() { case $1 in
 1) python3 small.py; python3 pplus.py;;
 2) python3 window.py 11 5 110;;
 3) python3 window.py 12 5 110;;
 4) python3 window.py 14 4 140;;
 5) echo "without the turning cells (not covered by the proof):"; NOTURN=1 python3 window.py 13 3 110;;
 6) echo "controls, must be refused: an exchange left out; an edge moved"
    CONTROL=sum python3 window.py 15 1 110; CONTROL=edge python3 window.py 15 1 110;;
esac; }
if [ -n "$1" ]; then part "$1"; exit; fi
t=$(mktemp -d); part 1 > $t/1; part 2 > $t/2 & part 3 > $t/3; wait
part 4 > $t/4 & part 5 > $t/5; part 6 > $t/6; wait
cat $t/1 $t/2 $t/3 $t/4 $t/5 $t/6; rm -r $t
