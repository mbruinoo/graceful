"""figures/few_leaves.png: a node with three neighbours that have five leaves each, and a leg of 7 edges; an alpha-labelling (found by a solver, re-checked here).
Left the tree, right its two rows of numbers and its linear diagram."""
import networkx as nx
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
LEG,C=7,5
def tree():
    G=nx.Graph()
    for i in range(3):
        G.add_edge('u',('v',i))
        for j in range(C): G.add_edge(('v',i),('l',i,j))
    p='u'
    for j in range(LEG): G.add_edge(p,('p',j));p=('p',j)
    return G
def solve(G):
    from ortools.sat.python import cp_model
    col=nx.bipartite.color(G);N=G.number_of_edges();m=cp_model.CpModel();z={}
    if col[('v',0)]: col={v:1-c for v,c in col.items()}
    for s in(0,1):
        X=[v for v in G if col[v]==s]
        for v in X:z[v]=m.NewIntVar(0,len(X)-1,str(v))
        m.AddAllDifferent([z[v] for v in X])
    S=[]
    for a,b in G.edges(): t=m.NewIntVar(0,N-1,'');m.Add(t==z[a]+z[b]);S.append(t)
    m.AddAllDifferent(S)
    for i in range(3):
        for j in range(C-1): m.Add(z[('l',i,j)]<z[('l',i,j+1)])
        if i<2: m.Add(z[('l',i,C-1)]<z[('l',i+1,0)])            # leaves of the three nodes one after the other
        if i<2: m.Add(z[('v',i)]<z[('v',i+1)])
    for v in ('v',0),: m.Add(z[v]==0)
    m.Minimize(sum(z[('l',i,C-1)]-z[('l',i,0)] for i in range(3)))
    s=cp_model.CpSolver();s.parameters.num_workers=2;s.parameters.max_time_in_seconds=60;r=s.Solve(m);assert r in(2,4),s.StatusName(r)
    return {v:(s.Value(z[v]) if col[v]==0 else N-s.Value(z[v])) for v in G}
G=tree();N=G.number_of_edges();f=solve(G)
n0=max(min(f[a],f[b]) for a,b in G.edges())
assert sorted(f.values())==list(range(N+1)) and sorted(abs(f[a]-f[b]) for a,b in G.edges())==list(range(1,N+1)) and all(min(f[a],f[b])<=n0<max(f[a],f[b]) for a,b in G.edges())
print({str(v):f[v] for v in G})
K=('#d9822b','#2f7f6f','#8a5fb0');col={v:'#555555' for v in G};col['u']='#222222'
for i in range(3):
    col[('v',i)]=K[i]
    for j in range(C): col[('l',i,j)]=K[i]
ec=lambda a,b:next((col[x] for x in(a,b) if x[0]=='v' ),'#555555')
pos={'u':(0,0)}
for i,(x,y) in enumerate(((-3.2,0),(0,3),(0,-3))):
    pos[('v',i)]=(x*.75,y*.75)
    for j in range(C):
        d=(j-2)*.62;pos[('l',i,j)]=(x*1.25,d) if x else (d*1.2,y*1.25)
for j in range(LEG): pos[('p',j)]=(1.15*(j+1),0)
fig,(a1,a2)=plt.subplots(1,2,figsize=(18,7),gridspec_kw={'width_ratios':[1,1.35]})
for a,b in G.edges(): a1.plot(*zip(pos[a],pos[b]),color=ec(a,b),lw=2,zorder=1)
for v in G: big=v=='u' or v[0]=='v';a1.scatter(*pos[v],s=430 if big else 260,color=col[v],zorder=2);a1.text(*pos[v],str(f[v]),color='w',ha='center',va='center',fontsize=10 if big else 8.5,zorder=3)
a1.set_aspect('equal');a1.set_title('Three neighbours of one node, each with 5 leaves, and a leg of 7 edges',fontsize=13)
for a,b in G.edges():
    x,y=f[a],f[b];d=abs(x-y);a2.add_patch(Arc(((x+y)/2,0),d,d*.95,theta1=0,theta2=180,color=ec(a,b),lw=1.6))
for v in G: a2.scatter(f[v],0,s=150 if v=='u' or v[0]=='v' else 60,color=col[v],zorder=3);a2.text(f[v],-1,str(f[v]),ha='center',fontsize=9,color=col[v])
a2.axvline(n0+.5,ymin=.02,ymax=.12,color='k',ls=':');a2.set_xlim(-1,N+1);a2.set_ylim(-1.8,N*.5);a2.set_aspect('equal')
a2.set_title('Its linear diagram (every length from 1 to %d once).\nThe leaves of the three nodes lie one group after the other, with few other nodes between'%N,fontsize=13)
for a in(a1,a2):a.axis('off')
plt.tight_layout();plt.savefig('figures/few_leaves.png',dpi=110)
