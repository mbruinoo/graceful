#!/usr/bin/env python3
"""Fresh reader, Theorem M, section 6 row 7: one draw for each class of blocks.
Listed sites of three sorts: ordinary (length y-c), low start site (length y+a), high start site (length M+a-y).
Checked from the definitions: no number and no length lies in two available pairs; each pair is available as often
as asked; the share of pairs dropped; the number of blocks in a class. Control: one draw for each block."""
import random
rng=random.Random(11)
def cls(y,C0,X,w):
    if X is None: t=abs(2*y-C0)                       # line, reflection only (routes A, B)
    else:
        t=(2*y-C0)%(2*X); t=min(t,2*X-t)              # circle of length X with the reflection (route C)
    return t//(2*w)
def run(route,cap,plain=False,draws=60):
    M=rng.randint(6000,9000); ell=8
    if route=='C': X=rng.randint(M//9,M//5); Y=X+rng.randint(-5,40)
    else: X=rng.randint(0,3); Y=rng.randint(M//9,M//5)
    C0=M+Y; W0=cap
    sites=[('o',c) for c in rng.sample(range(0,14),3)]
    if route=='C': sites+=[('l',X-i) for i in rng.sample(range(min(X,13)),2)]
    else: sites+=[('l',rng.randint(1,3))] if X else []
    sites+=[('h',Y-j) for j in rng.sample(range(13),2)]
    f={'o':lambda y,c:y-c,'l':lambda y,a:y+a,'h':lambda y,a:M+a-y}
    K=lambda y:(y//W0) if plain else cls(y,C0,X if route=='C' else None,W0)
    pairs=[];drop=tot=0
    for i,(s,a) in enumerate(sites):
        for y in range(M+1):
            l=f[s](y,a)
            if 1<=l<=M:
                tot+=1
                if K(y)!=K(l) and not plain: drop+=1
                else: pairs.append((i,y,l))
    n=len(sites); cnt=clash=0
    for _ in range(draws):
        u={}; N=set(); Ls=set()
        for i,y,l in pairs:
            k=K(y); 
            if k not in u: u[k]=rng.random()
            if i/n<=u[k]<i/n+.8/n:
                cnt+=1
                if y in N or l in Ls: clash+=1
                N.add(y); Ls.add(l)
    size={}; last=None                                # blocks of a class = runs of numbers in a row
    for y in range(M+1):
        k=K(y)
        if k!=last: size[k]=size.get(k,0)+1; last=k
    return drop/tot, clash, cnt/draws/len(pairs)*n/.8, max(size.values()), 2*(M/X+2) if route=='C' else 2
for route in 'CB':
    for cap in (100,400):
        r=[run(route,cap) for _ in range(8)]
        print('route',route,'width',cap,'| dropped at most %.3f (bound 2*13/width = %.3f)'%(max(x[0] for x in r),26/cap),'| clashes',sum(x[1] for x in r),
              '| available/asked %.2f'%(sum(x[2] for x in r)/8),'| blocks in a class: at most %d, bound %.1f'%max((x[3],x[4]) for x in r))
        assert all(x[1]==0 and x[3]<=x[4] for x in r)
print('control, one draw for each block: clashes',run('C',400,True,20)[1])
