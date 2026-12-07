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
