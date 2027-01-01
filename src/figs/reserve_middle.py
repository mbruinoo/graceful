#!/usr/bin/env python3
"""figures/reserve_middle.png : a real 17-node tree numbered by src/reserve/builder.cpp (random 17, reserve 5 leaves,
seed 1; DUMP=1), reserve in orange, beside its linear diagram. The labelling is re-checked here."""
import os, networkx as nx, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
R=[int(x) for x in "0 1 1 0 1 0 1 0 0 0 0 0 0 0 0 0 1".split()]
F=[int(x) for x in "14 9 1 8 3 15 12 5 0 4 7 10 16 11 2 13 6".split()]
E=[tuple(map(int,e.split('-'))) for e in "0-7 0-8 1-7 2-8 3-13 3-15 4-11 5-14 5-8 6-9 7-10 8-12 9-11 9-12 12-16 14-15".split()]
n=len(F)
assert sorted(F)==list(range(n)) and sorted(abs(F[u]-F[v]) for u,v in E)==list(range(1,n)) and nx.is_tree(nx.Graph(E))
C,O='#4477aa','#ee7733'
col=lambda v:O if R[v] else C
fig,(a,b)=plt.subplots(1,2,figsize=(14,5.2),gridspec_kw={'width_ratios':[1,1.6]})
pos=nx.kamada_kawai_layout(nx.Graph(E))
for u,v in E: a.plot(*zip(pos[u],pos[v]),color=O if R[u] or R[v] else C,lw=2,zorder=1)
for v in range(n):
    a.scatter(*pos[v],s=330,color=col(v),zorder=2); a.text(*pos[v],F[v],ha='center',va='center',color='white',fontsize=10)
a.set_title('the tree (reserve: 5 leaves, orange)'); a.axis('off'); a.set_aspect('equal')
for u,v in E:
    x,y=sorted((F[u],F[v])); c=O if R[u] or R[v] else C
    b.add_patch(Arc(((x+y)/2,0),y-x,y-x,theta1=0,theta2=180,color=c,lw=1.8))
for v in range(n):
    b.scatter(F[v],0,s=250,color=col(v),zorder=3); b.text(F[v],0,F[v],ha='center',va='center',color='white',fontsize=9)
lost=sorted(abs(F[u]-F[v]) for u,v in E if R[u] or R[v])
b.set_xlim(-0.8,n-0.2); b.set_ylim(-1.2,8.6); b.set_aspect('equal'); b.axis('off')
b.set_title('its linear diagram: the orange arcs have lengths '+', '.join(map(str,lost)))
plt.tight_layout()
plt.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../figures/reserve_middle.png'),dpi=110)
