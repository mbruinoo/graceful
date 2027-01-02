#!/bin/sh
# For notes/zero_distance_finish.md; one thread.
#   ./run.sh         checks the table rows.jsonl (about 5 minutes)
#   ./run.sh search  finds the rows again, into $W (about 15 minutes; the search is random, so the rows differ and a few kernels may need a second try)
set -e
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1
W=${W:-$(mktemp -d)}
if [ "$1" = search ]; then
  g++ -O2 -o "$W/closeup" closeup.cpp; X="$W/closeup"
  python3 dist2.py $X $W/r2.txt 2;  python3 level2.py $X $W/r2b.txt 1.5;  python3 two_branches.py $X $W/rV.txt V 3;  python3 two_branches.py $X $W/rP.txt P 3
  python3 settle.py $X $W/rZ.txt 2 3 3;  python3 longer.py $X $W/rL.txt 3
  python3 leaf_at_q.py $X $W/q2.txt 2 1.2;  python3 leaf_at_q.py $X $W/q3.txt 3 1.2;  python3 leaf_at_q.py $X $W/q3p.txt 3 1.2 P;  python3 leaf_at_q.py $X $W/q3g.txt 3 1.2 G
  python3 leaves_at_v.py $X $W/rm.txt 1.2;  python3 leaves_small.py $X $W/rs.txt 1.2;  python3 odd_node.py $X $W/ro.txt 1.2;  python3 deeper.py $X $W/rd.txt 4
  python3 fill.py $X $W/rf1.txt 1 2 1 $W/r*.txt $W/q*.txt;  python3 fill.py $X $W/rf0.txt 1 2 0 $W/r*.txt $W/q*.txt
  python3 fill.py $X $W/rf2.txt 1 2 2 $W/r*.txt $W/q*.txt
  python3 merge.py $W/rows.jsonl $W/r*.txt $W/q*.txt;  T=$W/rows.jsonl
else T=rows.jsonl; fi
python3 check.py $T rows_half.jsonl            # second program: every row, every remainder
python3 coverage.py $T                         # are all needed kernels there
python3 reduce_test.py $T 2000                 # random trees: does stripping end at a complete kernel
python3 build.py 40 $T                         # whole labellings, compared number by number
python3 ../../figs/zero_distance_finish.py
