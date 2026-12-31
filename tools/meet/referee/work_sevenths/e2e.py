import random,time,networkx as nx
from lib import *
from b3 import build
S_=S()
def yshape(G,nodes,att):   # is G[nodes] ~ Y, and is att its middle
    H=G.subgraph(nodes)
    d=sorted(x for _,x in H.degree())
    if len(nodes)!=7 or d!=[1,1,1,2,2,2,3]: return (False,False)
    c=max(H,key=H.degree)
    if any(H.degree(v)!=2 for v in H[c]): return (False,False)
    return (True,att==c)
def side(G,u,v):   # component of u without edge uv
    seen={u,v};st=[u]
    while st:
        x=st.pop()
        for w in G[x]:
            if w not in seen: seen.add(w);st.append(w)
    seen.discard(v);return seen
def colour(G,root):
    c={root:0}
    for u,v in nx.bfs_edges(G,root): c[v]=c[u]^1
    return c
def relabel(G): nl=list(G);ix={v:i for i,v in enumerate(nl)};return nl,ix,[(ix[u],ix[v]) for u,v in G.edges()]
def search(G,z=None,L=None):
    nl,ix,E=relabel(G)
    if len(nl)==1: return {nl[0]:0}
    ok,b,f=S_.solve(len(nl),E,c34(len(nl)) if L is None else L,-1 if z is None else ix[z])
    assert ok,("search",len(nl),E,b);return {v:f[ix[v]] for v in nl}
def chk(G,f,z=None):
    nl,ix,E=relabel(G);return size(len(nl),E,[f[v] for v in nl],None if z is None else ix[z])
def lowfirst(G,f,v):   # is v in the low colour
    c=colour(G,v); A=[f[x] for x in G if c[x]==0];B=[f[x] for x in G if c[x]==1]
    return not B or max(A)<min(B)
def join(G1,f1,G2,f2,u,w):
    a=colour(G1,u); A1=[x for x in G1 if not B_(a,x,G1,f1)]
    low=[x for x in G1 if a[x]==(0 if lowfirst(G1,f1,u) else 1)]
    n2=len(G2); a1=len(low)
    ulow=u in set(low)
    if lowfirst(G2,f2,w)==ulow: f2={x:n2-1-y for x,y in f2.items()}
    g={x:(y if y<a1 else y+n2) for x,y in f1.items()}
    g.update({x:y+a1 for x,y in f2.items()});return g
def B_(a,x,G,f): return False
def share(G1,f1,G2,f2,z):
    assert f1[z]==0 and f2[z]==0
    c=colour(G1,z); a1=sum(1 for x in G1 if c[x]==0); n1=len(G1)
    r={x:(a1-1-y if c[x]==0 else 2*a1+(n1-a1)-1-y) for x,y in f1.items()}
    g={x:(y if y<a1 else y+len(G2)-1) for x,y in r.items()}
    for x,y in f2.items():
        v=y+a1-1
        if x==z: assert g[x]==v
        g[x]=v
    return g
