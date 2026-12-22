# The picture in the limit: line = [0,1], zigzag bracket of length t covers ((1-t)/2,(1+t)/2), new nodes at rational points.
# Conditions relaxed at ties (a tie is allowed to go either way), so every real chain with r large has a shadow here.
import sys
from fractions import Fraction as F
from itertools import product
H=F(1,2); lam=lambda x: abs(1-2*x)
def ks(b,x):   # may bracket b pass over x: set of answers
    a,c=min(b),max(b); return {0} if x<a or x>c else {1} if a<x<c else {0,1}
def sols(eqs): # eqs: list of (p_i, index of the lam it equals); solve |x_i-p_i|=lam(x_j)
    out=set()
    if len(eqs)==1:
        p=eqs[0][0]
        for s in (1,-1):
            # x-p = s(1-2x)
            d=1+2*s
            if d: out.add(((p+s)/F(d),))
    else:
        (p,i),(q,j)=eqs
        for s,t in product((1,-1),repeat=2):
            if i==0:
                x=(p+s)/F(1+2*s); y=(q+t)/F(1+2*t); out.add((x,y))
            else: # x-p=s(1-2y), y-q=t(1-2x):  x=p+s-2s y ; y=q+t-2t x
                d=1-4*s*t; x=(p+s-2*s*(q+t))/F(d); out.add((x,q+t-2*t*x))
    return {z for z in out if all(0<=u<=1 for u in z)}
def step(tips,B,mv):
    if len(mv)==1:
        for (x,) in sols([(tips[mv[0]],0)]):
            if all((abs(b[0]-b[1])>=lam(x) and 1 in ks(b,x)) or (abs(b[0]-b[1])<=lam(x) and 0 in ks(b,x)) for b in B): yield (x,)
    else:
        for sw in (0,1):
            for x,y in sols([(tips[mv[0]],sw),(tips[mv[1]],1-sw)]):
                D1,D2=sorted((lam(x),lam(y))); K=[{u+v for u in ks(b,x) for v in ks(b,y)} for b in B]; L=[abs(b[0]-b[1]) for b in B]; ok=True
                for i,l in enumerate(L):
                    g=(0 in K[i] and l<=D1) or (2 in K[i] and l>=D2) or (1 in K[i] and D1<=l<=D2) or any(j!=i and L[j]==l and ((0 in K[i] and 2 in K[j]) or (2 in K[i] and 0 in K[j])) and D1<=l<=D2 for j in range(len(L)))
                    ok&=g
                if ok: yield (x,y)
seen={}
def go(tips,B,n,path,first,cap):
    key=(tuple(tips),tuple(sorted(B)))
    if key in seen and seen[key]<=n: return
    seen[key]=n; lev.setdefault(n,set()).add(key)
    if n>=cap: return
    for mv in ((0,),(1,),(0,1)):
        for z in set(step(tips,B,mv)):
            t=list(tips); C=list(B)
            for i,x in zip(mv,z): C.append((t[i],x)); t[i]=x
            if first and all((i==0 and x==H) or (i==1 and x==1) for i,x in zip(mv,z)): continue   # stays near the zigzag: treated apart
            if n<3 and first: print('exit',tips,mv,[str(x) for x in z])
            go(t,C,n+len(mv),path+[mv],False,cap)
if __name__=='__main__':
    lev={}; cap=int(sys.argv[1])
    go([H,F(0)],[],0,[],True,cap); seen.clear(); go([H,F(1)],[(F(0),F(1))],0,[],True,cap)
    for n in sorted(lev): print(n,len(lev[n]))
