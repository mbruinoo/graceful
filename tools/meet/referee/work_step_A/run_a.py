# 2a: build I as the text says, check size n/(40k) and disjoint closed neighbourhoods
import random
from trees import *
def build(n,E,k,rng,order):
    A=adj(n,E); s=colour(n,E); leaves=[v for v in range(n) if len(A[v])==1]
    if len(leaves)>=n/8:
        one={}
        for l in leaves: one[A[l][0]]=l
        C=list(one.values()); d=1
    else:
        C2=[v for v in range(n) if len(A[v])==2 and all(len(A[a])==2 for a in A[v])]
        assert len(C2)>=n/4,('few deg2',n,len(C2))
        if order=='rand': rng.shuffle(C2)
        out=set();C=[];d=2
        for v in C2:
            if v in out: continue
            C.append(v)
            ball={v}|set(A[v])|{b for a in A[v] for b in A[a]}
            assert len(ball&set(C2))<=5; out|=ball
    I=max(([u for u in C if s[u]==c] for c in (1,-1)),key=len)
    used=set()
    for u in I:
        cl=set(A[u])|{u}; assert not cl&used and len(A[u])==d; used|=cl
    assert len(I)>=n/(40*k),(n,len(I),k)
    return len(I)*40*k/n
rng=random.Random(3); worst=9e9; t=0
def go(n,E):
    global worst,t
    k=max(2,maxleaf(n,E)+1)
    if n<3: return
    for o in ('asc','rand'): worst=min(worst,build(n,E,k,rng,o)); t+=1
for n,T in all_trees(13):
    for E in T: go(n,E)
for _ in range(3000): n=rng.randrange(3,400); go(n,rand_tree(n,rng))
for _ in range(400):
    b=rng.randrange(3,30); n,E=subdivide(*(lambda m:(m,rand_tree(m,rng)))(b),rng.randrange(1,30)); go(n,E)
for legs in range(3,30):
    for l in (1,2,7,15,16,17,30): go(*spider(legs,l))
for l in range(1,6): go(*caterpillar(100,l))
for n in (3,4,5,7,100,1001): go(n,path(n))
go(*regular(6,2,3)); go(*star_of_stars(30,29))
print('2a:',t,'runs, all pass; smallest |I| / (n/40k) =',round(worst,2))
