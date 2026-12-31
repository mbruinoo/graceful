# whole trees with clusters (Theorem P+): builder = referee A's (work_pendant) with cluster rows added; own final check
import sys,random,time
from build import build,check,canon
def mk(S,cl,extra,atH,z2,p2,w,seed,par,R0=40000):
    rng=random.Random(seed);m=len(S)
    lam=[]
    for i in range(m):
        l=int(w/m*R0*rng.uniform(0.85,1.15));l+=(l-par[i])%2;lam.append(l)
    H={v:len(c)-1 for v,c in cl.items()}
    off=lambda v,i:(H[v]&1) if v in cl and (atH[v]==i) else 0
    col={S[0][0]:0};nn=len({x for e in S for x in e})
    while len(col)<nn:
        for i,((u,v),l) in enumerate(zip(S,lam)):
            if u in col and v not in col: col[v]=col[u]^off(u,i)^(l&1)^off(v,i)
            if v in col and u not in col: col[u]=col[v]^off(v,i)^(l&1)^off(u,i)
    lost=dict(extra)
    for v,c in cl.items(): lost[v]=sum(c)
    return dict(S=S,lost=lost,z2=z2,p2=p2,lam=lam,col=col,cl=cl,atH=atH)
def wanted(T,lam,control=None):
    wa=[]
    def nd(): wa.append([]);return len(wa)-1
    def ed(a,c): wa[a].append(c);wa[c].append(a)
    path={}
    for v in sorted({x for e in T['S'] for x in e}):
        c=T['cl'].get(v,[T['lost'].get(v,0)])
        if control=='move' and v in T['cl'] and len(c)>2: c=[c[1],c[0]]+c[2:] if c[0]!=c[1] else c[:-2]+[c[-1],c[-2]]
        ids=[nd() for _ in c]
        for a,b in zip(ids,ids[1:]): ed(a,b)
        for a,k in zip(ids,c):
            for _ in range(k): ed(a,nd())
        path[v]=ids
    for i,((u,v),l) in enumerate(zip(T['S'],lam)):
        def end(x): 
            if T['atH'].get(x)==i: return path[x][-1]
            return path[x][0]
        prev=end(u)
        for _ in range(l-1): y=nd();ed(prev,y);prev=y
        ed(prev,end(v))
    return wa
def final(g,T,lam,N):
    n=N+1;assert len(g.side)==n and len(g.edges)==N
    lab=[g.idx[x] if g.side[x]==0 else N-g.idx[x] for x in range(n)]
    assert sorted(lab)==list(range(n)),'numbers'
    assert sorted(abs(lab[a]-lab[c]) for a,c in g.edges)==list(range(1,N+1)),'lengths'
    assert max(lab[x] for x in range(n) if g.side[x]==0)<min(lab[x] for x in range(n) if g.side[x]==1),'alpha'
    adj=[[] for _ in range(n)]
    for a,c in g.edges: adj[a].append(c);adj[c].append(a)
    seen=bytearray(n);st=[0];seen[0]=1;cn=1
    while st:
        x=st.pop()
        for y in adj[x]:
            if not seen[y]: seen[y]=1;cn+=1;st.append(y)
    assert cn==n
    a=canon(adj);wa=wanted(T,lam);assert len(wa)==n,(len(wa),n)
    assert a==canon(wa),'not the tree'
    assert a!=canon(wanted(T,lam,'move')),'control not refused'
c1=[3,0,50,1,1,2,0,0,300,4,1,6]      # 11 edges (odd)
c2=[2,7,0,0,0,9]                      # 5 edges (odd), end piece
c3=[400,0,3]                          # even
TR={
 # Theorem P: inner piece with an odd number of edges, end piece at z2 (odd)
 'P_a':([(0,4),(4,1),(0,2),(0,3),(3,5)],{4:c1,5:c2},{},{4:1,5:4},5,False,[0,1,0,1,1]),
 'P_b':([(0,4),(4,1),(0,2),(0,3),(3,5)],{4:c1,5:c2},{},{4:0,5:4},5,False,[1,0,1,0,0]),
 # P2: pieces at both brooms and one inside
 'P2':([(0,1),(0,4),(4,2),(0,3)],{1:c2,3:c3+[1],4:[0,5,0,0,0,0,0,11]},{0:5},{1:0,3:3,4:2},3,True,[1,1,0,0]),
}
name=sys.argv[1];seed=int(sys.argv[2])
S,cl,extra,atH,z2,p2,par=TR[name]
t=time.time()
T=mk(S,cl,extra,atH,z2,p2,243,seed,par)
g,N,case,rows,R,s=build(T,5,seed,None,verbose=True)
lam=list(T['lam']);last=[i for i,e in enumerate(S) if z2 in e][0]
lam[last]+=N-sum(T['lost'].values())-sum(len(c)-1 for c in cl.values())-sum(lam)
final(g,T,lam,N)
print(name,'RIGHT N',N,'case',case,[r for r in rows if r[0]=='cluster'],'R',R,'%.0fs'%(time.time()-t))
