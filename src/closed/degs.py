#!/usr/bin/env python3
"""degs.py OUTFILES : roots without a build (or undecided), counted by nodes and root degree; paths apart; prints those of degree 3 or more"""
import sys,collections
C=collections.Counter(); tot=collections.Counter()
for f in sys.argv[1:]:
    for l in open(f):
        h,r=l.rstrip().split('|'); e=h.split()[2:]; n=int(h.split()[1]); d=collections.Counter(int(a) for x in e for a in x.split('-'))
        for z in r.split():
            v,s=z.split(':'); k=d[int(v)]; tot[n,min(k,3)]+=1
            if s[0]!='1':
                C[n,min(k,3),s[0],'path' if max(d.values())<3 else 'tree']+=1
                if k>=3: print('DEGREE',k,n,' '.join(e),'root',v,s)
for k in sorted(tot): print('nodes',k[0],'degree','3+' if k[1]==3 else k[1],'roots',tot[k],'not found',{a[2:]:c for a,c in C.items() if a[:2]==k})
