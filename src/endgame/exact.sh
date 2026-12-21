#!/bin/bash
# exact.sh N RMAX : classify every line reachable by T2 + near-miss (class N) for all trees on N dots, decide each live/dead,
# and test extendability (is the line the restriction of some graceful line of T).  Rows (features) for r = 3..RMAX
# missing go to out/exact_N.rows, the r <= 2 counts to SUMMARY rows in the same file.  Needs networkx (../gentrees.py).
cd "$(dirname "$0")"; mkdir -p out; N=$1; R=${2:-5}
python3 ../gentrees.py $N | awk '{s=""; for(i=1;i<=NF;i+=2) s=s $i "-" $(i+1) " "; print s}' > out/trees$N.txt
./eg N --classify $R --rowsmin 3 < out/trees$N.txt | grep -v "^TREE" > out/exact_$N.rows
python3 agg.py out/exact_$N.rows