def star_at(G,z,nodes): return G.subgraph([z]+list(nodes)).copy()
stats={}
def solve(G):
    n=len(G); 
    if n<=14: return search(G,None,min(c34(n),n-1))
    big=[]
    for u,v in G.edges():
        X=side(G,u,v); Z=set(G)-X
        if len(X)>=4 and len(Z)>=4:
            yx=yshape(G,X,u)[0]; yz=yshape(G,Z,v)[0]
            if not yx and not yz:
                stats['join']=stats.get('join',0)+1
                G1,G2=G.subgraph(X).copy(),G.subgraph(Z).copy()
                return join(G1,solve(G1),G2,solve(G2),u,v)
            big.append((u,v,X,Z,yx,yz))
    if not big:
        z=[z for z in G if all(len(side(G,w,z))<=3 for w in G[z])]
        assert z,"no centre"; z=z[0]; copies=[];
    else:
        u,v,X,Z,yx,yz=big[0]; z=v if yx else u
        copies=None
    br=[(w,side(G,w,z)) for w in G[z]]
    cop=[(w,X) for w,X in br if len(X)==7 and yshape(G,X,w)==(True,True)]
    rest=[(w,X) for w,X in br if (w,X) not in cop]
    assert all(len(X)<=3 for w,X in rest),("case split fails",list(G.edges()))
    k=len(cop); kinds={'q':[],'r':[],'s':[],'t':[]}
    for w,X in rest:
        if len(X)==1: kinds['t']+=X
        elif len(X)==2: kinds['s']+=X
        else: kinds['q' if G.subgraph(X).degree(w)==2 else 'r']+=X
    q,r,s,t=(len(kinds['q'])//3,len(kinds['r'])//3,len(kinds['s'])//2,len(kinds['t']))
    sub=lambda key: star_at(G,z,kinds[key])
    def withleaves(H,f):   # end tree at z=0 plus leaves
        if not t: return H,f
        St=sub('t'); c=nx.compose(St,H)
        return c,share(St,{x:(0 if x==z else 1+kinds['t'].index(x)) for x in St},H,f,z)
    def qr():
        H=star_at(G,z,kinds['q']+kinds['r']); return H,search(H,z,alpha(q,r))
    def ss():
        H=sub('s'); return H,search(H,z,T(s))
    if k==0:
        stats['end']=stats.get('end',0)+1
        H1,f1=qr(); H2,f2=ss(); H2,f2=withleaves(H2,f2)
        g=share(H1,f1,H2,f2,z); return g if chk(G,g)>=c34(n) else search(G)
    def sec3(withs):
        H=star_at(G,z,[x for w,X in cop for x in X]+(kinds['s'] if withs else []))
        ns=s if withs else 0
        m,E,f=build(k,ns)
        T_=nx.Graph(E)
        iso=nx.isomorphism.GraphMatcher(T_,H,node_match=None)
        def rooted(T,root): 
            for v in T: T.nodes[v]['r']=(v==root)
            return T
        M=nx.isomorphism.GraphMatcher(rooted(T_,0),rooted(H,z),node_match=lambda a,b:a['r']==b['r'])
        assert M.is_isomorphic()
        a=ns+3*k+1
        g={M.mapping[i]:(a-1-f[i] if f[i]<a else a+m-1-f[i]) for i in range(m)}   # reverse both colours
        assert g[z]==0
        return H,g
    if q+r==0:
        stats['b']=stats.get('b',0)+1
        H2,f2=ss(); H2,f2=withleaves(H2,f2)
        if k in(2,4): H1=star_at(G,z,[x for w,X in cop for x in X]); f1=search(H1,z)
        else: H1,f1=sec3(False)
        g=share(H1,f1,H2,f2,z)
    else:
        def viac():
            H1,f1=sec3(True); H2,f2=qr(); H2,f2=withleaves(H2,f2); return share(H1,f1,H2,f2,z)
        if k>=10: stats['c']=stats.get('c',0)+1; g=viac()
        else:
            stats['d']=stats.get('d',0)+1
            g=viac()
            if chk(G,g)<c34(n):
                # join copies round the end tree
                H1,f1=qr();H2,f2=ss();H2,f2=withleaves(H2,f2); H=nx.compose(H1,H2); h=share(H1,f1,H2,f2,z)
                for w,X in cop:
                    C=G.subgraph(X).copy(); h=join(H,h,C,search(C,None,5),z,w); H=nx.compose(H,C); H.add_edge(z,w)
                g=h
                if chk(G,g)<c34(n):
                    stats['dlist']=stats.get('dlist',0)+1
                    H=G.subgraph(set(G)-set(kinds['t'])).copy(); g=search(H,z); H,g=withleaves(H,g)
    assert chk(G,g)>=c34(n),("short",k,q,r,s,t,chk(G,g),n)
    return g

def mkstar(k,q,r,s,t):
    n,E=endtree(k,q,r,s,t);G=nx.Graph(E);return G
def rtree(n):
    G=nx.Graph();G.add_node(0)
    for i in range(1,n): G.add_edge(i,random.randrange(i) if random.random()<.7 else max(0,i-1-random.randrange(min(i,3))))
    return G
def ychain(m):
    G=nx.Graph();G.add_node(0);N=1
    while N<m:
        at=random.randrange(N)
        Y=nx.Graph(endtree(0,0,0,3,0)[1]); Y=nx.relabel_nodes(Y,{i:N+i for i in range(7)})
        G=nx.compose(G,Y);G.add_edge(at,N+random.randrange(7));N+=7
    return G
def run(name,gen,secs):
    t0=time.time();c=0;fails=0
    for G in gen:
        if time.time()-t0>secs: break
        g=solve(G); assert chk(G,g)>=c34(len(G)); c+=1
    print(name,c,"ok",stats,flush=True)
random.seed(7)
def small():
    for n in (15,16,17,18):
        yield from random.sample(list(nx.nonisomorphic_trees(n)),250)
run("n15-18 sample",small(),35)
def stars():
    while True:
        k=random.choice([0,1,1,2,3,4,5,8,9,10,11,12,13])
        G=mkstar(k,random.randrange(4),random.randrange(4),random.randrange(5),random.randrange(5))
        if len(G)>=8: yield G
run("centre trees",stars(),50)
run("random",(rtree(random.randrange(15,200)) for _ in range(10000)),30)
run("y chains",(ychain(random.randrange(15,150)) for _ in range(10000)),30)
