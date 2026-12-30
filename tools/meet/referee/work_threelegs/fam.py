"""The two families that need a leg in three pieces, each checked for all n>=0 as affine functions of n.
Arrangements (order, cut edge/boundary matching) are the writer's, taken as data; cut points found here."""
import itertools,pickle
from core import *
def arr(s):
    w=s.split(); ks=tuple(map(int,w[1:4])); k=sum(ks)
    order=[divmod(int(t),10) for t in w[5:5+k]]; cutb=list(map(int,w[6+k:6+2*k]))
    return ks,order,tuple(cutb.index(b) for b in range(k))
EQ=[arr("k 2 2 3 order 21 10 22 1 20 11 0 bd 6 3 4 2 5 1 0"),arr("k 2 2 3 order 21 10 22 1 20 11 0 bd 6 4 3 2 5 1 0")]
F22=arr("k 1 1 3 order 22 20 0 21 10 bd 3 4 2 1 0")
def lin(c0,s=0): return var(0,s,c0)
def allpos(f): assert not any(f[2:]); return f[0]>=0 and f[1]>=0
def family_ok(ks,order,bd,pieces):
    for m in pieces.values():
        if not allpos(add(m,K(-1))) or m[1]%2: return False
    x,off,start=solve(ks,order,bd,pieces)
    for blk,m in pieces.items():
        X=x[blk]
        if not allpos(X) or not allpos(sub(half(sub(m,K(1))),X)): return False
        if par(m)==1 and (X[0]!=0 or X[1]!=0):
            d=sub(m,add(tuple(4*v for v in X),K(1)))
            if not (allpos(add(d,K(-1))) or allpos(add(neg(d),K(-1)))): return False
    return True
def equal_family(a0,P):
    """legs a=b=c=a0+2Pn"""
    for ks,order,bd in EQ:
        rng=range(1,a0)
        for c0 in range(1,7):
            for p,q,e in itertools.product(rng,rng,range(c0+1,a0)):
                L={(0,0):p,(0,1):a0-p,(1,0):q,(1,1):a0-q,(2,0):c0,(2,1):e-c0,(2,2):a0-e}
                try: r=build((a0,a0,a0),ks,order,bd,L)
                except AssertionError: raise
                if not r: continue
                steps=range(0,2*P+1,2)
                for sp,sq,se in itertools.product(steps,repeat=3):
                    pieces={(0,0):lin(p,sp),(0,1):lin(a0-p,2*P-sp),(1,0):lin(q,sq),(1,1):lin(a0-q,2*P-sq),
                            (2,0):lin(c0),(2,1):lin(e-c0,se),(2,2):lin(a0-e,2*P-se)}
                    if family_ok(ks,order,bd,pieces): return (ks,order,bd,c0,(p,q,e),(sp,sq,se))
    return None
if __name__=='__main__':
    import time;T=time.time()
    # (2,2,c)
    ks,order,bd=F22
    for c0 in (20,15):
        pc={(0,0):lin(2),(1,0):lin(2),(2,0):lin(4),(2,1):lin(1),(2,2):lin(c0-5,2)}
        if c0==20: pc_ok=family_ok(ks,order,bd,dict(pc))
        else: pc_ok=family_ok(ks,order,bd,pc)
        print('2,2,c: c=%d+2n:'%c0,pc_ok)
    for P in (4,):
        res={}
        for r in range(P):
            a0=28+2*r; 
            res[a0]=None
            for base in (a0,a0+2*P):
                f=equal_family(base,P)
                if f: res[a0]=(base,f);break
            print(' P',P,'a0',a0,res[a0] and (res[a0][0],res[a0][1][3:]),int(time.time()-T),flush=True)
            if not res[a0]: break
        if all(res.values()) and len(res)==P:
            print('equal even legs covered from 28 with period',2*P,'below bases:',[x for a0,(b,f) in res.items() for x in range(a0,b,2*P)]);break
