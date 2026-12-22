#!/usr/bin/env python3
"""paths.py TABLE : for bare paths rooted at any node, which slots are missing (exact, from alpha.cpp). To compare with Cattell 2007 as quoted by Superdock, Theorem 2.8."""
import sys
leg=lambda m:'('*m+')'*m
T={l.split()[0]:l.split() for l in open(sys.argv[1])}
for n in range(2,13):
    for i in range((n+1)//2):
        a,b=sorted([leg(i),leg(n-1-i)]); nm='('+a+b+')'
        r=T.get(nm); f=int(r[2]); m=[t for t in range(f) if not int(r[3])>>t&1]
        if m: print('%d nodes, root %d steps from an end: side of %d, slots missing %s'%(n,i,f,m))
