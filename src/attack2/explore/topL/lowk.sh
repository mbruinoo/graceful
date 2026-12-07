#!/bin/bash
# test (2^E,3^O) at offset m for the smallest k allowed by the weight bound
run() { m=$1; E=$2; O=$3; args=""; for i in $(seq 1 $O); do args="$args 3"; done; for i in $(seq 1 $E); do args="$args 2"; done; echo -n "m=$m E=$E O=$O k=$((E+O)) :"; python3 sat.py $m $args --t ${4:-120} --w 8; }
run 4 3 5; run 4 4 4; run 4 5 3; run 4 6 2
run 5 3 7; run 5 4 6; run 5 5 5; run 5 6 4; run 5 7 3; run 5 8 2
run 7 6 7; run 7 7 6; run 7 8 5; run 7 9 4
