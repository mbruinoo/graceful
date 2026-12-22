#!/bin/bash
# abl.sh N MOVES...: chain.cpp for several move sets; per size "n:pairs missing", and the share of PD lines in the class at size N
n=$1; shift; printf '%s\n' "$@" | xargs -P 3 -I{} sh -c "timeout 110 out/chain $n {} > out/abl_{}"
for M in "$@"; do awk -v M=$M '{s=s " " $2 ":" $10; q=$8/$6} END{printf "%-10s%s  share %.2f\n",M,s,q}' out/abl_$M; done
