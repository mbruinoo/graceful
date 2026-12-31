# referee: graceful numbering of the spider; stacking lemma on random joins
import random
for k in range(1,3001):
    L=[2*k-2*i+2 for i in range(1,k+1)]+[abs(2*k-4*i+3) for i in range(1,k+1)]
    nums=[0]+[2*k-2*i+2 for i in range(1,k+1)]+[2*i-1 for i in range(1,k+1)]
    assert sorted(L)==list(range(1,2*k+1)) and sorted(nums)==list(range(2*k+1))
print("graceful ok k<=3000")
def tree(n):
    par=[None]+[random.randrange(i) for i in range(1,n)]; col=[0]*n
    for i in range(1,n): col[i]=col[par[i]]^1
    s=random.randrange(2); col=[c^s for c in col]
    lows=[i for i in range(n) if col[i]==0]; highs=[i for i in range(n) if col[i]==1]
    random.shuffle(lows); random.shuffle(highs); z={v:j for j,v in enumerate(lows+highs)}
    return [(par[i],i) for i in range(1,n)],col,z,len(lows)
def err(E,z,n): return [sum(abs(z[a]-z[b])>t for a,b in E)-(n-1-t) for t in range(n)]
for it in range(20000):
    p,q=random.randint(1,12),random.randint(1,12)
    EA,cA,zA,l=tree(p); EB,cB,zB,lb=tree(q); eA=err(EA,zA,p); eB=err(EB,zB,q)
    u=random.randrange(p); v=random.randrange(q)
    low_u = zA[u]<l; low_v=zB[v]<lb
    if low_u==low_v:  # complement B
        zB={x:q-1-y for x,y in zB.items()}; lowB=q-lb
    else: lowB=lb
    z={('A',x):(y if y<l else y+q) for x,y in zA.items()}; z.update({('B',x):y+l for x,y in zB.items()})
    E=[(('A',a),('A',b)) for a,b in EA]+[(('B',a),('B',b)) for a,b in EB]+[(('A',u),('B',v))]
    n=p+q; assert sorted(z.values())==list(range(n))
    # low/high
    c={('A',x):int(zA[x]>=l) for x in range(p)}; c.update({('B',x):int(zB[x]>=lowB) for x in range(q)})
    assert all(c[a]!=c[b] for a,b in E)
    assert max(z[x] for x in z if not c[x])<min([z[x] for x in z if c[x]]+[n])
    e=err(E,z,n)
    for t in range(n):
        if t>=q: assert 0<=e[t]-(eA[t-q] if t-q<p else 0)<=1
        else: assert -1<=e[t]-eB[t]<=0
print("stacking ok")
