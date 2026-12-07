#!/usr/bin/env python3 -B
"""Item 4: enumerate the linear systems of Lemma 3.3 and the defect boxes of Lemma 3.2; write candidates (P,Q) to a file.
usage: cands.py outfile [wide]"""
import sys, itertools
from fractions import Fraction as Fr
wide = len(sys.argv)>2
def det3(M):
    return (M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0]))
def inv3(M):
    d=det3(M)
    if d==0: return None,0
    C=[[0]*3 for _ in range(3)]
    for i in range(3):
        for j in range(3):
            r=[x for x in range(3) if x!=i]; c=[x for x in range(3) if x!=j]
            mi=M[r[0]][c[0]]*M[r[1]][c[1]]-M[r[0]][c[1]]*M[r[1]][c[0]]
            C[i][j]=(-1)**(i+j)*mi
    # inverse = adj/d, adj = C^T
    return [[Fr(C[j][i],d) for j in range(3)] for i in range(3)], d
BOX={'L':range(-1,4),'H':range(-2,3),'C':range(-2,4)}
if wide: BOX={'L':range(-3,4),'H':range(-3,4),'C':range(-6,19)}
cands={}; dets=set(); nsys=0; sing=0
for sides in itertools.product('LCH',repeat=3):
    for perm in itertools.permutations(range(3)):   # lengths of hole i is lam[perm[i]], lam=(a,b,e)
        for eps in (1,-1):
            lam=[(1,0,0),(0,1,0),(0,-eps,eps)]
            M=[];U=[]
            for i in range(3):
                hv=[0,0,0]; hv[i]=1
                l=lam[perm[i]]
                if sides[i]=='L': M.append([-2*hv[k]-l[k] for k in range(3)]); U.append(-1)
                elif sides[i]=='H': M.append([2*hv[k]-l[k] for k in range(3)]); U.append(1)
                else: M.append([2*hv[k] for k in range(3)]); U.append(1)
            nsys+=1
            Mi,d=inv3(M)
            if Mi is None: sing+=1; continue
            dets.add(abs(d))
            P=tuple(sum(Mi[r][k]*U[k] for k in range(3)) for r in range(3))
            for dv in itertools.product(*[BOX[s] for s in sides]):
                w=[(-dv[i] if sides[i]!='C' else dv[i]) for i in range(3)]
                Q=tuple(sum(Mi[r][k]*w[k] for k in range(3)) for r in range(3))
                cands[(P,Q)]=cands.get((P,Q),0)+1
print('systems',nsys,'singular',sing,'|det| values',sorted(dets))
print('distinct (P,Q):',len(cands))
from math import lcm
with open(sys.argv[1],'w') as f:
    for (P,Q) in cands:
        den=1
        for x in P+Q: den=lcm(den,x.denominator)
        f.write(' '.join(str(int(x*den)) for x in P+Q)+' %d\n'%den)
