"""figures/switches.png: one switch (SWITCHES.md) in a real tree, both ways.  Re-checks everything it draws."""
import random, os, networkx as nx, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
random.seed(3); N=16
def finish(W, lv):
    """greedy random tree: every other length once, the three leaves stay leaves"""
    L={abs(p-q) for p,q in W}; G=nx.Graph(); G.add_nodes_from(range(N+1)); G.add_edges_from(W)
    comp={v:v for v in range(N+1)}
    def root(v):
        while comp[v]!=v: v=comp[v]
        return v
    for p,q in W: comp[root(p)]=root(q)
    for l in range(N,0,-1):
        if l in L: continue
        c=[(x,x+l) for x in range(N-l+1) if x not in lv and x+l not in lv and root(x)!=root(x+l)]
        if not c: return None
        e=random.choice(c); comp[root(e[0])]=root(e[1]); G.add_edge(*e)
    return G if max(d for _,d in G.degree())<7 else None
def search():
    for _ in range(4000):
        a,y,z,t=random.randint(0,N),random.randint(0,N),2*random.randint(3,N//2-1),random.randint(1,N//2)
        if (a+y+z)%2: continue
        a1=(a+y-z)//2;y2=(a+y+z)//2;y1=a1-t;a2=y-t; V=[a,a1,a2,y,y1,y2]
        if len(set(V))<6 or min(V)<0 or max(V)>N: continue
        W=[(a,y1),(a2,y),(a1,y2)]; O=[(a1,y1),(a2,y2)]
        if len({abs(p-q) for p,q in W})<3: continue
        for _ in range(200):
            G=finish(W,{y,y1,y2})
            if G is not None: return a,y,z,t,a1,y1,a2,y2,G,W,O
    raise SystemExit('nothing found')
a,y,z,t,a1,y1,a2,y2,G,W,O=search()
rest=[e for e in G.edges() if set(e) not in [set(w) for w in W]]
full=rest+W; less=rest+O
assert nx.is_tree(nx.Graph(full)) and sorted(abs(p-q) for p,q in full)==list(range(1,N+1))
G2=nx.Graph(less); assert nx.is_tree(G2) and set(G2)==set(range(N+1))-{y} and sorted(abs(p-q) for p,q in less)==[l for l in range(1,N+1) if l!=z]
C=['#c0392b','#1f6fb2','#e08e0b']   # leaf of a, of a2, of a1
own={a:C[0],a2:C[1],a1:C[2]}
fig,ax=plt.subplots(2,2,figsize=(15,9.5),gridspec_kw=dict(height_ratios=[1.5,1]))
P=nx.kamada_kawai_layout(nx.Graph(rest+[(a,'A'),(a2,'B'),(a1,'C')]))
for k,(E,S,ttl) in enumerate(((full,{a:y1,a2:y,a1:y2},f'WITH: three waiting leaves.\nNumber {y} and length {z} are used'),(less,{a2:y2,a1:y1},f'WITHOUT: the red leaf is served elsewhere.\nThe blue and the orange leaf changed numbers; number {y} and length {z} are free'))):
    A=ax[0][k]; pos={v:P[v] for v in P if not isinstance(v,str) and v not in (y,y1,y2)}
    for par,s in ((a,'A'),(a2,'B'),(a1,'C')):
        if par in S: pos[S[par]]=P[s]
    lf={frozenset((p,q)):own[p] for p,q in S.items()}
    for e in E: A.plot(*zip(pos[e[0]],pos[e[1]]),color=lf.get(frozenset(e),'#999999'),lw=3.4 if frozenset(e) in lf else 1.3,zorder=1)
    for v in pos:
        c=next((own[p] for p,q in S.items() if q==v),'#999999')
        A.scatter(*pos[v],s=460,color='white',edgecolor=c,lw=2.6,zorder=2);A.text(*pos[v],str(v),ha='center',va='center',fontsize=11,zorder=3)
    A.margins(.08);A.axis('off');A.set_title(ttl,fontsize=13)
    A=ax[1][k]
    for p,q in E: A.add_patch(Arc(((p+q)/2,0),abs(p-q),abs(p-q)*.8,theta1=0,theta2=180,color=lf.get(frozenset((p,q)),'#c8c8c8'),lw=3 if frozenset((p,q)) in lf else 1))
    for v in range(N+1):
        A.scatter(v,0,s=30,color='white' if k and v==y else '#555555',edgecolor='#555555',zorder=3);A.text(v,-.85,str(v),ha='center',fontsize=10)
    A.set_xlim(-.6,N+.6);A.set_ylim(-1.3,N*.42);A.axis('off')
plt.tight_layout();plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../figures/switches.png'),dpi=100)
print(dict(a=a,y=y,z=z,t=t,a1=a1,y1=y1,a2=a2,y2=y2))
