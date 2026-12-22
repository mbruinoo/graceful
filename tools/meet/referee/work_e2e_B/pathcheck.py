#!/usr/bin/env python3
"""pathcheck.py N : second, separate search. Walk each bare path from one end, all zigzags with distinct labels and lengths and a throat; labels each node i takes, on its low side."""
import sys
for n in range(2,int(sys.argv[1])+1):
    big=(n+1)//2; got=[set() for _ in range(n)]
    for k in {big,n-big}:                                   # k labels on the low side; node 0 low iff k is the size of its class
        if k!=big: continue
        def go(seq,ul,ue):
            i=len(seq)
            if i==n:
                for j,x in enumerate(seq): got[j].add(x if x<k else n-1-x)
                return
            for x in (range(k) if i%2==0 else range(k,n)):
                if x in ul: continue
                e=abs(x-seq[-1]) if seq else None
                if e in ue: continue
                go(seq+[x],ul|{x},ue|{e} if e else ue)
        go([],frozenset(),frozenset())
    for i in range((n+1)//2):
        f=big if i%2==0 else n-big; m=sorted(set(range(f))-got[i])
        if m: print('%d nodes, root %d steps from an end: side of %d, slots missing %s'%(n,i,f,m))
