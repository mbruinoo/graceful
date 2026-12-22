#!/usr/bin/env python3
"""leafy.py filter   : stdin trees, keep those in which every non-leaf node has a leaf neighbour
   leafy.py rand k count seed [max] : random tree on k nodes, 1..max extra leaves on every node (max=1: one leaf on each)"""
import sys,random
if sys.argv[1]=='filter':
    for l in sys.stdin:
        E=[tuple(map(int,x.split('-'))) for x in l.split()]; d={}
        for a,b in E: d[a]=d.get(a,0)+1; d[b]=d.get(b,0)+1
        ok={a for a,b in E if d[b]==1}|{b for a,b in E if d[a]==1}
        if all(v in ok for v in d if d[v]>1): print(l.strip())
else:
    k,c,s=map(int,sys.argv[2:5]); m=int(sys.argv[5]) if len(sys.argv)>5 else 1; r=random.Random(s)
    for _ in range(c):
        E=[(r.randrange(v),v) for v in range(1,k)]; n=k
        for v in range(k):
            for _ in range(r.randint(1,m)): E.append((v,n)); n+=1
        print(' '.join('%d-%d'%e for e in E))
