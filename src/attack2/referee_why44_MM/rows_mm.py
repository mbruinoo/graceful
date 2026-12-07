#!/usr/bin/env python3 -B
"""Item 2: the twelve rows of Section 4, written from the document's text.
(1) every deal checked from the definition for every L in the class, 3<=L<=LMAX
(2) every tabulated (side, j, faces, shadow, which length) checked for p up to PMAX
usage: rows_mm.py LMAX PMAX"""
import sys
from check_window import faces, spiral_over
LMAX=int(sys.argv[1]); PMAX=int(sys.argv[2])
# row: (var min, var max-lambda, L(v), m(v), a,b,c,e as lambda v, holes table)
R={}
def row(name,vmin,Lf,mf,af,bf,cf,ef,tab): R[name]=(vmin,Lf,mf,af,bf,cf,ef,tab)
# table entries: hole -> (side, j(v), face(v), shadow(v), length-name)
row('A',2,lambda q:3*q-2,lambda q:3*q+1,lambda q:3*q,lambda q:3*q+1,lambda q:2*q,lambda q:q+1,
    {'a':('H',lambda q:0,lambda q:0,lambda q:3*q,'a'),'b':('H',lambda q:0,lambda q:0,lambda q:3*q+1,'b'),'c':('H',lambda q:q-1,lambda q:q-1,lambda q:q+1,'e')})
row('B',2,lambda q:3*q-3,lambda q:3*q,lambda q:3*q,lambda q:3*q-1,lambda q:2*q-1,lambda q:q,
    {'a':('H',lambda q:0,lambda q:0,lambda q:3*q,'a'),'b':('H',lambda q:0,lambda q:0,lambda q:3*q-1,'b'),'c':('H',lambda q:q-1,lambda q:q-1,lambda q:q,'e')})
row('C',1,lambda p:5*p+1,lambda p:5*p+4,lambda p:p+1,lambda p:5*p+4,lambda p:2*p+2,lambda p:3*p+2,
    {'a':('L',lambda p:p+1,lambda p:4*p+3,lambda p:3*p+2,'e'),'b':('H',lambda p:0,lambda p:0,lambda p:5*p+4,'b'),'c':('L',lambda p:2*p+1,lambda p:3*p+3,lambda p:p+1,'a')})
row('D',0,lambda p:5*p+3,lambda p:5*p+6,lambda p:3*p+3,lambda p:5*p+6,lambda p:4*p+4,lambda p:p+2,
    {'a':('H',lambda p:2*p+1,lambda p:2*p+1,lambda p:p+2,'e'),'b':('H',lambda p:0,lambda p:0,lambda p:5*p+6,'b'),'c':('H',lambda p:p+1,lambda p:p+1,lambda p:3*p+3,'a')})
row('E',1,lambda p:5*p+2,lambda p:5*p+5,lambda p:5*p+5,lambda p:3*p+2,lambda p:4*p+3,lambda p:p+1,
    {'a':('H',lambda p:0,lambda p:0,lambda p:5*p+5,'a'),'b':('H',lambda p:2*p+1,lambda p:2*p+1,lambda p:p+1,'e'),'c':('H',lambda p:p+1,lambda p:p+1,lambda p:3*p+2,'b')})
row('F',1,lambda p:7*p+1,lambda p:7*p+4,lambda p:7*p+4,lambda p:3*p+2,lambda p:2*p+1,lambda p:p+1,
    {'a':('H',lambda p:0,lambda p:0,lambda p:7*p+4,'a'),'b':('L',lambda p:3*p+1,lambda p:4*p+3,lambda p:p+1,'e'),'c':('L',lambda p:2*p+1,lambda p:5*p+3,lambda p:3*p+2,'b')})
row('G',1,lambda p:9*p+2,lambda p:9*p+5,lambda p:5*p+2,lambda p:7*p+3,lambda p:8*p+4,lambda p:p+1,
    {'a':('H',lambda p:4*p+1,lambda p:4*p+1,lambda p:p+1,'e'),'b':('H',lambda p:2*p+1,lambda p:2*p+1,lambda p:5*p+2,'a'),'c':('H',lambda p:p+1,lambda p:p+1,lambda p:7*p+3,'b')})
row('H',0,lambda p:11*p+3,lambda p:11*p+6,lambda p:9*p+4,lambda p:7*p+3,lambda p:10*p+5,lambda p:3*p+2,
    {'b':('H',lambda p:4*p+1,lambda p:4*p+1,lambda p:3*p+2,'e'),'a':('H',lambda p:2*p+1,lambda p:2*p+1,lambda p:7*p+3,'b'),'c':('H',lambda p:p+1,lambda p:p+1,lambda p:9*p+4,'a')})
row('I',0,lambda p:11*p+5,lambda p:11*p+8,lambda p:3*p+2,lambda p:5*p+5,lambda p:4*p+4,lambda p:p+1,
    {'a':('L',lambda p:3*p+2,lambda p:8*p+7,lambda p:5*p+5,'b'),'c':('L',lambda p:4*p+3,lambda p:7*p+6,lambda p:3*p+2,'a'),'b':('L',lambda p:5*p+3,lambda p:6*p+6,lambda p:p+1,'e')})
row('J',1,lambda p:11*p-3,lambda p:11*p,lambda p:5*p+1,lambda p:3*p,lambda p:4*p+1,lambda p:p+1,
    {'b':('L',lambda p:3*p,lambda p:8*p+1,lambda p:5*p+1,'a'),'c':('L',lambda p:4*p,lambda p:7*p+1,lambda p:3*p,'b'),'a':('L',lambda p:5*p-1,lambda p:6*p+2,lambda p:p+1,'e')})
