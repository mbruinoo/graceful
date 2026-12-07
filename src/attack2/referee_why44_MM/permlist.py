#!/usr/bin/env python3 -B
"""Item 4: for each m<=600 list which candidates give real spiral deals; compare with the 22 documented types and the formula.
usage: permlist.py candfile candoutfile"""
import sys,collections,re
from fractions import Fraction as Fr
C=[]
for line in open(sys.argv[1]):
    v=list(map(int,line.split())); den=v[6]; C.append((tuple(Fr(x,den) for x in v[:3]),tuple(Fr(x,den) for x in v[3:6])))
src=open('analyse_cands.py').read()
seg=src[src.index('T=[((1,1'):src.index('tidx=')]
ns={'Fr':Fr}; exec(seg,ns); T=ns['T']; doc_classes=ns['doc_classes']
tid={t:i for i,t in enumerate(T)}
at=collections.defaultdict(set)
for l in open(sys.argv[2]):
    i,m,a,b,c=map(int,l.split()); at[m].add(i)
def fails(L): return L%45 in (5,14,35,44) and L%7!=1 and L%11 not in (3,5,8) and L%13 not in (4,9)
MM=600
nodeal=[m for m in range(6,MM+1) if not at[m]]
print('m in [6,600] with no candidate giving a deal -> L:',[m-3 for m in nodeal])
print(' equals formula failures for L in [3,597]:',[m-3 for m in nodeal]==[L for L in range(3,598) if fails(L)])
bad=0; small=collections.defaultdict(int)
for m in range(4,MM+1):
    got={C[i] for i in at[m]}
    docgot={tid[t] for t in got if t in tid}
    nondoc=[t for t in got if t not in tid]
    pred={i for i,(D2,cl) in enumerate(doc_classes) if m%D2 in cl}
    if m>88:
        if nondoc or docgot!=pred: bad+=1; print('m',m,'mismatch',sorted(docgot),sorted(pred),len(nondoc))
    elif nondoc: small[m]=len(nondoc)
print('m in (88,600]: types giving a deal == types predicted by documented classes; mismatches:',bad)
print('m<=88 with some non-documented candidate giving a deal:',len(small),'largest such m:',max(small) if small else None)
