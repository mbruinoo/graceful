#!/usr/bin/env python3
"""Fresh reader, Theorem M, section 3.3: the numbers and places of route B, without a tree.
Start of shape (X, Y0) with a high spare (right j0), a node y at f, or a low spare (left a); ordinary sites on
X + multiples of 30L, some with a prepaid place a+j; feeders change twice. Every choice is made as on the page.
Checked at the end: each place 0..S-1 once; no number twice; the two ends filled; every interval of numbers."""
import random,bisect,sys
def run(rng,kind):
    L=32; LL=30*L; X=rng.randint(0,3); Y0=rng.randint(1,5) if X else rng.randint(0,1)
    if kind=='low': X=rng.randint(1,3); Y0=rng.randint(1,3)
    S=900000; Y=S-X; m=300000
    feeders=[0,LL*rng.randint(1,1),LL*2]
    left={i:'start' for i in range(X+1)}; right={}
    place=[0]*(S+5000)
    def pay(h): place[h]+=1
    for h in range(X+Y0): pay(h)
    for j in range(Y0): right[j]='start'
    v=[None]; v1=rng.randrange(L,L+L//4); v.append(v1)
    own=set()
    if kind=='high': j0=rng.randint(0,max(0,Y0-1)); v0=j0; x1=v1+X-j0
    elif kind=='y': v0=j0=rng.choice((Y0,Y0+1)); x1=v1+X-j0
    if kind!='low': v[0]=v0; left[x1]='start'; 
    else:
        a=rng.randrange(X); right[v1+X-a]='start'; x1=None
    sites={}; pre=set()
    for k in range(1,60):
        if k in (1,2) or rng.random()<.5:
            sites[X+k*LL]=1; left[X+k*LL]='site'
            if rng.random()<.6:
                j=rng.choice([rng.randint(0,4),v1+X-(a if kind=='low' else 0)]); pre.add(X+k*LL+j)
    sl=sorted(sites); assert all(f==0 or X+f in sites for f in feeders)
    for h in pre: pay(h)
    for s in sl:
        if s>X: left[s]='site'
    kept=[]  # (right number of centre), offers
    jn=[]; xs=[x1] if x1 else []
    i=1; y=Y0; cur=0; fill=0; fresh=0; low1=False; stat=[0,0]
    def putleft(z,w):
        assert z not in left,(z,w,left.get(z)); left[z]=w
    def jump(h,y):
        lo=0
        for q,c in enumerate(kept):
            if c>y/2: break
            z=h-c
            if z in left: continue
            k=bisect.bisect(jn,z)
            if (k and z-jn[k-1]<L) or (k<len(jn) and jn[k]-z<L): continue
            kept.pop(q); putleft(z,'jump'); bisect.insort(jn,z); pay(h); stat[0]+=1; return
        raise AssertionError('no offer')
    while y<Y:
        r=min(y//m,2)
        if r!=cur:
            po,pn=X+feeders[cur],X+feeders[r]; cur=r
            for h in range(y+po,y+pn):
                if h<S and h not in pre: jump(h,y)
        p=X+feeders[cur]; h=y+p
        if kind=='y' and y==j0 and y not in right: right[y]='start'; pay(h); y+=1; continue   # y is a neighbour of f
        if y in right:                       # low spare: u1 stands here, first centre pays
            assert kind=='low' and y==v1+X-a and h not in pre
            putleft(2*X-a,'spare'); assert v1+2*X-a==h; pay(h); kept.remove(v1); y+=1; continue
        if i>=2 and y==L*i:
            js=(3*i)//4; near=[x for x in xs[-12:]]
            P=lambda z:X+feeders[min(z//m,2)]
            win=range(L*i,L*i+L//4)
            if any(z+P(z)>=S or z>Y-1 for z in win): i=10**9          # page: no fresh slot here or later
            else:
                c=[z for z in win if z+P(z) not in pre and z+P(z)-v[js] not in left]
                assert c,'no fresh slot'
                v.append(rng.choice(c))
        if i<len(v) and v[i]==y:
            right[y]='centre'
            if i==1 and kind=='low': pay(v1+X)           # u1 on right v1+X-a beside left a
            elif i==1: pay(v[0]+x1)
            else: z=h-v[(3*i)//4]; putleft(z,'x'); xs.append(z); pay(h); stat[1]+=1
            if i%3: kept.append(y)
            i+=1; y+=1; continue
        right[y]='fed'
        if h<S and h not in pre: pay(h)
        else: fill+=1
        y+=1
    assert all(c==1 for c in place[:S]),[(h,c) for h,c in enumerate(place[:S]) if c!=1][:5]
    assert not any(place[S:]); assert all(k in right for k in range(Y)); assert all(k in left for k in range(X))
    z=sorted(k-X for k in left if k>=X); worst=max(c-5*(z[u+c-1]-z[u]+1)/L for c in (4,8,12,16,40,200,len(z)//2) for u in range(0,len(z)-c+1,7))
    assert worst<=12
    return X,Y0,len(pre),stat[0],stat[1],fill,round(worst,1)
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 3)
for kind in ('high','y','low'):
    for k in range(10):
        r=run(rng,kind)
        if k<2: print(kind,'X=%d Y0=%d prepaid %d jumps paid %d fresh %d fillers %d worst interval count minus 5r/L %s'%r,flush=True)
    print(kind,'10 runs pass',flush=True)
