#!/usr/bin/env python3
"""two.py A B J        comb with arms of A and B spine nodes round a middle node 0, J leaves on every spine node
   two.py A B x,y,..   leaf numbers x,y,.. repeating outward from the middle (0 itself gets the first)"""
import sys
A,B=map(int,sys.argv[1:3]);J=[int(x) for x in sys.argv[3].split(',')]
E=[];d={0:0};n=1
for l in (A,B):
    p=0
    for i in range(l):E.append((p,n));d[n]=i+1;p=n;n+=1
V=int(sys.argv[4]) if len(sys.argv)>4 else None   # optional: leaf number of the middle node
for v in range(n):
    for _ in range(V if V is not None and v==0 else J[d[v]%len(J)]):E.append((v,n));n+=1
print(' '.join('%d-%d'%e for e in E))
