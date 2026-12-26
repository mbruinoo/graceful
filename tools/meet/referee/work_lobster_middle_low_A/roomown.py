#!/usr/bin/env python3
"""Referee A: room lemma of lobster_middle_low.md, section 5, from the text. (1) adds the printed sums; every line is written as a pair of
functions left <= right and evaluated on unit vectors, so no formula is copied from room_low.py. (2) own exact simplex-free test: scipy if present."""
from fractions import Fraction as Fr
V='p q m n0 r s u v u1 v1 e1 e2 C'.split()   # y'=(u1,v1); v and u1 are eliminated below
def lin(f):  # affine function of a dict -> coefficient vector
    z={k:0 for k in V}; c=f(z); return [f({**z,k:1})-c for k in V]+[c]
P={"y'":(lambda x:x['u1'],lambda x:x['v1']),'N0':(lambda x:x['m'],lambda x:x['n0']),'O':(lambda x:x['p']-x['r'],lambda x:x['q']-x['n0']),'R0':(lambda x:x['r'],lambda x:x['s']),'y':(lambda x:x['u'],lambda x:x['v'])}
def a(z): return lambda x:sum(P[t][0](x) for t in z.split())
def b(z): return lambda x:sum(P[t][1](x) for t in z.split())
def F3a(z): return lin(lambda x:2*b(z)(x)+1-a(z)(x))
def F3b(z): return lin(lambda x:2*a(z)(x)+1-b(z)(x))
nA=lambda x:a("y' N0 O R0 y")(x); nB=lambda x:b("y' N0 O R0 y")(x)
H=lin(lambda x:x['p']+x['q']+2-(nA(x)+nB(x)-x['p']-x['q']))
pC=lin(lambda x:x['p']-x['C']); qC=lin(lambda x:x['q']-x['C']); AC=lin(lambda x:nA(x)-x['p']-1-x['C']); BC=lin(lambda x:nB(x)-x['q']-1-x['C'])
E1=lin(lambda x:9-x['e1']); E2=lin(lambda x:9-x['e2'])
# no room, from conditions 3 and 4 of the four-piece statement with b(x)<=1, a(x)+b(x)-1<=2 ; reading 2 with sides exchanged
A=lin(lambda x:b('y')(x)+1-x['p']); B=lin(lambda x:a('y')(x)+2-b('O R0')(x)); D=lin(lambda x:a('y')(x)+2-b("y' N0")(x))
A1=lin(lambda x:a("y'")(x)+1-x['q']); B1=lin(lambda x:b("y'")(x)+2-a('N0 O')(x)); D1=lin(lambda x:b("y'")(x)+2-a('R0 y')(x))
# b(O R0 y)=q+e1, a(y' N0 O)=p+e2: two equations
Q1=lin(lambda x:b('O R0 y')(x)-x['q']-x['e1']); Q2=lin(lambda x:a("y' N0 O")(x)-x['p']-x['e2'])
iv,iu=V.index('v'),V.index('u1')
def red(f):  # put the two equations in
    f=[Fr(t) for t in f]; c=f[iv]; f=[s-c*t for s,t in zip(f,Q1)]; c=f[iu]; f=[s-c*t for s,t in zip(f,Q2)]; return f
unit=lambda k:lin(lambda x:x[k])
S={"A A'":[(2,F3a("y'")),(2,unit('m')),(4,unit('s')),(1,F3b('y')),(4,H),(1,pC),(2,AC),(5,A),(4,A1)],
"A B'":[(2,F3b("y' N0")),(2,F3b('N0 O')),(2,F3a('R0')),(1,F3b('y')),(2,H),(3,pC),(2,E1),(2,E2),(5,A),(4,B1)],
"A D'":[(7,F3b("y' N0")),(1,F3b("y' N0 O")),(4,F3a('R0')),(5,F3b('y')),(1,H),(10,pC),(7,E1),(15,E2),(13,A),(9,D1)],
"B B'":[(12,F3b("y' N0")),(16,F3b('N0')),(8,F3b('N0 O')),(7,F3a('O R0')),(14,F3a('R0')),(18,F3a('R0 y')),(36,H),(3,pC),(12,AC),(42,B),(48,B1)],
"B D'":[(12,F3b("y' N0")),(3,F3a('O R0')),(6,F3a('R0')),(1,F3a('R0 y')),(3,H),(9,qC),(1,BC),(21,E2),(18,B),(14,D1)]}
want={"A A'":(18,3),"A B'":(60,3),"A D'":(248,10),"B B'":(315,15),"B D'":(280,10)}
ok=True
for k,L in S.items():
    t=red([sum(c*f[i] for c,f in L) for i in range(len(V)+1)]); c,cc=want[k]
    good=all(x==0 for i,x in enumerate(t[:-1]) if V[i]!='C') and t[V.index('C')]==-cc and t[-1]==c; ok&=good
    print(k,'0 <=',t[-1],'+',t[V.index('C')],'C','RIGHT' if good else 'WRONG',[(V[i],str(x)) for i,x in enumerate(t[:-1]) if x])
# the bound 31 is reached: an integer point with C=31 of all inequalities (searched), so 32 is the first value
ps=list(P); ALL=[H,pC,qC,AC,BC,E1,E2]+[unit(z) for z in V]+[f(' '.join(ps[i:j])) for i in range(5) for j in range(i+1,6) for f in(F3a,F3b)]
for i in range(5): ALL+=[lin(P[ps[i]][0]),lin(P[ps[i]][1])]
def point(C):
    e1=e2=9
    for n0 in range(0,5):
      for r in range(0,5):
        for m in range(0,e2+r+1):
          for s in range(0,e1+n0+1):
            u1=e2+r-m; v=e1+n0-s
            for v1 in range(max(0,C+1-e1-n0),2*(u1+m)+2):
              for u in range(max(0,C+1-e2-r),2*(v+s)+2):
                if v1+n0>u+2 or r+u>v1+2: continue
                for p in range(C,C+40):
                  x=dict(p=p,q=p,m=m,n0=n0,r=r,s=s,u=u,v=v,u1=u1,v1=v1,e1=e1,e2=e2,C=C); vec=[x[k] for k in V]+[1]
                  if all(sum(f*y for f,y in zip(g,vec))>=0 for g in ALL): return x
print('D D\', C=31:',point(31)); print('D D\', C=32:',point(32)); print('ALL RIGHT' if ok else 'NOT RIGHT')
