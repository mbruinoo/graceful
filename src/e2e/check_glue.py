#!/usr/bin/env python3
"""check_glue.py : every yes of glue.py on small random trees (14 to 16 nodes) against direct search: a line with v on 0, with a throat (al=1) or any (al=0)"""
import random,ctypes
from glue import *
from e2e import D
L4=ctypes.CDLL(D+'/out/fill40.so');c={}
for n in (14,15,16):
    for k in KINDS:
        r=random.Random(k+str(n))
        for _ in range(12):
            adj,v=gen(k,n,r);g=Glue(adj)
            for al in (1,0):
                if not g.Z(v,adj[v],al): c[al,'no']=c.get((al,'no'),0)+1;continue
                par,_=g.par(v,adj[v]);M=n-1;o=(I*n)();q=L4.fill(M,0,(I*n)(*par),al,(I*n)(),(I*n)(),(I*16)(),25,ctypes.c_long(4*10**7),0,o)
                x=[0]+[o[i] for i in range(1,n)]
                if q>=0: assert sorted(x)==list(range(n)) and sorted(abs(x[i]-x[par[i]]) for i in range(1,n))==list(range(1,n))
                t='yes, a line exists' if q>=0 else 'WRONG' if q==-1 else 'yes, search not finished';c[al,t]=c.get((al,t),0)+1
print(c)
