import sys, random
# placement = frozenset of edges (lo,hi) on labels 0..m
def graceful(E):
    m=len(E)
    labs=set(); 
    for a,b in E: labs.add(a); labs.add(b)
    return labs==set(range(m+1)) and sorted(b-a for a,b in E)==list(range(1,m+1))
def deg(E):
    d={}
    for a,b in E:
        d[a]=d.get(a,0)+1; d[b]=d.get(b,0)+1
    return d
def comp(E):
    m=len(E); return frozenset((m-b,m-a) for a,b in E)
def path_edges(seq):
    return frozenset(tuple(sorted((seq[i],seq[i+1]))) for i in range(len(seq)-1))
def Z(m): return [j//2 if j%2==0 else m-(j-1)//2 for j in range(m+1)]
def is_D(P,Pp):
    """independent check from the definition: exists g1<=g2 with P->Pp a D move"""
    m=len(P)
    if len(Pp)!=m+2 or not graceful(Pp) or not graceful(P): return False
    for g1 in range(m+2):
        for g2 in range(g1,m+2):
            f=lambda z: z+(z>=g1)+(z>=g2)
            X,Y=g1,g2+1
            old=frozenset((f(a),f(b)) for a,b in P)
            if not old<=Pp: continue
            rest=Pp-old
            if len(rest)!=2: continue
            ok=True; hung={X:0,Y:0}
            oldv={f(z) for z in range(m+1)}
            for a,b in rest:
                if a in hung and b in oldv: hung[a]+=1
                elif b in hung and a in oldv: hung[b]+=1
                else: ok=False
            if ok and hung[X]==1 and hung[Y]==1: return True
    return False
def peel(E,X,Y):
    d=deg(E)
    assert d[X]==1 and d[Y]==1 and (X,Y) not in E and X<Y
    return frozenset((a-(a>X)-(a>Y), b-(b>X)-(b>Y)) for a,b in E if a not in (X,Y) and b not in (X,Y))
def layer(Tedges,t,b):
    """T_b from formulas; T given as edge set on 0..t with v=t"""
    C=t+b+1; m=t+2*b+1
    E=set((x+b+1,y+b+1) for x,y in Tedges)
    B=[b-i//2 if i%2==0 else C+1+(i-1)//2 for i in range(b)]
    Cc=[i//2 if i%2==0 else m-(i-1)//2 for i in range(b+1)]
    for leg in (B,Cc):
        prev=C
        for x in leg:
            E.add(tuple(sorted((prev,x)))); prev=x
    return frozenset(E),B,Cc,C,m
def legs_of(E):
    d=deg(E); adj={}
    for a,b in E: adj.setdefault(a,[]).append(b); adj.setdefault(b,[]).append(a)
    hubs=[v for v in d if d[v]>=3]
    if not hubs:
        # path: find vertex... return None
        return None
    assert len(hubs)==1 and d[hubs[0]]==3
    out=[]
    for s in adj[hubs[0]]:
        prev=hubs[0];cur=s;n=1
        while len(adj[cur])==2:
            nx=[w for w in adj[cur] if w!=prev][0]; prev,cur=cur,nx; n+=1
        out.append(n)
    return sorted(out)
def tips(E):
    # independent tip choice: leaves X<Y per Lemma2 formulas computed by caller
    pass
def peel_layers(Tedges,t,b,checkD=True):
    """peel T_b down to T_0 by Lemma 2 tips; verify each step"""
    for k in range(b,0,-1):
        Ek,B,Cc,C,m=layer(Tedges,t,k)
        assert graceful(Ek)
        X=(k+1)//2; Y=C+(k+1)//2
        d=deg(Ek)
        assert d.get(X)==1 and d.get(Y)==1,(k,X,Y)
        # tip identification: the last vertices of legs
        assert {X,Y}=={B[-1],Cc[-1]}
        # crosswise hanging
        nb=lambda x:[a if b_==x else b_ for a,b_ in Ek if x in (a,b_)][0]
        if k%2==0: assert nb(X)==Y+1 and nb(Y)==X+1,(k,)
        else: assert nb(X)==Y-1 and nb(Y)==X-1,(k,)
        assert Y-X==C
        Pm=peel(Ek,X,Y)
        Exp=layer(Tedges,t,k-1)[0]
        assert Pm==Exp,("peel!=T_{k-1}",k)
        assert graceful(Pm)
        if checkD and True: assert is_D(Pm,Ek),("not D",k)
    return layer(Tedges,t,0)[0]
def chain_from_T0(T0,checkD=True):
    """peel ends of path T0 (a Z) repeatedly; return seed edges, number of moves"""
    E=T0; moves=0
    while len(E)>2:
        d=deg(E)
        leaves=sorted(v for v in d if d[v]==1)
        # path: two leaves are the ends
        assert len(leaves)==2 and max(d.values())==2
        X,Y=leaves
        assert (X,Y) not in E
        Pm=peel(E,X,Y)
        assert graceful(Pm)
        if checkD and True: assert is_D(Pm,E)
        E=Pm; moves+=1
    return E,moves
def test_spider(a,b,checkD=True):
    # T = path with a edges from v outwards a,0,a-1,1,...
    seq=[a-z for z in Z(a)]
    Te=path_edges(seq) if a>0 else frozenset()
    t=a
    assert graceful(Te) or a==0
    Eb=layer(Te,t,b)[0]
    assert graceful(Eb)
    if a>0: assert legs_of(Eb)==sorted([a,b,b+1]),(a,b,legs_of(Eb))
    else: assert legs_of(Eb) is None and len(Eb)==2*b+1
    # check explicit L formula leg A
    C=a+b+1
    A=[C-a+i//2 if i%2==0 else C-(i+1)//2 for i in range(a)]
    Eform=set(); 
    for leg in (A,):
        prev=C
        for x in leg: Eform.add(tuple(sorted((prev,x)))); prev=x
    assert Eform<=Eb
    T0=peel_layers(Te,t,b,checkD)
    # T0 must be Z(a+1) as placement
    assert T0==path_edges(Z(a+1)),("T0!=Z(a+1)",a,b)
    seed,moves=chain_from_T0(T0,checkD)
    assert moves==a//2,(a,moves)
    n=a+2*b+2
    if len(seed)==1: assert seed=={(0,1)} and n%2==0
    else:
        assert n%2==1
        s021=path_edges([0,2,1]); s201=path_edges([2,0,1])
        assert seed in (s021,s201)
        # complement iff a%4==3
        assert (seed==s201)==(a%4==3),(a,seed)
        if seed==s201:
            # complemented chain: every step still D (Lemma 6) -- verify by replay on complement
            E=comp(T0)
            # verify comp chain explicitly
            cur=T0
            while len(cur)>2:
                d=deg(cur); X,Y=sorted(v for v in d if d[v]==1)
                nxt=peel(cur,X,Y)
                if True: assert is_D(comp(nxt),comp(cur))
                cur=nxt
    return moves+b
if __name__=="__main__":
    N=int(sys.argv[1]); R=int(sys.argv[2])
    cnt=0
    for a in range(0,N+1):
        for b in range(1,N+1):
            test_spider(a,b,checkD=True); cnt+=1
    print("all a<=%d,b<=%d: %d spiders ok"%(N,N,cnt))
    random.seed(1)
    for _ in range(R):
        a=random.randint(0,150); b=random.randint(1,150)
        test_spider(a,b,checkD=False)
    print("random larger",R,"ok")
