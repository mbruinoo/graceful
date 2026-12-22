#!/bin/sh
# every number of ring_B.md; binaries and logs go to /tmp/ringB.  About 2 minutes on 4 cores.
cd "$(dirname "$0")"; O=/tmp/ringB; mkdir -p $O
for p in all_cores unconf depthlaw small short nbtest; do g++ -O3 -march=native -std=c++17 -fopenmp -w -o $O/$p $p.cpp; done
python3 lines.py cert; python3 lines.py base
(for s in 1 2 3; do echo "python3 lines.py hosts $s 40"; done; echo "python3 lines.py cat 2 60"; echo "python3 lines.py nontree 3 40"
 echo "$O/depthlaw 21"; echo "$O/small A 17"; echo "$O/small B 16"; echo "$O/nbtest"; echo "python3 frozen.py 7"
 for x in "1 5 3" "1 6 3" "2 9 3" "3 8 3" "1 9 2" "2 11 2" "3 9 2"; do echo "$O/short $x"; done
 for t in $(seq 1 19); do echo "$O/all_cores $t 20 2 60 8000000"; done
 for x in "1 28" "2 24" "3 24" "4 23" "5 22" "6 22" "7 21" "0 12"; do set -- $x; echo "$O/all_cores $1 $2 2 60 8000000"; done
 for b in 2 3 4 5 6 7 8; do echo "$O/unconf $b $((17-b)) 2 60 4000000"; done) > $O/jobs
n=0; while read -r l; do n=$((n+1)); echo "$l > $O/log$n 2>&1"; done < $O/jobs | xargs -P4 -I{} sh -c '{}'; cat $O/log* | cut -c1-400
