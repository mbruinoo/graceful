"""PENDANT.md part 7, whole trees with the LONGEST stretch cut: each part has its own fan and its own window (window27_*.json, small width,
filled by a solver), the second part is turned over; a part without a branch node: 7.5, item 3.  Long part, common row and turning over:
notes/proofs/check_weave_B/build.py (Theorem 8, reader B), with this page's upper parts in place of its own and lost leaves counted in N.
usage: tree_cut.py case seed"""
import os,sys,json,random,collections
import numpy as np
H=os.path.dirname(os.path.abspath(__file__));B=os.path.join(H,'../../../notes/proofs/check_weave_B');sys.path.insert(0,B);sys.dont_write_bytecode=True
src=open(os.path.join(B,'build.py')).read();a='N=sum(l for *_,l in S);';assert src.count(a)==1
ns={'__name__':'builder'};exec(compile(src.replace(a,'N=sum(l for *_,l in S)+sum(LOST.values());'),'build.py','exec'),ns);LOST={};ns['LOST']=LOST
def stage(b,edges,o,c,sh,size):
    """one stage: edges (place, place) without lost leaves; c lost leaves at place o; sh: how far this row is moved up"""
    b.edges([(o+sh,j) for j in range(c)]+[(x+sh,y+c) for x,y in edges],size+sh);return c
def end_row(b,v,d,first):
    """v at q of a row in balance (or of the last row of the fan: first), no given leaves: Lemma 1"""
    q,w,P=b.q,b.w,b.M.P
    if not first: b.stop(int(b.t[q]),v)
    b.node[v]=(b.side,b.A[b.side]+q);b.t[q]=b.strand(v);c=LOST.get(v,0);e=[(p,int(P[p])) for p in range(w)];u=np.empty_like(b.t);u[P]=b.t;b.t=u
    if stage(b,e,q,c,0,w): stage(b,e,q,0,c,w);u=np.empty_like(b.t);u[P]=b.t;b.t=u
def upper(M,part,S,adj,side,seed,s33,size):
    rnd=random.Random(seed);en=[v for v in sorted(part) if len(adj[v])==1];br=[v for v in sorted(part) if len(adj[v])>2];mid=[v for v in sorted(part) if len(adj[v])==2]
    if not br:
        z,=en;b=ns['Rows'](M,side[z],size);end_row(b,z,1,True);info=['one end, no branch node']
    else:
        u,=br;x1,x2=en;assert not mid and len(adj[u])==3
        f='123' if side[x1]!=side[x2] else '134';assert f=='123' or side[x1]!=side[u],'no window made for these sides'
        if side[x1]!=side[u] and f=='123': x1,x2=x2,x1
        rows=dict(zip(map(int,f),(x1,x2,u)));J=json.load(open(os.path.join(H,'window27_%s.json'%f)));assert 3**J['k']==M.w;info=['window '+f]
        b=ns['Rows'](M,side[u]^(max(rows)&1),size);q=b.q;W=J['W'];o=J['o'];cur=[[int(t)] for t in b.t];cur[q]=[];sh=0
        for i,E in enumerate(J['edges']):
            v=rows.get(i);dn={};nx=[[] for _ in range(W[i+1])]
            for x,y in E: dn.setdefault(x,[]).append(y)
            for p in range(W[i]):
                U,d=cur[p],dn.get(p,[])
                if v is not None and p==o[i]:
                    assert len(U)==1 and side[v]==b.side;b.stop(U[0],v);b.node[v]=(b.side,b.A[b.side]+sh+p);T=[b.strand(v) for _ in range(len(adj[v])-1)]
                elif len(U)==2: b.join(*U);T=[]
                elif not U: T=list(b.arc(b.row))
                else: T=U
                assert len(T)==len(d)
                for t,y in zip(T,d): nx[y].append(t)
            sh=stage(b,E,o[i],LOST.get(v,0) if v is not None else 0,sh,W[i]);cur=nx
        assert all(len(U)==1 for U in cur);t=np.array([U[0] for U in cur]);P=b.M.P       # one plain stage: row M was moved up by the last node's leaves
        stage(b,[(p,int(P[p])) for p in range(b.w)],q,0,sh,b.w);b.t=np.empty_like(t);b.t[P]=t
    for v in mid: a=b.arcs();rnd.shuffle(a);b.route({b.q:a[0]},side=side[v]);end_row(b,v,2,False)
    for _ in range(s33): a=b.arcs();rnd.shuffle(a);b.route({b.q:a[0],b.q+1:a[1]});b.two_more()
    return b,info
