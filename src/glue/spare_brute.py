"""Second program for spare.cpp: numbers are given to the nodes of each tree one by one. Trees are nested tuples of branches. python3 spare_brute.py 6"""
import sys
from functools import lru_cache
from fractions import Fraction
from itertools import combinations_with_replacement as cwr
def size(t): return 1+sum(map(size,t))
@lru_cache(None)
def trees(n):
    if n==1: return [()]
    out=set()
    def go(left,maxs,acc):
        if not left: out.add(tuple(sorted(acc)));return
        for s in range(min(left,maxs),0,-1):
            for b in trees(s): go(left-s,s,acc+[b])
    go(n-1,n-1,[]); return sorted(out)
@lru_cache(None)
def L(t):
    t=t+((),); par=[]
    def walk(t,p):
        i=len(par); par.append(p)
        for b in t: walk(b,i)
    walk(t,-1); n=len(par); num=[0]*n
    def rec(i,nums,lens):
        if i==n: return 1
        r=0
        for v in range(1,n):
            d=abs(v-num[par[i]])
            if not nums>>v&1 and not lens>>d&1: num[i]=v; r+=rec(i+1,nums|1<<v,lens|1<<d)
        return r
    return rec(1,1,0)
if __name__=='__main__':
    N=int(sys.argv[1]); w=[]; 
    for n in range(1,N+1):
        r=[Fraction(n*L((t,)),L(t)) for t in trees(n)]; print('planted',n,len(r),'least',min(r))
    for n in range(3,N+2):
        r=[Fraction(L(tuple(sorted(s+u))),L(s)*L(u)) for a in range(2,n) if a<=n+1-a for s in trees(a) for u in trees(n+1-a) if a<n+1-a or s<=u]; print('glued',n,len(r),'least',min(r))
