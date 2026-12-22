"""Zigzag path 0,N,1,N-1,...: longest cycle of pi with v at the end; and the bent zigzag with v next to the end
(leaf on slot a, a=N/3-ish, zigzag skipping a). Everything tested from the definition."""
from math import log2
def longest(p):
    N=len(p)-1; pi=[0]+[abs(c-p[c]) for c in range(1,N+1)]; assert sorted(pi)==list(range(N+1))
    s=[0]*(N+1);m=0
    for c in range(1,N+1):
        l=0
        while not s[c]: s[c]=1;c=pi[c];l+=1
        m=max(m,l)
    return m
def par(seq,p):
    for a,b in zip(seq,seq[1:]): p[b]=a
def end(N):
    s=[];lo,hi=0,N
    while lo<=hi:
        s.append(lo);lo+=1
        if lo<=hi: s.append(hi);hi-=1
    p=[0]*(N+1);par(s,p);return p
def bent(N,a):
    free=set(range(1,N+1))-{a};s=[0];used={a}
    x=0
    for d in range(N,0,-1):
        if d==a: continue
        c=[y for y in(x+d,x-d) if y in free]
        if len(c)!=1: return None
        x=c[0];free.discard(x);s.append(x)
    if free: return None
    p=[0]*(N+1);par(s,p);p[a]=0;return p
if __name__=="__main__":
    print("v at the end: N, longest cycle")
    print([(2**m,longest(end(2**m))) for m in range(2,17)])
    def order(N):
        M=2*N-1;x=2%M;j=1
        while x not in(1,M-1): x=2*x%M;j+=1
        return j
    assert all(longest(end(N))==order(N) for N in range(3,1500)); print("longest cycle = order of 2 mod 2N-1 up to sign: N=3..1499 ok")
    r=[]
    for N in range(4,1200):
        b=[longest(p) for a in range(max(1,N//3-2),N//3+4) for p in [bent(N,a)] if p]
        if b: r.append((min(b),N))
    print("v next to the end, bent zigzag exists for",len(r),"of 1196 N; N mod 3:",sorted({N%3 for _,N in r}))
    print("smallest longest cycle / log2 N:",sorted((round(k/log2(N),2),k,N) for k,N in r if N>30)[:12])
