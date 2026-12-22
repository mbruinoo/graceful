#!/bin/bash
# run.sh R D NMAX LIMIT letters...   : rings, then the closure test
R=$1;D=$2;N=$3;L=$4;shift 4; F=out/t$$.txt; timeout ${TL:-50} out/rings $R $D $N $L "$@" > $F 2>out/e$$.txt; echo "[$*] R$R D$D N$N ($(cat out/e$$.txt)): $(timeout 40 python3 closes.py $F $# $R)"; rm -f $F out/e$$.txt
