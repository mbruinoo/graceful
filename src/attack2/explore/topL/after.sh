#!/bin/bash
# runs after lowk2: mixed-parity (2^E,3^O) at the smallest k allowed by Theorem W.
# Cases where Theorem W is an equality are run with the ladder structure imposed (it is then forced).
cd "$(dirname "$0")"
run() { m=$1; E=$2; O=$3; flag=$4; args=""; for i in $(seq 1 $O); do args="$args 3"; done; for i in $(seq 1 $E); do args="$args 2"; done
  echo -n "m=$m E=$E O=$O k=$((E+O)) $flag:"; python3 sat.py $m $args --t 280 --w 8 $flag | cut -c1-80; }
run 10 9 9 --ladder; run 10 12 6 --ladder; run 10 10 8
run 14 13 12; run 14 15 10
python3 mixtable.py 2 5 20
python3 mixtable.py 2 6 20
