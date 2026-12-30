"""The longest-path puzzle: figures/longest_path_puzzle.png (question) and longest_path_answer.png. Only a and z are named. Checks that the coloured path is a longest one."""
import os, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, networkx as nx
P=[(0,.0),(1.1,.45),(2.2,.2),(3.3,.55),(4.4,.25),(5.5,.6),(6.6,.25),(7.7,.6)]
X={'b1':(.75,1.5,1),'b2':(1.35,-.65,1),'c1':(2.0,-.95,2),'c2':(1.55,-1.85,'c1'),'c3':(2.45,-1.9,'c1'),'d1':(3.1,1.65,3),'d2':(2.45,2.4,'d1'),'d3':(3.55,2.6,'d1'),
   'd4':(4.35,3.2,'d3'),'e1':(4.55,-.9,4),'e2':(4.1,-1.85,'e1'),'e3':(5.1,-1.8,'e1'),'f1':(5.7,1.7,5),'y1':(6.35,-.85,6),'y2':(7.05,-.8,6)}
pos={i:p for i,p in enumerate(P)}; pos.update({k:v[:2] for k,v in X.items()})
G=nx.path_graph(8); G.add_edges_from((k,v[2]) for k,v in X.items())
assert nx.is_tree(G) and nx.diameter(G)==7==nx.shortest_path_length(G,0,7) and G.degree(0)==G.degree(7)==1
GR,B,O,GN='#c9ced6','#4a8fd6','#f0a030','#4fb06a'
def draw(name,answer):
    f,ax=plt.subplots(figsize=(10,6.6)); path=set(range(8))
    col={v:B if v in path else GR for v in G}; ec={}
    if answer:
        for h in(1,6):
            col[h]=O
            for w in G[h]:
                if G.degree(w)==1: col[w]=GN; ec[frozenset((h,w))]=GN
    for a,b in G.edges:
        on=a in path and b in path
        ax.plot(*zip(pos[a],pos[b]),color=ec.get(frozenset((a,b)),B if on else GR),lw=9 if on else 5,solid_capstyle='round',zorder=1)
    for v in G:
        ax.scatter(*pos[v],s=1500 if v in(0,7) else 620,color=col[v],edgecolor='white',lw=2.5,zorder=2)
    for v,t in((0,'a'),(7,'z')): ax.text(pos[v][0],pos[v][1]-.02,t,ha='center',va='center',color='white',fontsize=24,fontweight='bold',zorder=3)
    ax.set_aspect('equal'); ax.axis('off'); ax.margins(.07)
    f.savefig(os.path.join(os.path.dirname(os.path.abspath(__file__)),'../../figures',name),dpi=170,bbox_inches='tight',facecolor='white')
draw('longest_path_puzzle.png',False); draw('longest_path_answer.png',True)
