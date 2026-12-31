import random
def lemma3(adj,lost,col,z2,rng,stats=None):
    """adj: skeleton; returns centre, held{node:[leaves]}, pairs, y-case"""
    spec=[v for v in adj if len(adj[v])>1 or v==None]
    leaves=[v for v in adj if len(adj[v])==1 and v!=z2]; rng.shuffle(leaves)
    z=leaves.pop()
    inner=[v for v in adj if len(adj[v])>=2]
    leafy=[v for v in inner if lost.get(v,0)]; plain=[v for v in inner if not lost.get(v,0) and len(adj[v])>2]
    held={}
    for v in inner: held[v]=[leaves.pop() for _ in range(len(adj[v])-2)]
    assert not leaves
    own=lambda v:[l for l in held[v] if col[l]==col[v]]
    oth=lambda v:[l for l in held[v] if col[l]!=col[v]]
    pool=[l for v in leafy for l in held[v]]; pool.sort(key=lambda l:col[l])
    for v in leafy: n=len(adj[v])-2; held[v]=pool[:n]; pool=pool[n:]
    mixed=[v for v in leafy if own(v) and oth(v)]; assert len(mixed)<=1
    y=mixed[0] if mixed else None
    def swap(u,a,v,b): held[u].remove(a);held[v].remove(b);held[u].append(b);held[v].append(a)
    while True:
        odd=[v for v in plain if len(own(v))%2]
        cr=[(a,b) for a in odd for b in odd if col[a]!=col[b]]
        if cr: a,b=cr[0]; swap(a,own(a)[0],b,own(b)[0]); continue
        m=[(a,b) for a in odd for b in odd if a!=b and col[a]==col[b] and oth(a)]
        if m: a,b=m[0]; swap(a,oth(a)[0],b,own(b)[0]); continue
        break
    assert len({col[v] for v in odd})<=1
    pairs=[]; od=list(odd); case=[]
    while len(od)>1:
        a,b=od.pop(),od.pop(); assert not oth(a) and not oth(b); pairs.append((a,b))
    isbad=lambda:y is not None and len(own(y))%2 and oth(y)
    if not od: centre=z
    else:
        v=od[0]
        def take(l):
            nonlocal z
            held[v].remove(l); held[v].append(z); z=l
        if col[z]!=col[v]: take(own(v)[0]); centre=z
        elif oth(v): take(oth(v)[0]); centre=z
        elif isbad():
            case.append('alpha'); l=[l for l in held[y] if col[l]!=col[v]][0]; swap(y,l,v,own(v)[0]); centre=z
        else: case.append('beta'); held[v].append(z); centre=v
    if isbad():
        case.append('last'); assert len(adj[centre])==1
        l=[l for l in held[y] if col[l]!=col[centre]][0]; held[y].remove(l); held[y].append(centre); centre=l
    paired={x for p in pairs for x in p}
    # final statement
    used=[l for v in held for l in held[v]]+([centre] if len(adj[centre])==1 else [])
    assert sorted(used)==sorted(x for x in adj if len(adj[x])==1 and x!=z2)
    for v in inner:
        d=len(adj[v]); n=len(held[v]); assert n==(d-1 if v==centre else d-2)
        if v==centre: assert not oth(v) and n%2==0 and not lost.get(v)
        elif v in paired: assert not oth(v) and len(own(v))%2 and not lost.get(v)
        elif lost.get(v): assert len(own(v))%2==0 or not oth(v)
        else: assert len(own(v))%2==0
    for a,b in pairs: assert col[a]==col[b]
    return centre,held,pairs,case
def rand_tree(nl,rng):
    adj={0:[1],1:[0]}; n=2
    while sum(len(a)==1 for a in adj.values())<nl:
        r=rng.random()
        inner=[v for v in adj if len(adj[v])>1]
        if inner and r<0.45: v=rng.choice(inner); adj[v].append(n); adj[n]=[v]; n+=1
        else:
            v=rng.choice([v for v in adj if len(adj[v])==1]); 
            for _ in range(2): adj[v].append(n); adj[n]=[v]; n+=1
        if rng.random()<0.5:  # degree-2 node
            a=rng.choice(list(adj)); b=rng.choice(adj[a]); adj[a][adj[a].index(b)]=n; adj[b][adj[b].index(a)]=n; adj[n]=[a,b]; n+=1
    return adj
if __name__=='__main__':
    rng=random.Random(1); cnt={}
    for it in range(200000):
        adj=rand_tree(rng.randint(3,10),rng)
        ends=[v for v in adj if len(adj[v])==1]
        col={v:rng.randint(0,1) for v in adj}
        br=rng.choice(ends)
        lost={v:1 for v in adj if (len(adj[v])==2) or (len(adj[v])>2 and rng.random()<rng.choice([0,.5,1]))}
        lost[br]=1
        z2=br
        c,h,p,case=lemma3(adj,lost,col,z2,rng)
        for x in case: cnt[x]=cnt.get(x,0)+1
    print('200000 shapes ok',cnt)
