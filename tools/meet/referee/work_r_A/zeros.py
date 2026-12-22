# zeros.py S n0 n1 : zeros of the table with p != v, deg v >= 3, and their class
import sys
from lib import *
S=sys.argv[1]
for n in range(int(sys.argv[2]),int(sys.argv[3])+1):
    tot=nl=z3=z4=0; Z=[]
    for l in open(f'{S}/t{n}'):
        d,I,pv,pl,s=l.split(); d=int(d)
        if pv=='1' or d<3: continue
        tot+=1; nl+=pl=='0'
        if I=='0':
            par,tag=flat(s); y=tag.index('['); p=par[y]; kid=[[] for _ in par]
            for i in range(1,len(par)):
                if i!=y: kid[par[i]].append(i)
            two=any(sum(not kid[c] for c in kid[u])>=2 for u in range(1,len(par)) if u!=y)
            Z.append((d,'p leaf' if pl=='1' else 'P NOT LEAF','other node with 2 leaves' if two else 'NONE',s))
    print(f"T' {n-1} nodes: rows {tot}, p not a leaf {nl}, zeros {len(Z)}",*Z,sep='\n    ' if Z else ' ')
