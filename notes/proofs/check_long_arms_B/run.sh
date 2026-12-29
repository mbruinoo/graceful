#!/bin/sh
# Reader B's check of long_arms_B_29dec.md. About an hour on 4 cores. Outputs: out_*.txt (not committed).
cd "$(dirname "$0")"
g++ -O3 -march=native -o lab lab.cpp
rm -f stuck.txt
python3 hand_parts.py > out_hand.txt 2>&1
for p in S F G H; do timeout 900 python3 run_tests.py $p 7 420 > out_$p.txt 2>&1 & done; wait
timeout 900 python3 run_tests.py C 7 420 > out_C.txt 2>&1 &
timeout 900 python3 run_limits.py limits 1 900 > out_limits.txt 2>&1 &
timeout 900 python3 run_m2.py > out_m2.txt 2>&1 &
timeout 1700 python3 run_limits.py large 3 1200 > out_large.txt 2>&1 &
wait
timeout 900 python3 lead.py > out_lead.txt 2>&1
for f in out_hand out_S out_F out_G out_H out_C out_limits out_m2 out_large out_lead; do echo "== $f"; grep -v "nodes: right" $f.txt | tail -n 4; done
