#!/bin/sh
# runcert.sh t c mid seed : writes cert/tN.txt if a cycle is found
[ -s cert/t$1.txt ] && exit 0
timeout ${TL:-50} out/cyc $1 $2 3 $3 $4 ${CAP:-400000} > out/y_$1.$2 2>> out/ye_$1
grep -q CYCLE out/y_$1.$2 && cp out/y_$1.$2 cert/t$1.txt; exit 0
