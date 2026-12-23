"""Independent check of grid.h: number of trees with one cell on each antidiagonal, at most CAP edges per node, by plain
product over all cells (no pruning) with networkx-free union-find.  brute_check.py N CAP"""
import sys
from itertools import product
def count(a,b,cap):
    n=a+b; c=0
    for ch in product(*[[(i,s-i) for i in range(a) if 0<=s-i<b] for s in range(n-1)]):
        d=[0]*n; p=list(range(n)); ok=True
        def f(x):
            while p[x]!=x: x=p[x]
            return x
        for i,j in ch:
            d[i]+=1; d[a+j]+=1; x,y=f(i),f(a+j)
            if x==y: ok=False; break
            p[x]=y
        c+= ok and max(d)<=cap
    return c
n,cap=int(sys.argv[1]),int(sys.argv[2]); print(n,cap,[count(a,n-a,cap) for a in range(1,n//2+1)])
