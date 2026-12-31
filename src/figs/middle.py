"""figures/middle.png: the last part on a real graceful tree: long lengths first, then almost everything, and a few leaves in the interior last.  Random search; re-checked."""
import sys,random,time;import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import networkx as nx
N=39;q=6
def go(seed):
    R=random.Random(seed);G=nx.Graph();G.add_nodes_from(range(N+1));C=nx.utils.UnionFind(G)
    for l in range(N,0,-1):
        O=[(x,x+l) for x in range(N+1-l) if C[x]!=C[x+l] and G.degree(x)<4 and G.degree(x+l)<4]
        if not O: return None
        O.sort(key=lambda e:abs(e[0]-(N-e[1]))*.35+R.random()*2.2);e=O[0];G.add_edge(*e);C.union(*e)
    lv=[(min(G[x]),x) for x in G if G.degree(x)==1 and q<=x<=N-q and q<=next(iter(G[x]))<=N-q and abs(x-next(iter(G[x])))<=(N-2*q)//2]
    return (G,lv) if len(lv)>=5 else None
s=0;t=time.time();o=None
while o is None and time.time()-t<100: s+=1;o=go(s)
if o is None: sys.exit('none')
G,lv=o;lv=lv[:5];assert nx.is_tree(G) and sorted(abs(a-b) for a,b in G.edges())==list(range(1,N+1)) and sorted(G)==list(range(N+1))
print('seed',s,'last leaves',lv,'lengths',[abs(a-b) for a,b in lv]);c0,c1,c2='#1f6fb2','#8fb3a8','#d9822b';Lk={frozenset(e) for e in lv}
ec=lambda a,b:c2 if frozenset((a,b)) in Lk else c0 if abs(a-b)>=N-11 else c1
nc={x:c1 for x in G}
for a,b in G.edges():
    if ec(a,b)==c0: nc[a]=nc[b]=c0
for a,b in lv: nc[b]=c2
fig,(u,w)=plt.subplots(1,2,figsize=(15,5.8),gridspec_kw={'width_ratios':[1,1.35]});pos=nx.kamada_kawai_layout(G)
for a,b in G.edges():
    c=ec(a,b);l=abs(a-b);k=2.6 if c==c2 else 1.8;u.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=c,lw=k,zorder=1);w.add_patch(Arc(((a+b)/2,0),l,l*.9,theta1=0,theta2=180,color=c,lw=k,zorder=3 if c==c2 else 1))
for x in G: u.scatter(*pos[x],s=190,color=nc[x],zorder=2);u.text(*pos[x],str(x),ha='center',va='center',color='w',fontsize=7.5,zorder=3)
w.scatter(range(N+1),[0]*(N+1),s=26,color=[nc[x] for x in range(N+1)],zorder=4)
for x in range(N+1): w.text(x,-1.5,str(x),ha='center',fontsize=7,color='#444')
for i,(c,z) in enumerate(((c0,'earlier stages: the longest lengths, 39 to 28'),(c1,'the last stage: almost everything else at once'),(c2,'a few leaves kept for the end: they make it come out exactly'))): fig.text(.03+.32*i,.02,'■ '+z,color=c,fontsize=11)
w.set_xlim(-1,N+1);w.set_ylim(-2.5,N*.46+1)
for z in(u,w): z.axis('off')
u.set_title('A graceful tree with %d nodes'%(N+1),fontsize=12);w.set_title('Its linear diagram: the last part, up to the middle',fontsize=12)
plt.tight_layout(rect=(0,.05,1,1));plt.savefig('figures/middle.png',dpi=140)
