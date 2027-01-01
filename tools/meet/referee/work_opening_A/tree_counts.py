"""Counts of sections 3 and 4 on random trees with hubs: Count 1 (nodes and edges), forced nodes (fewer than feeders,
exactly two earlier neighbours, never in a component with a good node when not busy), labels at most (5i-3) steps,
p_r <= 10(r-1) steps (feeders first) and <= 20(r-1) when other sites are inserted in between, and the path-of-5 count."""
import random
def tree(n,rng):
    mode=rng.randrange(3); w=[]; E=[]; pool=[0]
    for v in range(1,n):
        if mode==0: u=rng.randrange(v)
        elif mode==1: u=rng.choice(pool)
        else: u=rng.choice(pool) if rng.random()<.6 else max(0,v-rng.randrange(1,4))
        E.append((u,v)); pool+= [u,v]
    return E
stats=dict(trees=0,forced=0,maxlab=0.,maxp=0.,maxp2=0.,w1=0,noW=0)
for seed in range(6000):
    rng=random.Random(seed); n=rng.randrange(20,160); E=tree(n,rng); adj=[set() for _ in range(n)]
    for a,b in E: adj[a].add(b); adj[b].add(a)
    g=rng.choice([3,4,5,6]); B={v for v in range(n) if len(adj[v])>g}
    if not B: continue
    stats['trees']+=1
    comp={}; 
    for v in range(n):
        if v in B or v in comp: continue
        st=[v]; comp[v]=v
        while st:
            u=st.pop()
            for w in adj[u]-B:
                if w not in comp: comp[w]=v; st.append(w)
    ac={}
    for v in comp: ac[comp[v]]=ac.get(comp[v],0)+len(adj[v]&B)
    T={v for v in comp if adj[v]&B}; good={v for v in T if ac[comp[v]]==1}
    assert len(T-good)<=2*len(B)
    assert sum(len(adj[v]&B) for v in T-good)<=2*len(B)
    for mixed in (0,1):
        Bl=list(B); rng.shuffle(Bl); k=rng.randrange(1,len(Bl)+1); F=Bl[:k]
        seq=F[:]
        if mixed:
            oth=sorted(B,key=lambda v:-len(adj[v])); seq=[x for i in range(len(oth)) for x in ([F[i]] if i<k else [])+[oth[i]]]
        lab={}; used=set(); forced=set(); delib=0
        def put(v):
            nb=[w for w in adj[v] if w in lab]; i=len(lab); s=0
            while True:
                d=[abs(s-lab[w]) for w in nb]
                if s not in lab.values() and 0 not in d and len(set(d))==len(d) and not used&set(d): break
                s+=1
            assert i==0 or s<=5*i-3; 
            if i: stats['maxlab']=max(stats['maxlab'],s/i)
            used.update(d); lab[v]=s; return len(nb)
        for v in seq:
            if v in lab: continue
            assert put(v)<=1; delib+=1
            while True:
                z=next((z for z in range(n) if z not in lab and sum(w in lab for w in adj[z])>=2),None)
                if z is None: break
                assert put(z)==2; forced.add(z); stats['forced']+=1
                if z not in B: assert not any(c in good and comp[c]==comp[z] for c in comp)
        assert len(forced)<delib or not forced
        P=sorted(lab[f] for f in F)
        for r in range(2,k+1):
            q=P[r-1]/(r-1); key='maxp2' if mixed else 'maxp'; stats[key]=max(stats[key],q)
            assert q<=(20 if mixed else 10)
        assert P[0]==0
    # path of 5: W1 inside W0 with no node having two neighbours in W1  =>  |W1| <= 2|W - W1|
    Wn={v for v in comp if v not in T and len(adj[v])>1}; W0={v for v in Wn if not adj[v]&T}
    W1=set(); c=list(W0); rng.shuffle(c)
    for v in c:
        if all(len(adj[u]&W1)==0 for u in adj[v]): W1.add(v)
    assert len(W1)<=2*len(Wn-W1); stats['w1']=max(stats['w1'],len(W1)/max(1,len(Wn-W1)))
print(stats)
