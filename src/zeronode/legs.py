"""python3 legs.py : the 96 linear systems of the two-legs rule (WRITEUP.md, part C), with N = 1."""
import itertools
from fractions import Fraction as F
res={}
for perm in itertools.permutations(range(4)):
  for s1,s2 in itertools.product((1,-1),repeat=2):
    # (p,q,r,s)[perm[i]] = expression i ; expressions: N-p, N-r, s1(p-q), s2(r-s); unit N=1
    ex=[([-1,0,0,0],1),([0,0,-1,0],1),([s1,-s1,0,0],0),([0,0,s2,-s2],0)]
    M=[]
    for i,(c,k) in enumerate(ex):
      row=[F(-x) for x in c]; row[perm[i]]+=1; M.append(row+[F(k)])
    r=0;piv=[]
    for col in range(4):
      t=next((i for i in range(r,4) if M[i][col]),None)
      if t is None: continue
      M[r],M[t]=M[t],M[r]; M[r]=[x/M[r][col] for x in M[r]]
      for i in range(4):
        if i!=r and M[i][col]: M[i]=[a-M[i][col]*b for a,b in zip(M[i],M[r])]
      piv.append(col); r+=1
    if any(M[i][4] for i in range(r,4)): continue
    if r<4: res.setdefault('free',[]).append((perm,s1,s2,M,piv)); continue
    v=tuple(M[i][4] for i in range(4))
    ok=all(0<x<1 for x in v) and len(set(v))==4 and s1*(v[0]-v[1])>0 and s2*(v[2]-v[3])>0
    if ok: res.setdefault('sol',set()).add(v)
for v in sorted(res.get('sol',[])): print([str(x) for x in v])
print('underdetermined systems:',len(res.get('free',[])))
for p,a,b,M,piv in res.get('free',[]): print(p,a,b,[[str(x) for x in r] for r in M[:len(piv)]])
