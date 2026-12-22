#!/usr/bin/env python3
"""tab.py N1 N2 ...: misses of every class of tower.cpp split by the degree of v (1, 2, 3, 4+) and, for degree 3 or more, first misses"""
import sys
from nogr import deg
nm=['stripA','stripO','pd1A','strip3','allA','allO','sorted','strip1'];C={k:i+3 for i,k in enumerate(nm)};C.update(strongA=13,strongO=14,PD_A=15,PD_O=16)
for n in sys.argv[1:]:
    R=[l.split() for l in open(f'out/t{n}.txt')];D=[min(4,deg(r[0])) for r in R]
    print(f'--- {n} nodes; rooted trees with a line, by degree of v 1,2,3,4+:',[D.count(d) for d in (1,2,3,4)])
    for k in list(C)+['PD2_A','PD2_O']:
        bad=[(d,r[0]) for d,r in zip(D,R) if (int(r[11 if k[-1]=='A' else 12])<2 if k[:3]=='PD2' else r[C[k]]=='0')]
        c=[sum(b[0]==d for b in bad) for d in (1,2,3,4)]
        print(f'{k:8}',*(f'{x:6}' for x in c),'  ',' '.join([b[1] for b in bad if b[0]>=3][:3]))
    def first(t,m): return [(d,r[0]) for d,r in zip(D,R) if d>=3 and any(not int(x)&m for x in r[17].split(','))]
    for m,t in ((3,'every class first: graceful'),(12,'into stripA'),(4,'single into stripA'),(48,'into strip3'),(16,'single into strip3')):
        b=[x for x in first(t,m) if x[1]!='('+'()'*(int(n)-1)+')'];print(f'  first({t}): {len(b)} misses, deg 3 or more',' '.join(x[1] for x in b[:4]))
