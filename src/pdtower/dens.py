#!/usr/bin/env python3
"""dens.py FILE < nothing: reads the 'a = Mk+q, k from x to y' lines of symb (env CAPS) and prints the share of all large a that have a tower, and the a up to 700"""
import re,sys
from math import lcm
F=set()
for l in open(sys.argv[1]):
    m=re.match(r'a = (\d+)$',l)
    if m:F.add((0,int(m[1]),0,0))
    m=re.match(r'a = (\d+)k([+-]\d+), k from (-?\d+) to (\S+)',l)
    if m:F.add((int(m[1]),int(m[2]),int(m[3]),None if m[4]=='infinity' else int(m[4])))
M=1
for p,q,x,y in F:
    if p and y is None:M=lcm(M,p)
B=bytearray(M)
for p,q,x,y in F:
    if p and y is None:
        for t in range(q%p,M,p):B[t]=1
print(f'{sum(B)} of every {M} large a: {sum(B)/M:.4f};  a to 700:',*[a for a in range(60,700) if any((p==0 and a==q) or (p and (a-q)%p==0 and (a-q)//p>=x and (y is None or (a-q)//p<=y)) for p,q,x,y in F)][:12])