ns['upper']=upper
def check(lo,hi,N,S):
    """from the edges alone: numbers and lengths once each, alpha, connected; then the wanted tree (special nodes, leaves, stretches with their lengths)"""
    import networkx as nx
    from scipy.sparse import coo_matrix
    from scipy.sparse.csgraph import connected_components
    a=lo.astype(np.int64);b=N-hi.astype(np.int64)
    if not (np.array_equal(np.sort(b-a),np.arange(1,N+1)) and a.min()==0 and b.max()==N and a.max()<b.min()): return 'wrong numbers'
    d=np.bincount(np.concatenate([a,b]),minlength=N+1)
    if d.min()<1 or connected_components(coo_matrix((np.ones(N,np.int8),(a,b)),shape=(N+1,N+1)),directed=False)[0]!=1: return 'not a tree'
    o=np.argsort(np.concatenate([a,b]),kind='stable');nb=np.concatenate([b,a])[o];s=np.concatenate([[0],np.cumsum(d)])
    G=nx.Graph()
    for u in np.flatnonzero(d!=2):
        for i in range(s[u],s[u+1]):
            p,x,l=u,nb[i],1
            while d[x]==2: y=nb[s[x]]+nb[s[x]+1]-p;p,x=x,y;l+=1
            G.add_edge(int(u),int(x),l=l)
    W=nx.Graph()
    for u,v,l in S: W.add_edge(u,v,l=l)
    for v,c in LOST.items():
        for j in range(c): W.add_edge(v,('leaf',v,j),l=1)
    def small(G):                                  # leaves at distance 1 become a number at their node
        n=collections.Counter()
        for x in list(G):
            if G.degree(x)==1:
                y,=G[x]
                if G[x][y]['l']==1: n[y]+=1;G.remove_node(x)
        for x in G: G.nodes[x]['n']=n[x]
        return G
    return 'right' if nx.is_isomorphic(small(G),small(W),node_match=lambda x,y:x==y,edge_match=lambda x,y:x==y) else 'WRONG TREE'
if __name__=='__main__':
    case,seed=sys.argv[1],int(sys.argv[2]);R=random.Random(seed);e=lambda:2*R.randrange(3000,5000);big=lambda:R.choice([2,3,27,300]);LOST.clear()
    mid=R.randrange(3500000,4500000)
    if case=='A':   S=[(0,1,e()),(0,2,e()+1),(3,4,e()),(3,5,e()+1),(0,3,mid)]            # two nodes with three neighbours, a huge middle stretch
    elif case=='B': S=[(0,1,e()+1),(0,2,e()+1),(3,4,e()),(3,5,e()+1),(0,3,mid)]
    elif case=='C': S=[(0,1,e()),(0,2,e()+1),(3,4,e()+R.randrange(2)),(0,3,mid)]         # the second part: an inner node with leaves, then an end
    elif case=='D': S=[(0,1,e()),(0,2,e()+1),(0,3,mid)]                                  # the second part: one end
    LOST.update({v:big() for v in sorted({x for s in S for x in s[:2]})})
    lo,hi,N,d=ns['build'](S,3,seed);print(case,'seed',seed,'stretches',S,'leaves',LOST,'edges',N,'R',d['R'],'s',d['s'],'parts',d['parts'],'least strands of the cut stretch',d['least_H'],flush=True)
    print(check(lo,hi,N,S));u,v,l=S[0];print('  shorter leg asked for:',check(lo,hi,N,[(u,v,l-2)]+S[1:]))
