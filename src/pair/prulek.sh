#!/bin/bash
# prulek.sh N SAMPLE_PERCENT rules... : rulek on out/sN in 4 processes, counts added up
cd "$(dirname "$0")"; n=$1; pc=$2; shift 2
awk -v p=$pc 'BEGIN{srand(5)} rand()*100<p' out/s$n > out/k$n.all; split -n r/16 out/k$n.all out/k$n.p.
ls out/k$n.p.* | xargs -P 4 -I{} sh -c "out/rulek $* < {} "| python3 -c "
import sys,re
from collections import defaultdict
T=defaultdict(int);C=defaultdict(lambda:defaultdict(int))
for l in sys.stdin:
    a=l.split(); T[a[0]]+=int(a[2])
    for k,v in re.findall(r'(R\(\d+,\d+\))=(\d+)',l): C[a[0]][k]+=int(v)
for k in T: print('n=$n sample $pc%',k,'true',T[k],'false-allowed',dict(C[k]))"
rm out/k$n.*
