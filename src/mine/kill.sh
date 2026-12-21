#!/bin/bash
# kill.sh CLASS RULE [CAP=3] [NMAX=60]: run a line rule (chain.cpp) against the universal counterexample trees first
cd "$(dirname "$0")"; mkdir -p out; [ chain -nt chain.cpp ] || g++ -O2 -w -o chain chain.cpp
python3 universal.py ${4:-60} | while IFS=$'\t' read k n t; do echo "$k|$n|$t"; done | xargs -P 4 -d '\n' -I{} bash -c 'IFS="|" read k n t <<< "{}"; r=$(echo "$t" | ./chain '$1' '$2' '${3:-3}' | head -1 | cut -d" " -f1); [ "$r" = class ] && r=ok; echo "$n $k $r"' | sort -n | awk '{c[$3]++; l[$3]=l[$3]" "$2"("$1")"} END{print "'"$1 $2"': ok " c["ok"]+0 ", NONE " c["NONE"]+0 ":" l["NONE"] " | UNDEC " c["UNDEC"]+0 ":" l["UNDEC"]}'
