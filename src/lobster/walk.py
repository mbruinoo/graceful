# walk.py : rings for two or three spine nodes in a row, first and last with at least one arm, by closed walks. The argument is in WRITEUP.md.
# lengths are counted from P, the length of the edge x1x2: position 0 = that edge, position i > 0 = the leaf of x1 that lies i beyond x2, position -j < 0 = the near leaf of x2 that lies j from x1.
import random,itertools
from math import gcd
from functools import reduce,lru_cache
def cycles(A,B,C,f,h,c,R):
    """moves: up f[i] (A[i] times, from below 0), down h[i] (B[i] times, from above 0), down c[i] (C[i] times, from below 0). Returns {position: (kind, arm)} with all positions different and
    the set of landing places equal to the set of positions left; or None"""
    g=reduce(gcd,A+B+C);use={0}|set(f)|{-x for x in h};own={};lo=min(h) if h else max(c)
    for _ in range(g):
        for x0 in R.sample(range(-lo,0),lo):
            up=[i for i,a in enumerate(A) for _ in range(a//g)];dn=[i for i,a in enumerate(B) for _ in range(a//g)];cc=[i for i,a in enumerate(C) for _ in range(a//g)]
            R.shuffle(up);R.shuffle(dn);R.shuffle(cc);x=x0;new={};ok=True
            while up or dn or cc:
                if x in use or x in own or x in new:ok=False;break
                if x<0 and cc and (not up or R.random()<.5 or (x0==x)):i=cc.pop();new[x]=('c',i);x-=c[i]
                elif x<0 and up:i=up.pop();new[x]=('a',i);x+=f[i]
                elif x>0 and dn:i=dn.pop();new[x]=('b',i);x-=h[i]
                else:ok=False;break
            if ok and x==x0:own.update(new);break
        else:return None
    return own
def need(A,B,C,f,h,c,own):
    """(near leaves of x2 or arms needed: slots 1..p), (beyond x2: 1..q), (below x2: c0) -> least K1, K2, K3"""
    p=max([-x for x in own if x<0]+list(h)+[0]);q=max([x for x in own if x>0]+list(f)+[0]);r=max(list(c)+[0])
    return q-len(A)-sum(B),p-len(B)-sum(A)-sum(C),(r-len(C)) if C else 0
@lru_cache(None)
def table(A,B,C,tries=60,seed=1,mx=None):
    """best (f,h,c,own,least K) found; the ring exists for all larger leaf numbers. Deterministic for a given seed"""
    R=random.Random(seed);best=None;S=sum(A)+sum(B)+sum(C);lim=2
    for t in range(200000):
        if t%60==0:lim+=1
        if best and t>=tries:break
        f=R.sample(range(1,lim+len(A)+1),len(A));h=R.sample(range(1,lim+len(B)+1),len(B));c=R.sample(range(1,lim+len(C)+1),len(C))
        d=sum(a*b for a,b in zip(A,f))-sum(a*b for a,b in zip(B,h))-sum(a*b for a,b in zip(C,c))
        if d:  # mend with one of the numbers
            w=R.randrange(len(A));
            if d%A[w]:continue
            f[w]-=d//A[w]
            if f[w]<=0 or len(set(f))<len(f):continue
        own=cycles(A,B,C,f,h,c,R)
        if own is None:continue
        k=need(A,B,C,f,h,c,own);k=tuple(max(0,x) for x in k);s=(max(k),sum(k))
        if best is None or s<best[0]:best=(s,f,h,c,own,k)
    return best
def ring(sp):
    """sp = [(K1,A),(K2,B)] or [(K1,A),(K2,B),(K3,C)], A and the last arm list not empty. Returns (near, far) as lists of (name, parent), or None if the leaf numbers are too small for the table"""
    three=len(sp)==3;K=[k for k,_ in sp];A,B=tuple(sp[0][1]),tuple(sp[1][1]);C=tuple(sp[2][1]) if three else ()
    t=table(A,B,C)
    if t is None or any(a<b for a,b in zip(K,t[5])):return None
    _,f,h,c,own,_=t
    p=K[1]+len(B)+sum(A)+sum(C);q=K[0]+len(A)+sum(B)
    near=[('x1',None)];far=[('x2','x1')]
    for j in range(1,p+1):
        if j in h:near.append(('y2.%d'%h.index(j),'x2'))
        elif -j in own:o,i=own[-j];near.append(('l%d.%d'%(1 if o=='a' else 3,i),'y%d.%d'%(1 if o=='a' else 3,i)))
        else:near.append(('k2','x2'))
    for j in range(1,q+1):
        if j in f:far.append(('y1.%d'%f.index(j),'x1'))
        elif j in own:far.append(('l2.%d'%own[j][1],'y2.%d'%own[j][1]))
        else:far.append(('k1','x1'))
    if three:
        r=K[2]+len(C);near.append(('x3','x2'));far=[('y3.%d'%c.index(j),'x3') if j in c else ('k3','x3') for j in range(r,0,-1)]+far
    return near,far
