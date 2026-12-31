"""figures/no_stars.png: the block of NO_STARS.md in a real tree of 61 nodes, and how three copies of it follow.  Re-checks the labelling."""
import random, os, networkx as nx, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
N=60; COL={'uv':'#777777','a':'#c0392b','b':'#1f6fb2','c':'#e08e0b','rest':'#cfcfcf'}
E=[(0,N-t,'uv') for t in range(0,6)]+[(t,N,'uv') for t in range(6,12)]+[(4,N-t,'a') for t in range(8,20)]+[(t,N-7,'b') for t in [*range(17,28),30]]+[(15,N-20,'c')]
closed={x for a,b,k in E for x in (a,b)}-{0,N,4,N-7,15,N-20,N-1,6}   # leaves of the stars stay leaves
need=[s for s in range(N) if s not in {N-(b-a) for a,b,k in E}]
random.seed(5)
while True:
    G=nx.Graph(); G.add_nodes_from(range(N+1)); G.add_edges_from((a,b) for a,b,_ in E); F=[]; ok=True
    for s in need:
        c=[(x,x+N-s) for x in range(s+1) if x not in closed and x+N-s not in closed and not nx.has_path(G,x,x+N-s) and max(G.degree(x),G.degree(x+N-s))<14 and all(G.degree(y)<4 or y in(4,N-7) for y in (x,x+N-s))]
        if not c: ok=False;break
        e=random.choice(c);G.add_edge(*e);F.append((*e,'rest'))
    if ok: break
E+=F
assert nx.is_tree(G) and sorted(b-a for a,b,_ in E)==list(range(1,N+1)) and len(E)==N
fig,ax=plt.subplots(3,1,figsize=(15,15),gridspec_kw=dict(height_ratios=[4.6,3.6,2.3]))
pos=nx.kamada_kawai_layout(G); own={}
for a,b,k in sorted(E,key=lambda e:e[2]!='rest'):
    for x in (a,b): own[x]=k if k!='rest' else own.get(x,'rest')
A=ax[0]
for a,b,k in E: A.plot(*zip(pos[a],pos[b]),color=COL[k] if k!='rest' else '#999999',lw=2.4 if k!='rest' else 1.2,zorder=1)
for x in G: A.scatter(*pos[x],s=230,color='white',edgecolor=COL[own[x]] if own[x]!='rest' else '#999999',lw=2,zorder=2);A.text(*pos[x],str(x),ha='center',va='center',fontsize=8,zorder=3)
A.set_title('A tree of 61 nodes, graceful. Grey: two neighbouring nodes 0 and 60 with their leaves. Red, blue: a star with 12 leaves each. Orange: one edge.',fontsize=12);A.axis('off')
A=ax[1]
for a,b,k in E: A.add_patch(Arc(((a+b)/2,0),b-a,(b-a)*.9,theta1=0,theta2=180,color=COL[k],lw=1.6 if k!='rest' else .8,zorder=2 if k!='rest' else 1))
for x in range(N+1): A.scatter(x,0,s=16,color=COL[own[x]],zorder=3);A.text(x,-1.6,str(x),ha='center',fontsize=7)
A.set_xlim(-1,61);A.set_ylim(-3,28);A.axis('off');A.set_title('Its linear diagram: the coloured arcs are exactly the 36 longest lengths 60, 59, ..., 25, and length 23',fontsize=12)
A=ax[2]
def bars(y,q,items,lab):
    for r in range(q):
        for k,S in items:
            for s in S: A.barh(y,1,left=q*s+2*r,color=COL[k],height=.7,alpha=1 if q==1 else .85)
    A.text(-2,y,lab,ha='right',va='center',fontsize=10)
blk=[('a',range(12,24)),('b',[*range(24,35),37]),('c',[35])]
bars(2,1,[('uv',range(12))],'nodes 0 and N'); bars(1,1,blk,'the block'); bars(0,3,blk,'three copies, tripled')
A.set_xlim(-22,120);A.set_ylim(-.9,2.6);A.set_yticks([]);A.set_xticks(range(0,121,12));A.set_xlabel('N minus the length');A.set_title('Tripling: 3 copies fill exactly the places 36, 38, 39, ... that the block left; then 9 copies, 27, ...',fontsize=12)
for s in ('top','right','left'):A.spines[s].set_visible(False)
plt.tight_layout();plt.savefig(os.path.join(os.path.dirname(__file__),'../../figures/no_stars.png'),dpi=110)
print('61 nodes: graceful, checked')
