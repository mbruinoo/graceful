"""Section 7 on random trees: balls, missed pieces, D, and the order of the finish, counting placed neighbours at each step.
Two readings of "windows next to a ball are left out": they stay ordinary nodes, or they are dropped one by one."""
import random
def tree(rng,n):
    kind=rng.randrange(4); adj=[[] for _ in range(n)]
    for v in range(1,n):
        u=rng.randrange(v) if kind==0 else rng.randrange(max(0,v-6),v) if kind==1 else (v-1)//3 if kind==2 else (int(rng.random()**3*v))
        adj[u].append(v);adj[v].append(u)
    return adj
def run(rng,omit_mode):
    n=rng.randrange(60,500); adj=tree(rng,n); far=3
    def ball(c,r):
        d={c:0};q=[c]
        for v in q:
            if d[v]<r:
                for w in adj[v]:
                    if w not in d: d[w]=d[v]+1;q.append(w)
        return d
    centres=[];own={}
    order=list(range(n));rng.shuffle(order)
    for c in order:
        if len(adj[c])<2: continue
        if any(x in own for x in ball(c,3)): continue      # balls disjoint, no edge between, one node may touch two
        for x in ball(c,2): own[x]=len(centres)
        centres.append(c)
        if len(centres)>=n//12: break
    site=set(v for v in range(n) if v not in own and rng.random()<.04)
    while 1:                                                # closure; drop balls met by a site (the page discards them)
        new=[v for v in range(n) if v not in site and sum(w in site for w in adj[v])>=2]
        if not new: break
        site.update(new)
    badb={own[v] for v in site if v in own}|{own[w] for v in site if len(adj[v])<99 for w in adj[v] if w in own}
    own={x:b for x,b in own.items() if b not in badb}; centres=[c for i,c in enumerate(centres) if i not in badb]
    placed=set(site)
    for c in centres: placed.add(c); placed.update(rng.sample(adj[c],rng.randrange(0,3)))
    # pieces of the rest
    rest=[v for v in range(n) if v not in site and v not in own]; comp={};K=0
    for v in rest:
        if v in comp: continue
        comp[v]=K;q=[v]
        for a in q:
            for b in adj[a]:
                if b not in site and b not in own and b not in comp: comp[b]=K;q.append(b)
        K+=1
    missc={k for k in range(K) if rng.random()<.5}
    missed={v for v in rest if comp[v] in missc}
    windows={v for v in rest if any(w in own for w in adj[v]) and rng.random()<.3} if omit_mode else set()
    placed|={v for v in rest if v not in missed and v not in windows}
    def closure(pool):
        D=set()
        while 1:
            new=[v for v in pool if v not in D and sum((w in D) or (w in own) for w in adj[v])>=2]
            if not new: return D
            D.update(new)
    pool=missed
    D=closure(pool); nb=len(centres); assert not D or len(D)<nb
    worst=[0,0,0]
    def grow(S,slot):
        S=set(S); 
        while S:
            r=next(iter(S)); q=[r]; S.discard(r)
            for v in q:
                worst[slot]=max(worst[slot],sum(w in placed for w in adj[v])); placed.add(v)
                for w in adj[v]:
                    if w in S: S.discard(w); q.append(w)
    grow(D,0); grow([v for v in own if v not in placed],1)
    left=missed-D; assert all(sum((w in D) or (w in own) for w in adj[v])<=1 for v in left)
    grow(left,2); return worst,max(map(len,adj)),len(D),[sum(w in placed for w in adj[v]) for v in windows if v not in placed]
rng=random.Random(5)
for mode in (0,1):
    W=[0,0,0];nd=0;extra=0
    for _ in range(4000):
        w,_,d,e=run(rng,mode); W=[max(a,b) for a,b in zip(W,w)]; nd+=d>0; extra=max([extra]+e)
    print('window nodes next to balls', 'dropped node by node' if mode else 'kept as ordinary nodes',': most placed neighbours seen by D',W[0],', ball nodes',W[1],', later missed nodes',W[2],'; runs with D nonempty',nd,'; dropped nodes, never given a step, would see',extra)
