#!/usr/bin/env python3
"""nogr.py N: rooted trees on N nodes (own generator) that do not occur in out/tN.txt = (T, v) with no graceful line with v on slot 0; and the degree of v"""
import sys
from functools import lru_cache
from itertools import combinations_with_replacement as cwr
@lru_cache(None)
def T(n): return [ '('+f+')' for f in F(n-1,n-1) ]
@lru_cache(None)
def F(n,mx):
    if n==0: return ['']
    r=[]
    def go(left,k,parts):
        if left==0: r.append(''.join(sorted(parts)));return
        if k==0: return
        for c in range(left//k,-1,-1):
            for q in cwr(T(k),c): go(left-c*k,k-1,parts+list(q))
    go(n,min(mx,n),[]);return r
def deg(s):
    d=k=0
    for c in s:
        if c=='(':
            d+=1; k+=d==2
        else: d-=1
    return k
if __name__=='__main__':
    n=int(sys.argv[1]);A=set(T(n));B={l.split()[0] for l in open(f'out/t{n}.txt')}
    assert B<=A
    miss=sorted(A-B);print(n,len(A),'rooted trees, no line:',len(miss));print('\n'.join(f'  deg {deg(s)} {s}' for s in miss))
