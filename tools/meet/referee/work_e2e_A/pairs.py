"""Every pair (X,C) of branches with at most K nodes each, every common slot, both halves of the rule: line built and checked."""
from lib import *
K,p,q=map(int,sys.argv[1:4]);R=rooted(K);W=wits();c=b=0;fj=0;L=[t for n in R for t in R[n]]
for ix,X in enumerate(L):
    if ix%q!=p: continue
    SX=[s for s in range(X.far) if (X.h,s) in W]
    for C in L:
        h=mix((7+sum(mix(k.h) for k in X.ch)+mix(C.h))&U);got=set()
        for d in SX:
            if (C.h,d) not in W: continue
            x,k=W[X.h,d],W[C.h,d]
            for l,s in ((put(io(x),k),X.far-1-d),(put(io(k),x,'C'),C.near+d)):
                c+=1;e=bad(l,h,s);b+=bool(e);got.add(s)
                if e: print('WRONG',X.s,C.s,d,e)
        if len(SX)==X.far and C.near<=X.far<=C.far and all((C.h,s) in W for s in range(C.far)): fj+=1;assert len(got)==X.far+C.near
print('part',p,'lines',c,'wrong',b,'| pairs under Theorem J',fj)
