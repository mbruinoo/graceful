"""Exhaust small lobsters whose spine nodes ALL carry an arm.  small.py NMAX LIMIT PART PARTS
For each word (up to reversal): is it inside Theorem 2 + left-over end node (gap kept iff left-over has 0/1 arm)?  Build it with build.py if so.
Independently, ask exact.cpp for ANY labelling with a gap under every arc (mode F).  Report words where none exists."""
import sys
from collections import Counter,defaultdict
from build import *
from ex import run
N,LIM,PA,PP=map(int,sys.argv[1:5])
from small_words import words
def pair(x,y):return len(x[1])==len(y[1]) and thm2(x[1],y[1],x[0],y[0])
def built(w):
    """cut into Theorem 2 pairs, one left-over node at the far end allowed"""
    for v in (w,w[::-1]):
        R=[];ok=True
        for i in range(0,len(v)-1,2):
            r=pair(v[i],v[i+1])
            if not r:ok=False;break
            R.append(r)
        if not ok:continue
        if len(v)%2==0:return check(v,assemble(R)),True
        K,a=v[-1];p=endpiece(K,a) if len(a)<2 or K>=5*len(a)-4 else None
        if p:return check(v,assemble(R,p),throat=len(a)<2),len(a)<2
    return None
tot=0
for n in range(3,N+1):
    if n%PP!=PA:continue
    W=[]
    for s in range(1,n//3+1):W+=[w for w in words(n,s) if w<=w[::-1]]
    b=[built(w) for w in W];assert not any(x and not x[0] for x in b),'BUILD WRONG'
    o=run([('F',w) for w in W],LIM,1)
    C=Counter((('inside, gap' if x[1] else 'inside, no gap claimed') if x else 'outside',y) for x,y in zip(b,o));print(n,len(W),dict(C),flush=True)
    bad=[(x,w) for x,w,y in zip(b,W,o) if y=='0'];
    for t in range(1,9):
        z=[w for x,w in bad if len(w)==t]
        if z:print('   no gap labelling at all, spine',t,':',len(z),z[:6])
        z=[w for x,w in bad if len(w)==t and x and x[1]];assert not z,z
