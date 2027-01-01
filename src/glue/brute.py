# Second program, other method: put numbers on the nodes of each rooted tree one by one (no list of labellings), all gluings to n nodes.
import sys
from functools import lru_cache
N=int(sys.argv[1]) if len(sys.argv)>1 else 9
def Z(t):
    par=[]
    def walk(s,p):
        i=len(par);par.append(p)
        for c in s: walk(c,i)
    walk(t,-1);n=len(par);num=[0]*n
    def rec(i,used,lens):
        if i==n: return 1
        r=0;q=num[par[i]]
        for x in range(1,n):
            d=abs(x-q)
            if not used>>x&1 and not lens>>d&1: num[i]=x;r+=rec(i+1,used|1<<x,lens|1<<d)
        return r
    return rec(1,1,0)
Zc=lru_cache(None)(Z)
@lru_cache(None)
def trees(n):  # rooted trees as sorted tuples of limbs
    if n==1: return [()]
    o=set()
    for k in range(1,n):
        for limb in trees(k):
            for rest in trees(n-k): o.add(tuple(sorted(rest+(limb,))))
    return sorted(o)
def star(s): return all(c==() for c in s)
def D(t): return len(t)==2 and star(t[0]) and star(t[1])
def size(t): return 1+sum(map(size,t))
for n in range(3,N+1):
    pairs=below=exc=0
    for a in range(2,(n+1)//2+1):
        b=n+1-a
        for s in trees(a):
            for u in trees(b):
                if a==b and u<s: continue
                g=tuple(sorted(s+u));pairs+=1
                if Zc(g)<max(1,Zc(s))*max(1,Zc(u)):
                    below+=1;assert Zc(g)==0 and D(g),(s,u)
                    exc+=1
    print(n,'pairs',pairs,'below the product',below,'all of them two stars at the root with count 0:',exc)
