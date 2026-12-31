"""figures/scales.png: a graceful tree built from the longest lengths inwards: a zigzag of a path with side branches (blue), then piece after piece.  Random search; the labelling is re-checked."""
import sys,random,time;import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import networkx as nx
N=59;k=12;num=lambda i:i//2 if i%2==0 else N-i//2
P=[(num(i),num(i+1)) for i in range(k-1)];assert sorted(abs(a-b) for a,b in P)==list(range(N-k+2,N+1))
def go(seed):
    R=random.Random(seed);G=nx.Graph(P)                       # every later length: one end already in the tree, one new number (so all prefixes are connected)
    for l in range(N-k+1,0,-1):
        O=[(x,y) for x in G for y in(x-l,x+l) if 0<=y<=N and y not in G and G.degree(x)<3]
        if not O: return None
        # prefer new numbers close to the ends that are still free
        O.sort(key=lambda e:min(e[1],N-e[1])+R.random()*5);G.add_edge(*O[0])
    return G
s=0;t=time.time();G=None
while G is None and time.time()-t<90: s+=1;G=go(s)
if G is None: sys.exit('none')
assert nx.is_tree(G) and sorted(G)==list(range(N+1)) and sorted(abs(a-b) for a,b in G.edges())==list(range(1,N+1))
br=sum(G.degree(num(i))==3 for i in range(k));print('seed',s,'branch nodes on the path',br,'leaves',sum(d==1 for _,d in G.degree()))
S=[('#1f6fb2',N-k+2),('#2a9d8f',N-2*k),('#e9a03b',N-36),('#d1495b',1)]
ec=lambda a,b:next(c for c,m in S if abs(a-b)>=m)
fig,(u,w)=plt.subplots(1,2,figsize=(15,5.4),gridspec_kw={'width_ratios':[1,1.3]});pos=nx.kamada_kawai_layout(G);nc={}
for a,b in sorted(G.edges(),key=lambda e:-abs(e[0]-e[1])):
    for x in(a,b): nc.setdefault(x,ec(a,b))
for a,b in G.edges(): u.plot([pos[a][0],pos[b][0]],[pos[a][1],pos[b][1]],color=ec(a,b),lw=2,zorder=1);l=abs(a-b);w.add_patch(Arc(((a+b)/2,0),l,l*.9,theta1=0,theta2=180,color=ec(a,b),lw=1.4))
for x in G: u.scatter(*pos[x],s=150,color=nc[x],zorder=2);u.text(*pos[x],str(x),ha='center',va='center',color='w',fontsize=6.5,zorder=3)
w.scatter(range(N+1),[0]*(N+1),s=20,color=[nc[x] for x in range(N+1)],zorder=3)
for x in range(0,N+1,4): w.text(x,-1.6,str(x),ha='center',fontsize=8)
w.set_xlim(-1,N+1);w.set_ylim(-2.5,N*.46+1)
for q in(u,w): q.axis('off')
u.set_title('A graceful tree with %d nodes, built from a path (blue) outwards'%(N+1),fontsize=11);w.set_title('Its linear diagram: each colour has a full range of lengths, the longest first',fontsize=11)
plt.tight_layout();plt.savefig('figures/scales.png',dpi=140)
