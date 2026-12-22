#!/usr/bin/env python3
"""gline.py RESULT..: for each found line (TREE time FOUND slots), which leaf classes have a leaf that comes off alone and which were served by a pair.
An upper bound only: the finder takes the first line it meets, not one with fewest pairs.  Prints per file: lines, lines with no pair at all, share of classes served by a pair."""
import sys
from pdlib import *
def alone(par,lab,y):
    m=len(par);r=[l-(l>lab[y]) for l in lab];d=[abs(r[u]-r[par[u]]) for u in range(1,m) if u!=y];return len(set(d))==len(d)
for f in sys.argv[1:]:
    n=g1=cl=pc=0
    for l in open(f):
        w=l.split()
        if len(w)<4 or w[2]!='FOUND': continue
        par=parse(w[0]);lab=list(map(int,w[3:]));n+=1;k=0;C=classes(par)
        for c in C: k+=not any(alone(par,lab,y) for y in c)
        g1+=k==0;cl+=len(C);pc+=k
    print(f'{f}: {n} lines, {g1} with no pair, {pc} of {cl} classes served by a pair ({100*pc/max(cl,1):.0f}%)')
