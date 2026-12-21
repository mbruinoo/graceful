#!/bin/bash
# methods.sh: what each search idea buys, same trees, same caps (bench/50_random.txt for class N, 20 s a tree;
# bench/100_random.txt for class A, 30 s a tree). Writes out/methods.txt: found/20 and mean dots reached.
cd "$(dirname "$0")"; mkdir -p out; O=out/methods.txt; : > $O
run() { F=$1; CAP=$2; shift 2; L="$*"
  i=0; while read -r T; do echo "$i $T"; i=$((i+1)); done < $F | xargs -P ${JOBS:-4} -L 1 sh -c 'echo "$@" | ./bigbuild '"$L"' --cap '"$CAP"' --seed 1' \
  | awk -v l="$L" -v f="$F" '{c+=($6=="FOUND"); m+=$NF} END{printf "%-60s %s  found %d/%d  mean dots reached %.1f\n", l, f, c, NR, m/NR}' >> $O; }
F=bench/50_random.txt
run $F 20 N                                   # default: dfs, restarts of 1000 nodes, pin on every other restart
run $F 20 N --pin 0                           # no pinning
run $F 20 N --nopinmix                        # pinned on every restart
run $F 20 N --pin 0 --dfscap 20000            # long restarts
run $F 20 N --pin 0 --dfscap 1000000          # pairrule-like: one long DFS per start (cap 10^6 nodes)
run $F 20 N --method nmcs --level 1           # nested Monte Carlo, level 1
run $F 20 N --method beam --beam 8            # beam over sizes, width doubling
run $F 20 N --score 2                         # one-step lookahead score (all moves of the class)
run $F 20 N --method back                     # anneal a line of the whole tree, peel backwards
F=bench/100_random.txt
run $F 30 A
run $F 30 A --pin 0
run $F 30 A --nopinmix
run $F 30 A --method beam --beam 8
cat $O
