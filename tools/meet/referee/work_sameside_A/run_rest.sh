#!/bin/sh
# seam after the base: 58..95 with the good pieces of 20 to 30 nodes
cd "$1"; while pgrep -x basec >/dev/null; do sleep 5; done
for n in $(seq 58 95); do ./sweep2 $n 31 goodc.txt; done > sweep_a.log 2>&1
