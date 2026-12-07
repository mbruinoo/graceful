#!/usr/bin/env python3 -B
"""Item 4: analyse candidate evaluation.  usage: analyse_cands.py candfile outfile MMAX [B_expected]
candfile lines: Pa Pb Pc Qa Qb Qc den ;  outfile lines: idx m a b c (valid spiral deals)"""
import sys, collections
from fractions import Fraction as Fr
from math import lcm
cf, of, MMAX = sys.argv[1], sys.argv[2], int(sys.argv[3]); Bexp=int(sys.argv[4]) if len(sys.argv)>4 else None
C=[]
for line in open(cf):
    v=list(map(int,line.split())); den=v[6]
    C.append((tuple(Fr(x,den) for x in v[:3]),tuple(Fr(x,den) for x in v[3:6])))
deals=collections.defaultdict(set)   # idx -> set of m
for line in open(of):
    i,m,a,b,c=map(int,line.split()); deals[i].add(m)
print('candidates',len(C),'with at least one real deal for m<=%d:'%MMAX,len(deals))
# 22 types of the document
T=[((1,1,Fr(2,3)),(0,-1,-1)),((1,1,Fr(2,3)),(-1,0,Fr(-2,3))),((1,Fr(3,5),Fr(4,5)),(0,-1,-1)),((Fr(3,5),1,Fr(4,5)),(Fr(-3,5),0,Fr(-4,5))),
 ((Fr(1,5),1,Fr(2,5)),(Fr(1,5),0,Fr(2,5))),((1,Fr(3,7),Fr(2,7)),(0,Fr(2,7),Fr(-1,7))),((Fr(3,7),Fr(5,7),Fr(6,7)),(Fr(-5,7),Fr(-6,7),Fr(-3,7))),
 ((Fr(1,3),Fr(1,3),Fr(4,9)),(1,0,1)),((Fr(5,9),Fr(1,3),Fr(2,9)),(Fr(13,9),Fr(2,3),Fr(-2,9))),((Fr(5,9),Fr(7,9),Fr(8,9)),(Fr(-7,9),Fr(-8,9),Fr(-4,9))),
 ((1,Fr(1,3),Fr(4,9)),(0,0,Fr(1,3))),((Fr(1,3),Fr(1,3),Fr(4,9)),(0,1,Fr(4,3))),((Fr(5,11),Fr(3,11),Fr(4,11)),(1,0,1)),
 ((Fr(9,11),Fr(7,11),Fr(10,11)),(Fr(-10,11),Fr(-9,11),Fr(-5,11))),((Fr(3,11),Fr(7,11),Fr(2,11)),(Fr(4,11),Fr(13,11),Fr(-1,11))),
 ((Fr(3,11),Fr(5,11),Fr(4,11)),(Fr(-2,11),Fr(15,11),Fr(12,11))),((Fr(3,13),Fr(7,13),Fr(8,13)),(Fr(5,13),Fr(3,13),Fr(9,13))),
 ((Fr(9,13),Fr(5,13),Fr(2,13)),(Fr(9,13),Fr(5,13),Fr(2,13))),((Fr(1,3),Fr(3,5),Fr(4,5)),(0,0,0)),((Fr(7,15),Fr(1,3),Fr(4,15)),(Fr(17,15),Fr(2,3),Fr(-1,15))),
 ((Fr(1,5),Fr(3,5),Fr(8,15)),(Fr(1,5),Fr(3,5),Fr(1,5))),((Fr(1,3),Fr(3,7),Fr(2,7)),(Fr(2,3),1,0))]
T=[(tuple(Fr(x) for x in P),tuple(Fr(x) for x in Q)) for P,Q in T]
doc_classes=[(6,[0,3]),(6,[1,4]),(10,[0,5]),(10,[1,6]),(10,[4,9]),(14,[4,11]),(14,[4,11]),(18,[0,9]),(18,[1,10]),(18,[5,14]),(18,[6,15]),(18,[6,15]),
 (22,[0,11]),(22,[6,17]),(22,[6,17]),(22,[8,19]),(26,[7,20]),(26,[12,25]),(30,[0,15]),(30,[4,19]),(30,[9,24]),(42,[7,28])]
tidx={t:i for i,t in enumerate(T)}
cidx={c:i for i,c in enumerate(C)}
print('document types found among candidates:',sum(1 for t in T if t in cidx),'of 22')
# classes + outcomes
flip_max=0; flip_arg=None; alive=[]  # (idx, D2, residue)
nclasses=0
for i in sorted(deals):   # candidates with no deal at all for m<=MMAX have no flip and are never alive
    P,Q=C[i]
    den=1
    for x in P+Q: den=lcm(den,x.denominator)
    D2=lcm(den,2)
    for r in range(D2):
        if all((P[k]*r+Q[k]).denominator==1 for k in range(3)):
            nclasses+=1
            ms=range(r if r>=4 else r+D2*((4-r+D2-1)//D2), MMAX+1, D2)
            ms=[m for m in ms if m>=4]
            if not ms: continue
            out=[(m in deals.get(i,())) for m in ms]
            fin=out[-1]
            # check stability: final run
            last=max([ms[j] for j in range(len(ms)) if out[j]!=fin],default=0)
            if last>flip_max: flip_max=last; flip_arg=(i,D2,r)
            if fin:
                alive.append((i,D2,r,last))
            # require at least 3 stable samples
            nstable=sum(1 for m in ms if m>last)
            if nstable<3: print('WARN few stable samples',i,D2,r)
print('integral classes examined (only candidates with some deal):',nclasses)
print('largest last-flip m over all candidate classes (<= %d):'%MMAX,flip_max,flip_arg)
if Bexp: print('document bound B =',Bexp,' observed last flip <= B:',flip_max<=Bexp)
print('alive classes (final outcome = deal):',len(alive),' distinct candidates:',len({a[0] for a in alive}))
types=collections.defaultdict(list)
for i,D2,r,last in alive: types[i].append((D2,r))
print('alive types:',len(types))
doc_set=set(tidx)
mine={C[i] for i in types}
print('alive types equal the 22 document types:',mine==doc_set,' extra:',len(mine-doc_set),' missing:',len(doc_set-mine))
for t in mine-doc_set: print('  EXTRA',t,types[cidx[t]])
for t in doc_set-mine: print('  MISSING',t)
bad=0
for t,i in tidx.items():
    if t in mine:
        D2,cl=doc_classes[i]
        got=sorted(r for d,r in types[cidx[t]]); 
        if got!=sorted(cl) or any(d!=D2 for d,r in types[cidx[t]]): bad+=1; print('class mismatch type',i,t,'doc',D2,cl,'mine',types[cidx[t]])
print('type class mismatches:',bad)
# union of alive classes in m mod 90090 and comparison with formula
PER=90090
cov=[False]*PER
for i,D2,r,last in alive:
    assert PER%D2==0
    for m in range(r,PER,D2): cov[m]=True
def fails_form(L): return L%45 in (5,14,35,44) and L%7!=1 and L%11 not in (3,5,8) and L%13 not in (4,9)
mis=[m for m in range(PER) if cov[m]==fails_form((m-3)%45045)]  # alive <=> deal exists <=> NOT failing
print('period 90090 comparison (alive-union vs Theorem W complement): mismatching residues of m mod 90090:',len(mis))
print('alive-union density',sum(cov)/PER,' expected',1-2112/45045)
# lcm of moduli
import math
print('lcm of moduli',math.lcm(*{a[1] for a in alive}))
# per-m: number of types giving deals, for m in (88,MMAX]
