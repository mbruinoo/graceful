#!/bin/sh
# sh run.sh            everything, two processes at a time, about 20 minutes
# sh run.sh 1|2|3|4|5  one part, each below 9 minutes
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
part() { case $1 in
 1) echo "sections 2 to 4 (rows, places, zones, balance), random sets of clusters:"
    LAW=1 python3 window.py 3 20000 60 9; LAW=1 python3 window.py 4 20000 60 4; LAW=1 python3 window.py 5 1000 90 14;;
 2) python3 window.py 21 6 100 5;;
 3) python3 window.py 22 6 100 4;;
 4) python3 window.py 23 2 120 9
    echo "controls, must be refused: an exchange left out; one node of a zone moved"
    CONTROL=sum python3 window.py 24 1 90 3; CONTROL=hole python3 window.py 25 1 90 5;;
 5) echo "one node with two or three neighbours that have leaves, and a leg (solver):"; python3 three_ends.py;;
esac; }
if [ -n "$1" ]; then part "$1"; exit; fi
t=$(mktemp -d); part 1 > $t/1; part 2 > $t/2 & part 3 > $t/3; wait
part 4 > $t/4 & part 5 > $t/5; wait
cat $t/1 $t/2 $t/3 $t/4 $t/5; rm -r $t
