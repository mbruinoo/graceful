#!/bin/bash
# rnd.sh CLASS COUNT SEED [CAP=1]: sampled openings of random trees on 16..30 dots, decided by search (undecided dropped): out/x_rCLASS_SEED.tsv
cd "$(dirname "$0")"; C=$1; T=out/r_$C.$3
python3 rndtree.py $2 16 30 $3 > $T.trees; split -n l/2 $T.trees $T.p_
for f in $T.p_??; do ./op $C --sample 5 3,4,5,6,8,10,12,14 ${4:-1} --seed $3 --tag "$(basename $f)_" < $f > $f.out & done; wait
cat $T.p_??.out | python3 -c "
import sys
T={}
for l in sys.stdin:
    p=l.split()
    if p[0]=='T': T[p[1]]=(p[2],' '.join(p[3:]))
    elif p[0]=='S' and p[5]!='U' and p[4]!=p[2]: print('\t'.join(('$C','0' if p[5]=='D' else '1',p[4],p[6],p[2],T[p[1]][1])))" | sort -u | sort -t$'\t' -k6,6 -s > out/xr_r${C}_$3.tsv
./feats < out/xr_r${C}_$3.tsv > out/x_r${C}_$3.tsv; cut -f2 out/x_r${C}_$3.tsv | sort | uniq -c; rm -f $T.p_*
