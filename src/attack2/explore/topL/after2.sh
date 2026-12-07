#!/bin/bash
# restart after container reset: full m=10 tight blocks, then the m=2 mixed tables
cd "$(dirname "$0")"
args="$(for i in $(seq 9); do echo -n ' 3'; done)$(for i in $(seq 9); do echo -n ' 2'; done)"
echo -n "m=10 E=9 O=9 ladder: "; python3 sat.py 10 $args --t 280 --w 4 --ladder
python3 mixtable.py 2 5 20
python3 mixtable.py 2 6 20
echo ALLDONE
