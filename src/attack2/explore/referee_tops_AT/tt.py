import itertools, sys
from collections import Counter
def spiral(X):
    X=sorted(X); lo,hi=0,len(X)-1; out=[X[0]]; lo=1; turn=True
    while lo<=hi:
        if turn: out.append(X[hi]); hi-=1
        else: out.append(X[lo]); lo+=1
        turn=not turn
    return out
def deal(G,t,rho,q,k):
    M=3*q+rho; m=M+k; L=M-k
    if L<1: return None
    legs=[]; used=[0]
    for g in G:
        legs.append([0,m-t[g],2*q+g])
    labs=[v for l in legs for v in l[1:]]
    if len(set(labs))!=2*k or any(v<1 or v>m for v in labs): return False,None
    X=[v for v in range(0,m+1) if v not in set(labs)]
    if len(X)!=L+1: return False,None
    legs.append(spiral(X))
    return legs,m
def valid(legs,m):
    allv=[v for l in legs for v in l[1:]]
    if sorted(allv)!=list(range(1,m+1)): return False
    ls=[]
    for l in legs:
        d=[abs(l[i+1]-l[i]) for i in range(len(l)-1)]
        if any(d[i]<=d[i+1] for i in range(len(d)-1)): return False
        ls+=d
    return sorted(ls)==list(range(1,m+1))
def lenset(legs): return None
def tiny(k):
    # core solutions
    sols=[]
    W=range(-15,16)
    for rho in (0,1,2):
        for G in itertools.combinations(W,k):
            if 3*sum(G)!=k*(2*rho+1): continue
            r={g:sum(1 for h in G if h>g) for g in G}
            R=Counter(2*rho+k-2*g-r[g] for g in G)
            for p in itertools.permutations(range(k)):
                t=dict(zip(G,p))
                if Counter(g+t[g] for g in G)==R: sols.append((rho,G,t))
    return sols
bad=0;tot=0;rangeok=0;validnot=0;qk_fail=0;cnt={}
for k in range(1,6):
    S=tiny(k); cnt[k]=len(S)
    for rho,G,t in S:
        r={g:sum(1 for h in G if h>g) for g in G}
        a,b=max(G),min(G)
        for q in range(1,31):
            M=3*q+rho; L=M-k
            if L<1: continue
            res=deal(G,t,rho,q,k)
            rng=(q>=a-rho) and (q>=rho-k+3-2*b)
            ok=False
            if res and res[0]:
                ok=valid(*res)
            tot+=1
            if rng:
                rangeok+=1
                if not ok:
                    bad+=1; print("RANGE OK BUT INVALID",k,rho,G,t,q,L)
                # shadow formula check
                legs,m=res
                lens=[abs(legs[-1][i+1]-legs[-1][i]) for i in range(len(legs[-1])-1)]
                skipped=Counter(range(1,m+1))-Counter(lens)
                pred=Counter([m-t[g] for g in G]+[q+2*g-rho+r[g] for g in G])
                if skipped!=pred or Counter(lens)+skipped!=Counter(range(1,m+1)): print("SHADOW MISMATCH",k,rho,G,q)
            if q>=k and not rng: qk_fail+=1; print("q>=k but range fails",k,G,rho,q)
            if ok and not rng: validnot+=1
print("core sols per k",cnt,"instances",tot,"rangeok",rangeok,"bad",bad,"valid-but-range-fails",validnot,"qk_fail",qk_fail)
