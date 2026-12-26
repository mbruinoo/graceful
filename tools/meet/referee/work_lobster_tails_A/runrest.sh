#!/bin/sh
# second pass over the lines OPEN of small.cpp: ./runrest.sh DIR n1 n2 [processes]
for n in $(seq $2 $3); do while ! grep -q "^n=" $1/s$n.txt 2>/dev/null; do sleep 2; done
 for i in $(seq 0 $((${4:-4}-1))); do grep OPEN $1/s$n.txt | ./rest $i ${4:-4} > $1/r$n.$i & done; wait; done