row('K',0,lambda p:13*p+4,lambda p:13*p+7,lambda p:3*p+2,lambda p:7*p+4,lambda p:8*p+5,lambda p:p+1,
    {'a':('L',lambda p:3*p+2,lambda p:10*p+6,lambda p:7*p+4,'b'),'b':('H',lambda p:6*p+2,lambda p:6*p+3,lambda p:p+1,'e'),'c':('H',lambda p:5*p+2,lambda p:5*p+3,lambda p:3*p+2,'a')})
row('M',0,lambda p:13*p+9,lambda p:13*p+12,lambda p:9*p+9,lambda p:5*p+5,lambda p:2*p+2,lambda p:3*p+3,
    {'c':('L',lambda p:2*p+2,lambda p:11*p+11,lambda p:9*p+9,'a'),'b':('L',lambda p:5*p+4,lambda p:8*p+8,lambda p:3*p+3,'e'),'a':('H',lambda p:4*p+3,lambda p:4*p+4,lambda p:5*p+5,'b')})
# side-test inequalities quoted in the text (for the stated minimal variable)
def ceil2(n): return -(-n//2)
SIDE={ 'A':lambda q: 2*q>ceil2(3*q-1), 'B':lambda q: 2*q-1>ceil2(3*q-2), 'C':lambda p: 2*p+1<ceil2(5*p+2),
 'D':lambda p: 3*p+3>ceil2(5*p+4),'E':lambda p:3*p+2>ceil2(5*p+3),'F':lambda p:3*p+1<ceil2(7*p+2),'G':lambda p:5*p+2>ceil2(9*p+3),
 'H':lambda p:7*p+3>ceil2(11*p+4),'I':lambda p:(p==0) or 5*p+3<ceil2(11*p+6),'J':lambda p:5*p-1<ceil2(11*p-2),
 'K':lambda p:(p==0) or (3*p+2<ceil2(13*p+5)<7*p+3),'M':lambda p:5*p+4<ceil2(13*p+10)<9*p+7}
def deal_from_definition(L,a,b,c):
    m=L+3; e=abs(c-b)
    if not(1<=a<=m and 1<=b<=m and 1<=c<=m and len({a,b,c})==3 and e<b and e>=1): return 'bad shorts'
    if len({a,b,e})!=3: return 'short lengths not distinct'
    X=[x for x in range(m+1) if x not in (a,b,c)]
    p=spiral_over(X)
    if len(p)!=L+1: return 'wrong count'
    if sorted(p)!=X: return 'labels'
    ds=[abs(p[i]-p[i-1]) for i in range(1,L+1)]
    if any(ds[i]<=ds[i+1] for i in range(L-1)): return 'not decreasing'
    if sorted(ds+[a,b,e])!=list(range(1,m+1)): return 'lengths not 1..m'
    return None
bad=0; tot=0; maxL={}
for name,(vmin,Lf,mf,af,bf,cf,ef,tab) in R.items():
    v=vmin
    while Lf(v)<=LMAX:
        L=Lf(v); m=mf(v); a,b,c,e=af(v),bf(v),cf(v),ef(v)
        assert m==L+3 and e==abs(c-b), (name,v)
        if L>=3:
            r=deal_from_definition(L,a,b,c); tot+=1
            if r: bad+=1; print('FAIL row',name,'v',v,'L',L,r)
            maxL[name]=L
        if not SIDE[name](v): print('side inequality fails',name,v); bad+=1
        v+=1
print('rows: deals checked from definition:',tot,'failures:',bad,'largest L per row',maxL)
# L classes
cls={'A':(3,1),'B':(3,0),'C':(5,1),'D':(5,3),'E':(5,2),'F':(7,1),'G':(9,2),'H':(11,3),'I':(11,5),'J':(11,8),'K':(13,4),'M':(13,9)}
for name,(vmin,Lf,*_) in R.items():
    mod,r=cls[name]
    assert all(Lf(v)%mod==r for v in range(vmin,vmin+50)), name
    first=Lf(vmin); firstcls=min(x for x in range(3,3+mod) if x%mod==r)
    print(name,'first L',first,'first class member>=3',firstcls,'OK' if first==firstcls else 'DIFFERENT', 'Lf(vmin-1)=',Lf(vmin-1))
# table check
tb=0; tn=0
for name,(vmin,Lf,mf,af,bf,cf,ef,tab) in R.items():
    for v in range(vmin,PMAX+1):
        L=Lf(v); m=mf(v); H={'a':af(v),'b':bf(v),'c':cf(v)}; lens={'a':af(v),'b':bf(v),'e':ef(v)}
        holes=sorted(H.values())
        X,Lo,Hi,nlo,fc=faces(m,holes)
        for hn,(side,jf,ff,shf,ln) in tab.items():
            h=H[hn]; sd,j,f,sh=fc[h]; tn+=1
            ok = (sd==side) and (side=='C' or j==jf(v)) and f==ff(v) and sh==shf(v) and sh==lens[ln] and shf(v)==abs(ff(v)-h)
            if not ok: tb+=1; print('TABLE MISMATCH',name,v,hn,(sd,j,f,sh),(side,jf(v),ff(v),shf(v),ln))
print('table entries checked',tn,'mismatches',tb)
# p=0 special cases
for name in 'IK':
    vmin,Lf,mf,af,bf,cf,ef,tab=R[name]
    m=mf(0); H=[af(0),bf(0),cf(0)]; X,Lo,Hi,nlo,fc=faces(m,sorted(H))
    print(name,'p=0: m',m,'holes',sorted(H),{h:fc[h] for h in sorted(H)},'shadows',sorted(fc[h][3] for h in H),'lengths',sorted([af(0),bf(0),ef(0)]))
p=spiral_over([x for x in range(13) if x not in (2,5,9)]); print('M p=0 spiral',p)
