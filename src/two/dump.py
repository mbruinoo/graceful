#!/usr/bin/env python3
"""dump.py M0 M1 [random COUNT MMAX] : writes fillings made by twolegs.py as lines 'a b t | slots of leg A | slots of leg B' to stdout (for verify.py)"""
import sys,random
from twolegs import legs
a=sys.argv
if a[1]=='random':
    r=random.Random(7);n,mx=int(a[2]),int(a[3])
    cases=[]
    for _ in range(n):
        M=r.randint(20,mx);A=r.randint(2,M//2);cases.append((A,M-A,r.randint(0,M-2)))
else: cases=[(A,M-A,t) for M in range(int(a[1]),int(a[2])+1) for A in range(2,M-1) for t in range(M-1)]
for A,B,t in cases:
    r=legs(A,B,t)
    print(A,B,t,'|',*(r[0] if r else ['none']),'|',*(r[1] if r else []))
