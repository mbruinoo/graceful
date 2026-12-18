# Exhaustive: does a leg-by-leg chain exist (zigzag on the shortest leg, then legs in increasing order) in which every
# insert puts the new leg's labels into at most B runs of consecutive labels?   python3 twoblock.py K N B
import sys
from itertools import combinations
K,N,B=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
def runs(ns): return 1+sum(1 for a,b in zip(ns,ns[1:]) if b!=a+1)
def inserts(f,L):
    m=sum(len(l) for l in f); M=m+L
    for ns in combinations(range(1,M+1),L):
        if runs(ns)>B: continue
        s=set(ns); p=[0]+[v for v in range(1,M+1) if v not in s]
        g=[tuple(p[v] for v in l) for l in f]; used=set(); ok=True
        for l in g:
            prev=0
            for v in l:
                d=abs(v-prev)
                if d in used: ok=False; break
                used.add(d); prev=v
            if not ok: break
        if not ok: continue
        need=set(range(1,M+1))-used; out=[]
        def rec(path,left,need):
            if not left: out.append(tuple(g)+(tuple(path[1:]),)); return
            for v in left:
                d=abs(v-path[-1])
                if d in need: rec(path+[v],left-{v},need-{d})
        rec([0],frozenset(s),need)
        for o in out: yield o
def build(f,legs,i):
    if i==len(legs): return True
    for g in inserts(f,legs[i]):
        if build(g,legs,i+1): return True
    return False
def parts(tot,k,mn):
    if k==1:
        if tot>=mn: yield (tot,)
        return
    for f in range(mn,tot//k+1):
        for r in parts(tot-f,k-1,f): yield (f,)+r
tot=ok=0; bad=[]
for n in range(K+1,N+1):
    for legs in parts(n-1,K,1):
        c=legs[0]; z=tuple((c-i//2) if i%2==0 else (i+1)//2 for i in range(c)); tot+=1
        if build((z,),legs,1): ok+=1
        else: bad.append(legs)
    print('through n=%d: %d of %d'%(n,ok,tot),flush=True)
print('K=%d legs, n<=%d, at most %d runs per insert: %d of %d; failures (first 30): %s'%(K,N,B,ok,tot,bad[:30]))
