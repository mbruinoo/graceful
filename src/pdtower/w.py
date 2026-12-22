#!/usr/bin/env python3
"""w.py N..: leaves NOT on v; 'any leaf class can be the first to go' for v of LARGEST degree and for deg v >= 3: misses with a single leaf / leaf or pair, rest graceful / strippable"""
import sys
from nogr import deg
for n in map(int,sys.argv[1:]):
    R=[l.split() for l in open(f'out/t{n}.txt')];star='('+'()'*(n-1)+')'
    for nm,sel in (('v largest',lambda r:r[1]=='1'),('deg v>=3',lambda r:deg(r[0])>=3),('any v',lambda r:1)):
        X=[r for r in R if sel(r) and r[0]!=star];o=f'{n} {nm:10}{len(X):7}'
        for t,m in (('single,graceful',1),('leaf/pair,graceful',3),('single,strip',4),('leaf/pair,strip',12)):
            b=[r for r in X if any(not int(x)&m and not int(x)&64 for x in r[17].split(','))];b.sort(key=lambda r:r[0]);o+=f' | {t} {len(b)}'+(' '+' '.join(r[0] for r in b[:3]) if nm=='v largest' else '')
        print(o)
