# wide_check.py FILE.. : Lemma 4 (wide node) against the exact sets of all.cpp; every tree, every node c
import sys,math,itertools
from collections import Counter
from functools import lru_cache
from fam import adj,canon,leg
@lru_cache(None)
def most(f,g,k):
    """Own exact count: most places of the other side that can carry an edge not from c, over all places r of c and all
    k free middle sums. Needed: each of the f-1 other nodes of c's side has an edge; sums below r come from places below r,
    sums above r+g-1 from places above r. Middle edges give at most k more places. Search over how many small edges each place has."""
    def side(r,k1): # most other-end places, 0 not counted, for sums 0..r-1 from places 0..r-1, at most k1 of them unused
        best=-1
        def go(s,used,ends):
            nonlocal best
            if s==r:
                if r-len(used)<=k1: best=max(best,len(ends-{0}))
                return
            if r-len(used)-(r-s)>k1: return
            for i in range(s+1):
                if s-i<g: go(s+1,used|{i},ends|{s-i})
        go(0,frozenset(),frozenset());return best
    b=0
    for r in range(f):
        for k1 in range(k+1):
            x,y=side(r,k1),side(f-1-r,k-k1)
            if x>=0 and y>=0: b=max(b,(r>0)+(f-1-r>0)+x+y+k)
    return b
tr={}
for fn in sys.argv[1:]:
    for l in open(fn):
        m,f,s,b=l.split()
        if len(m)<4: continue
        ad=adj(m);t=max(canon(ad,v) for v in range(len(ad)));tr[t]=tr.get(t,0)|int(s)
no=Counter();fo=Counter();ex=Counter();bad=badx=tight=0;d4=Counter();d4l=0;nodes=0
for t,s in tr.items():
    ad=adj(t);n=len(ad);col=[0]*n;q=[0];seen={0}
    for v in q:
        for u in ad[v]:
            if u not in seen: seen.add(u);col[u]=1-col[v];q.append(u)
    F=X=False
    for c in range(n):
        f=col.count(col[c]);g=n-f;k=g-len(ad[c]);h=sum(len(ad[u])>1 for u in ad[c]);nodes+=1
        if h>2+k+math.sqrt(2*k*(f-1))+1e-9: F=True
        if k<=2 and h>2 and h>most(f,g,k): X=True   # k<=2 keeps the count short
        if k==0 and h>2 and max(len(ad[u]) for u in range(n))>0:
            d4[n]+=1;d4l+=s!=0
    no[n]+=s==0;fo[n]+=F;ex[n]+=X;bad+=F and s!=0;badx+=X and s!=0
print('trees',len(tr),'nodes tried as c',nodes)
print('no gap line     ',dict(sorted(no.items())))
print('formula forbids ',dict(sorted(fo.items())),'of these with a line:',bad)
print('own count forbids (k<=2)',dict(sorted(ex.items())),'of these with a line:',badx)
print('k=0 and three or more neighbours not leaves:',dict(sorted(d4.items())),'with a line:',d4l)
