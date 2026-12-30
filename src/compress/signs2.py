"""Signed counts with weights read off the drawing. python3 signs2.py N. For each statistic s and m: total over all labellings of a tree of exp(2 pi i s/m); trees with total zero, and how many different sizes of total."""
import sys,cmath,numpy as np
from collections import defaultdict
from pilot import canon
def stats(E,n):
    g=[[] for _ in range(n)]
    for a,b in E: g[a].append(b); g[b].append(a)
    side=[-1]*n; side[0]=0; q=[0]
    for v in q:
        for w in g[v]:
            if side[w]<0: side[w]=1-side[v]; q.append(w)
    cr=sum(a<c<b<d or c<a<d<b for i,(a,b) in enumerate(E) for c,d in E[:i]); ne=sum(a<c and d<b or c<a and b<d for i,(a,b) in enumerate(E) for c,d in E[:i])
    st=sum(side[a]==0 for a,b in E); return (cr,ne,st,sum(v for v in range(n) if side[v]==0),sum(v for v in range(n) if len(g[v])==1),sum(a for a,b in E),sum((v+1)*len(g[v])**2 for v in range(n)),sum(a*b for a,b in E),cr+st,cr+ne)
NAMES=['crossings','nestings','arcs starting on the side of 0','sum of numbers on that side','sum of leaf numbers','sum of left ends','numbers times degree squared','sum of products','crossings+starts','crossings+nestings']
A={n:defaultdict(list) for n in range(5,int(sys.argv[1])+1)}
for n in A:
    N=n-1
    def rec(l,E,comp):
        if l==0: A[n][canon(E,n)].append(stats(E,n)); return
        for a in range(N-l+1):
            x,y=comp[a],comp[a+l]
            if x!=y: rec(l-1,E+[(a,a+l)],[x if c==y else c for c in comp])
    rec(N,[],list(range(n)))
print('trees',{n:len(A[n]) for n in A}); print('plain count, different sizes',{n:len({len(v) for v in A[n].values()}) for n in A})
for i,nm in enumerate(NAMES):
    for m in (2,3,4,5):
        z=[];d=[]
        for n in A:
            t=[abs(sum(cmath.exp(2j*cmath.pi*s[i]/m) for s in v)) for v in A[n].values()]; z.append(sum(x<1e-6 for x in t)); d.append(len({round(x,4) for x in t}))
        print('%-32s mod %d zeros %s sizes %s%s'%(nm,m,z,d,'   <== never zero' if sum(z)==0 else ''))
