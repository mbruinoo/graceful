"""Lemma 3 of pendant_B.md, as in its proof.  Returns the plan and which cases were used."""
def handout(side,deg,leafy,z2,z=None,fixed=False,order=None):
    """side, deg: dicts (deg = neighbours in T'); leafy: set of nodes that lost leaves"""
    lv=[x for x in (order or side) if deg[x]==1 and x!=z2];inner=[x for x in side if deg[x]>1]
    z=z if z is not None else lv[0];rest=[x for x in lv if x!=z];g={};case=set()
    for v in inner: g[v]=[rest.pop() for _ in range(deg[v]-2)]
    assert not rest
    own=lambda v:[x for x in g[v] if side[x]==side[v]]
    oth=lambda v:[x for x in g[v] if side[x]!=side[v]]
    odd=lambda v:len(own(v))%2==1
    def swap(u,x,v,y): g[u].remove(x);g[v].remove(y);g[u].append(y);g[v].append(x)
    A=[v for v in inner if v in leafy];B=[v for v in inner if v not in leafy];centre=z;pairs=[]
    if not fixed:
        pool=sorted((x for v in A for x in g[v]),key=lambda x:side[x])
        for v in A: n=len(g[v]);g[v]=pool[:n];pool=pool[n:]
        Y=[v for v in A if own(v) and oth(v)];assert len(Y)<=1
        while 1:
            O=[v for v in B if odd(v)];hit=None
            for u in O:
                for v in O:
                    if u!=v and side[u]!=side[v]: hit=(u,own(u)[0],v,own(v)[0]);case.add('i')
                    elif u!=v and oth(u): hit=(u,oth(u)[0],v,own(v)[0]);case.add('ii')
                    if hit: break
                if hit: break
            if not hit: break
            swap(*hit)
        while len(O)>1: pairs.append((O.pop(),O.pop()));case.add('pair')
        if O:
            v=O[0]
            def zswap(v,x):
                nonlocal centre;g[v].remove(x);g[v].append(centre);centre=x
            bad=[y for y in Y if odd(y)]
            if side[centre]!=side[v]: zswap(v,own(v)[0]);case.add('z')
            elif oth(v): zswap(v,oth(v)[0]);case.add('z')
            elif bad: y=bad[0];swap(y,[x for x in g[y] if side[x]!=side[v]][0],v,own(v)[0]);case.add('alpha')
            else: g[v].append(centre);centre=v;case.add('beta')
        for y in Y:
            if odd(y) and oth(y):
                assert deg[centre]==1;x=[x for x in g[y] if side[x]!=side[centre]][0]
                g[y].remove(x);g[y].append(centre);centre=x;case.add('last')
    P=[v for p in pairs for v in p]
    # the statement
    assert sorted(x for v in g for x in g[v])==sorted(set(lv)-{centre})
    for v in inner:
        assert len(g[v])==deg[v]-2+(v==centre)
        if v==centre: assert v in B and not oth(v) and not odd(v)
        elif v in P: assert v in B and odd(v) and not oth(v)
        elif v in B: assert not odd(v)
        else: assert not odd(v) or not oth(v)
    assert all(side[a]==side[b] for a,b in pairs)
    return dict(z2=z2,centre=centre,given=g,rows=pairs+[(v,) for v in inner if v!=centre and v not in P]),case
if __name__=='__main__':
    import random
    from collections import Counter
    r=random.Random(5);n=Counter()
    for _ in range(100000):
        d=[r.choice((2,3,3,4,5,6)) for _ in range(r.randint(1,6))]
        if max(d)<3: d[0]=3
        L=2+sum(x-2 for x in d);deg={**{f'v{i}':x for i,x in enumerate(d)},**{f'l{i}':1 for i in range(L)}}
        p=r.choice((.5,.9,.1));side={x:int(r.random()<p) for x in deg};leafy={x for x in deg if deg[x]==2 or deg[x]>2 and r.random()<.5}
        n.update(handout(side,deg,leafy,'l0')[1])
    print('Lemma 3: 100000 random cases right;',dict(sorted(n.items())))
