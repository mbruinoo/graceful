import re, ast
from math import isqrt
from ref import *
def cm2(m):
    Y=2*m+1; Xmin=isqrt(2*Y*Y-1)+1   # least X with X^2>=2Y^2 (2Y^2 never a square)
    # X=4k-4m-2 >= Xmin
    return m + (Xmin+2+3)//4 if False else (Xmin+4*m+2+3)//4
for m in range(0,3000): assert cm2(m)==cm(m)
LIM=20000
stored=[]
for line in open('../mix23/framescan_opt.out'):
    mt=re.match(r'\s+block (\d+) (\d+) (\d+) (\[.*\])\s*$',line)
    if mt: stored.append((int(mt.group(1)),[list(t) for t in ast.literal_eval(mt.group(4))]))
bases=dict()
for m,legs in stored:
    k=len(legs);O=sum(len(l)==3 for l in legs);E=k-O
    if E-m<=2 and k==cm2(m):
        bases.setdefault(m,legs)
bases_list=list(bases.items())+[BASES[x] for x in 'ABCD' if False]
lifted=set(); nb=0
starts=list(bases.items())+[(BASES[x][0],BASES[x][1]) for x in 'ABC']  # catalog uses 3 small bases + stored
for m0,legs in starts:
    m,l=m0,legs
    while True:
        m,l=lift(m,l)
        if m>LIM: break
        assert check_block(m,l) is None and len(l)==cm2(m)
        lifted.add(m); nb+=1
rot=[m for m in range(3,LIM+1) if 2*(-(-(6*m+3)//7))==cm2(m)]
expl=set(lifted)|set(rot)
print("bases",len(starts),"lifted blocks",nb,"explicit offsets m<=300:",len([x for x in expl if x<=300]),"m<=20000:",len(expl))
print("with only 4 bases (A-D), lifts+Rot3 m<=300:",len([x for x in (set(rot)|{3,20,119,696,4059,8,49,288,1681,9800,13,78,457,2666,15541,18,107,626,3651}) if x<=300]))
