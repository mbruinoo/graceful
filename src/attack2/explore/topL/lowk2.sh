#!/bin/bash
run() { m=$1; E=$2; O=$3; args=""; for i in $(seq 1 $O); do args="$args 3"; done; for i in $(seq 1 $E); do args="$args 2"; done; echo -n "m=$m E=$E O=$O k=$((E+O)) :"; python3 sat.py $m $args --t ${4:-240} --w 8; }
run 8 7 8; run 8 8 7; run 8 10 5
run 9 8 9; run 9 10 7
run 10 9 9; run 10 10 8; run 10 11 7; run 10 12 6
run 14 13 12; run 14 15 10
