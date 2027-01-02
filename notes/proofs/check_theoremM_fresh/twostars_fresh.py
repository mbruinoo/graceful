#!/usr/bin/env python3
"""The exceptions of section 1, all labellings: two stars with a >= b leaves, middle node p joined to both centres,
a bare path of c edges at p. Which end nodes can carry 0?"""
def can(adj,v):
    n=len(adj); N=n-1; order=[v];par={v:None}
    for x in order:
        for y in adj[x]:
            if y not in par: par[y]=x; order.append(y)
    lab={v:0}; 
    def go(k,ul,ud):
        if k==n: return True
        x=order[k]; p=lab[par[x]]
        same=[lab[y] for y in order[:k] if y in lab and par[y]==par[x] and len(adj[y])==len(adj[x])==1]
        for z in range(1,n):
            d=abs(z-p)
            if ul>>z&1 or d==0 or ud>>d&1 or (same and z<max(same)): continue
            lab[x]=z
            if go(k+1,ul|1<<z,ud|1<<d): return True
            del lab[x]
        return False
    return go(1,1,0)
def tree(a,b,c):
    A=[[] for _ in range(a+b+3+c)]
    def e(x,y): A[x].append(y);A[y].append(x)
    e(0,1);e(0,2)
    for i in range(a): e(1,3+i)
    for i in range(b): e(2,3+a+i)
    q=0
    for i in range(c): e(q,3+a+b+i); q=3+a+b+i
    return A,q
pr=lambda m:m>1 and all(m%d for d in range(2,m))
for s in range(2,8):
    for b in range(1,s//2+1):
        r=[can(*tree(s-b,b,c)) for c in range(0,3)]
        print('a=%d b=%d a+b+2=%d prime=%s | end node can carry 0 with path of 0,1,2 edges: %s'%(s-b,b,s+2,pr(s+2),r),flush=True)
        if pr(s+2): assert not any(r)
