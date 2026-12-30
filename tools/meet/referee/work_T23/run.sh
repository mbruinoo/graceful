#!/bin/sh
# usage: sh run.sh BIN   (at most 4 processes)
B=$1
for g in "2 2" "2 2 2" "4 2" "3 3" "6 2" "2 2 2 2" "4 4" "4 2 2" "8 2" "6 3" "10 2" "3 3 3" "5 5" "2 2 2 2 2" "4 4 2" "2" "3" "4" "5" "6" "7" "8" "9" "10" "12" "16"; do echo "$g"; done |
 xargs -P 4 -I{} sh -c "timeout 600 $B 20000000 -2 3 {} > out/out_\$(echo {} | tr ' ' x).txt"
