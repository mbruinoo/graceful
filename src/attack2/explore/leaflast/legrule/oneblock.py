# Family of spiders buildable by ONE-BLOCK inserts only (zigzag on the shortest leg, then legs in increasing order),
# using Lemma 1 to find admissible gaps and trying every graceful labelling of the block path (DFS with backtracking).
import sys
from functools import lru_cache
from zz2 import edges
from ins import zig,check
@lru_cache(None)
def paths(L):
    out=[]
    def rec(p,used,ds):
        if len(p)==L: out.append(tuple(p)); return
        for v in range(L):
            if v not in used and abs(v-p[-1]) not in ds: rec(p+[v],used|{v},ds|{abs(v-p[-1])})
    for s in range(L): rec([s],{s},set())
    return out
def gaps(f,L):
    m=sum(map(len,f)); E=list(edges(f))
    for j in range(m+1):
        Y=sorted(abs(u-v) for u,v in E if not (min(u,v)<=j<max(u,v))); q=len(Y)
        if Y==[L*i for i in range(1,q+1)] and j+1<=(q+1)*L<=j+L: yield j,(q+1)*L
def build(legs,budget):
    legs=sorted(legs)
    def rec(f,i):
        if i==len(legs): return f
        L=legs[i]
        for j,y0 in gaps(f,L):
            P=lambda v: v+(L if v>j else 0)
            for p in paths(L):
                if p[0]!=y0-j-1: continue
                budget[0]-=1
                if budget[0]<0: return None
                g=[[P(v) for v in l] for l in f]+[[j+1+x for x in p]]
                r=rec(g,i+1)
                if r: return r
        return None
    return rec(zig(legs[0]),1)
def parts(tot,k,mn=1):
    if k==1:
        if tot>=mn: yield (tot,)
        return
    for x in range(mn,tot//k+1):
        for r in parts(tot-x,k-1,x): yield (x,)+r
K,N=int(sys.argv[1]),int(sys.argv[2]); tot=0; bad=[]; unk=[]
for n in range(K+1,N+1):
    for legs in parts(n-1,K):
        tot+=1; b=[20000]; r=build(legs,b)
        if r: check(r)
        elif b[0]<0: unk.append(legs)
        else: bad.append(legs)
print('K=%d n<=%d: %d spiders; one-block buildable %d; impossible %d; budget-out %d'%(K,N,tot,tot-len(bad)-len(unk),len(bad),len(unk)))
print(' impossible (first 25):',bad[:25]); print(' budget-out:',unk[:10])
print(' buildable:',[l for n in range(K+1,N+1) for l in parts(n-1,K) if l not in bad and l not in unk][:60])
