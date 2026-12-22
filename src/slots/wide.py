# wide.py N : the wide-node rule on every tree to N nodes.  c a node, f nodes at even distance from c (c counted), k = nodes at odd distance 3 or more, h = neighbours of c that are not leaves.
# Argued: a line with a gap needs h <= 2 + k + sqrt(2k(f-1)).  "sharp" = the exact optimum of the same counting (no square roots).
import sys
from math import sqrt
from functools import lru_cache
from collections import Counter
from nogap import adj,canon,far
@lru_cache(None)
def side(r,k):
    """r rows on one side of c, k arcs to spare: most different non-outermost columns that r arcs with sums 0..r-1 can use"""
    s=r*(r-1)//2-(r-k)*(r-k-1)//2 if k<=r else r*(r-1)//2
    h=0
    while (h+1)*(h+2)//2<=s:h+=1
    return h
@lru_cache(None)
def most(f,k): return max((r>0)+(f-1-r>0)+k+side(r,a)+side(f-1-r,k-a) for r in range(f) for a in range(k+1))
def forbids(a):
    w=s=False
    for c in range(len(a)):
        h=sum(len(a[x])>1 for x in a[c])
        if h<3: continue
        d=far(a,c)[1];f=sum(x%2==0 for x in d.values());k=sum(x%2 and x>=3 for x in d.values())
        w|=h>2+k+sqrt(2*k*(f-1))+1e-9;s|=h>most(f,k)
    return w,s
if __name__=='__main__':
    N=int(sys.argv[1]);seen={}
    for l in open('out/all.txt'):
        q,_,S,*_=l.split();n=q.count('(')
        if n>N: break
        if n<7: continue
        a=adj(q);c,D=canon(a)
        if c not in seen: seen[c]=(n,int(S)==0,D==4)+forbids(a)
    for n in range(7,N+1):
        v=[x for x in seen.values() if x[0]==n];z=[x for x in v if x[1]]
        print(n,'trees',len(v),'no gap',len(z),'forbidden by the rule',sum(x[3] for x in z),'sharp',sum(x[4] for x in z),'(diameter 4:',sum(x[2] for x in z),') wrongly forbidden',sum((x[3] or x[4]) and not x[1] for x in v))
