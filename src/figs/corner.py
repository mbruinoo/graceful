"""figures/corner.png: the corner behind the start on a real graceful tree.  Random search over the remaining edges (so the tree is made for the picture); the labelling is re-checked."""
import sys,random,time;import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import networkx as nx
N=39;T=8;num=lambda i:i//2 if i%2==0 else N-i//2
P=[(num(i),num(i+1)) for i in range(2*T-1)]
W=[(T-i,N-T-(v+i)) for v,i in((-1,7),(0,5),(1,6),(2,2))]          # low -i with high v+i, places -1..2
E=[(T,N-T-9),(N-T,T+7)]                                            # early numbers low 0 and high 0, partners far out
def go(seed):
    R=random.Random(seed);G=nx.Graph(P+W+E);G.add_nodes_from(range(N+1));L=set(range(1,N+1))-{abs(a-b) for a,b in G.edges()};C=nx.utils.UnionFind(G)
    for a,b in G.edges(): C.union(a,b)
    for l in sorted(L,reverse=True):
        O=[(x,x+l) for x in range(N+1-l) if C[x]!=C[x+l] and G.degree(x)<4 and G.degree(x+l)<4]
        if not O: return None
        O.sort(key=lambda e:(G.degree(e[0])>0)+(G.degree(e[1])>0)*1.0+R.random()*1.5);e=O[0];G.add_edge(*e);C.union(*e)
    return G
s=0;t=time.time();G=None
while G is None and time.time()-t<100: s+=1;G=go(s)
if G is None: sys.exit('none')
assert nx.is_tree(G) and sorted(G)==list(range(N+1)) and sorted(abs(a-b) for a,b in G.edges())==list(range(1,N+1));print('seed',s,[abs(a-b) for a,b in W],E)
f=lambda Q:{frozenset(e) for e in Q};c0,c1,c2,c3='#1f6fb2','#d9822b','#2a9d8f','#b9b9b9'
ec=lambda a,b:c0 if frozenset((a,b)) in f(P) else c1 if frozenset((a,b)) in f(W) else c2 if frozenset((a,b)) in f(E) else c3
fig,(u,w)=plt.subplots(1,2,figsize=(15,5.8),gridspec_kw={'width_ratios':[1,1.35]});pos=nx.kamada_kawai_layout(G)
nc={x:'#8a8a8a' for x in G}
for Q,c in((E,c2),(W,c1),(P,c0)):
    for e in Q:
        for x in e: nc[x]=c
for a,b in sorted(G.edges(),key=lambda e:ec(*e)!=c3):
    c=ec(a,b);l=abs(a-b);u.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=c,lw=2.4 if c!=c3 else 1.4,zorder=1);w.add_patch(Arc(((a+b)/2,0),l,l*.9,theta1=0,theta2=180,color=c,lw=2 if c!=c3 else .7,zorder=2 if c!=c3 else 1))
for x in G: u.scatter(*pos[x],s=190,color=nc[x],zorder=2);u.text(*pos[x],str(x),ha='center',va='center',color='w',fontsize=7.5,zorder=3)
w.scatter(range(N+1),[0]*(N+1),s=26,color=[nc[x] for x in range(N+1)],zorder=3)
for x in range(N+1): w.text(x,-1.5,str(x),ha='center',fontsize=7,color=nc[x])
for i,(c,q) in enumerate(((c0,'the path: lengths 39 to 25'),(c1,'edges at old nodes: lengths 24, 23, 22, 21'),(c2,'two early numbers, 8 and 31, with partners far in'),(c3,'everything later'))): fig.text(.03+.25*i,.02,'■ '+q,color=c if c!=c3 else '#777',fontsize=11)
w.set_xlim(-1,N+1);w.set_ylim(-2.5,N*.46+1)
for q in(u,w): q.axis('off')
u.set_title('A graceful tree with %d nodes'%(N+1),fontsize=12);w.set_title('Its linear diagram: after the path, the next lengths start at old nodes',fontsize=12)
plt.tight_layout(rect=(0,.05,1,1));plt.savefig('figures/corner.png',dpi=140)
