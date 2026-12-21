#!/bin/bash
# sample.sh CLASS SIZE K CAP [JOBS]: K random openings per benchmark tree (../bigbuild/bench/SIZE_*.txt), s in 2,3,4,5,6,8,10,
# each decided live / dead / undecided by restarted search from the opening (CAP seconds per decision). -> out/sample_CLASS_SIZE.txt
cd "$(dirname "$0")"; C=$1; N=$2; K=$3; CAP=$4; mkdir -p out/tmp
for F in random caterpillar spider lobster tab; do i=0; while read -r T; do [ -s out/tmp/s_${C}_${N}_${F}_$i.txt ] || echo "$F $i $T"; i=$((i+1)); done < ../bigbuild/bench/${N}_$F.txt; done |
  xargs -P ${5:-1} -L 1 sh -c 'F=$0; I=$1; shift 1; echo "$@" | ./op '$C' --sample '$K' 2,3,4,5,6,8,10 '$CAP' --seed 1 --tag ${F}_${I}_ > out/tmp/s_'$C'_'$N'_${F}_$I.txt'
cat out/tmp/s_${C}_${N}_*.txt > out/sample_${C}_$N.txt
