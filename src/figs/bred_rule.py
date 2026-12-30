"""A tree labelled by the bred rule, one leaf at a time, and a bar chart of the players. python3 src/figs/bred_rule.py"""
import random,matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, networkx as nx
from matplotlib.patches import Arc
from matplotlib.animation import FuncAnimation,PillowWriter
E=[(0,1),(1,2),(2,3),(3,4),(4,5),(1,6),(2,7),(7,8),(3,9),(3,10),(4,11),(11,12),(2,13)]; n=14; N=13; G=nx.Graph(E)
P={0:(0,0),1:(1.3,0),2:(2.8,0),3:(4.4,0),4:(6,0),5:(7.3,0),6:(1.3,1),7:(3.3,-1),8:(3.3,-2),9:(4,1),10:(4.9,1),11:(6,-1),12:(6,-2),13:(2.4,1)}
def run(s):
    d=nx.single_source_shortest_path_length(G,s); below=lambda v:1+sum(below(w) for w in G[v] if d[w]>d[v]); x={s:0}; used=[]; H=[(s,None,0)]
    while len(x)<n:
        top=max(l for l in range(1,n) if l not in used)
        M=[(l/N+(l==top)+below(v)/n*((y>x[p])+(G.degree(v)==1)*(l==top))-below(v)/n,-v,-y,l,p) for p in x for v in G[p] if v not in x for y in range(n) if y not in x.values() for l in [abs(y-x[p])] if l not in used]
        if not M: return None
        _,v,y,l,p=max(M); x[-v]=-y; used.append(l); H.append((-v,p,l))
    assert sorted(x.values())==list(range(n)) and sorted(used)==list(range(1,n)); return x,H
x,H=next(filter(None,(run(s) for s in range(n)))); print('start',H[0][0],'lengths in order',[l for *_,l in H[1:]],x)
fig,(p,q)=plt.subplots(2,1,figsize=(8,7.6),dpi=80,gridspec_kw=dict(height_ratios=[1,1.35])); g,o,w='#5B9BD5','#F0A93B','#EEF2F5'
def draw(k):
    k=min(k,n-1); on={v for v,*_ in H[:k+1]}; 
    for c in (p,q): c.clear(); c.axis('off')
    for a,b in E: p.plot(*zip(P[a],P[b]),color='#CCC',lw=2,zorder=1)
    for i,(v,u,l) in enumerate(H[1:k+1],1):
        c=o if i==k else g; box=dict(boxstyle='round,pad=.12',fc='white',ec=c); p.plot(*zip(P[u],P[v]),color=c,lw=4,zorder=1); p.text((P[u][0]+P[v][0])/2,(P[u][1]+P[v][1])/2,str(l),fontsize=9,ha='center',va='center',bbox=box,zorder=4)
        q.add_patch(Arc(((x[u]+x[v])/2,0),l,l*.85,theta1=0,theta2=180,color=c,lw=2.6)); q.text((x[u]+x[v])/2,l*.425,str(l),fontsize=9,ha='center',va='center',bbox=box,zorder=4)
    for v in range(n):
        f=o if v==H[k][0] else '#BCD6EE' if v in on else w; p.scatter(*P[v],s=330,color=f,edgecolor='black' if v in on else '#AAA',zorder=3); q.scatter(x[v],0,s=300,color=f,edgecolor='black' if v in on else '#AAA',zorder=3)
        if v in on: p.text(*P[v],str(x[v]),ha='center',va='center',fontsize=11,weight='bold',zorder=5)
        q.text(x[v],0,str(x[v]),ha='center',va='center',fontsize=10,color='black' if v in on else '#AAA',zorder=5)
    p.set_xlim(-.6,7.9); p.set_ylim(-2.4,1.4); p.set_aspect('equal'); q.set_xlim(-.7,13.7); q.set_ylim(-.8,6.1); q.set_aspect('equal')
    p.set_title('Start: this node gets 0' if k==0 else 'Leaf %d of %d: an edge of length %d'%(k,n-1,H[k][2])+('.  Done: every length used once' if k==n-1 else ''),fontsize=13)
FuncAnimation(fig,draw,frames=n+3).save('figures/bred_rule.gif',writer=PillowWriter(fps=1)); draw(n-1); fig.savefig('/tmp/bred_last.png'); plt.close(fig)
R=[('no judgement: first legal move',(1/1301,0,0,0)),('longest edge first',(894/1301,171/400,74/400,8/200)),('small network, sees the tree',(1059/1301,177/400,66/400,14/200)),('14-weight network, blindfolded',(1050/1301,252/400,188/400,52/200)),('best bred formula',(1261/1301,331/400,216/400,39/200)),('blindfolded, ties: smallest branch first',(1186/1301,265/400,203/400,60/200))]
fig,a=plt.subplots(figsize=(8.6,4.6),dpi=105); C=['#C9CED3','#9DB4C8','#8E7CC3','#5B9BD5','#F0A93B','#2F6B3A']
for i,(m,v) in enumerate(R):
    X=[j+(i-2.5)*.145 for j in range(4)]; a.bar(X,[100*z for z in v],.135,color=C[i],label=m)
    for xx,z in zip(X,v): a.text(xx,100*z+1.2,'%.0f'%(100*z),ha='center',fontsize=7.5)
a.set_xticks(range(4),['13 nodes','20 nodes','30 nodes','50 nodes']); a.set_ylim(0,112); a.set_ylabel('% of trees labelled'); a.spines[['top','right']].set_visible(False); a.legend(frameon=False,fontsize=9,loc='upper right'); a.set_title('No move is ever undone; every start node is tried',fontsize=12); fig.tight_layout(); fig.savefig('figures/bred_players.png')
