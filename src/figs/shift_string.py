"""A labelling as a string of steps: go from the longest edge to the shortest and write how far the left end moves. Own drawing.
python3 src/figs/shift_string.py"""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, networkx as nx
from matplotlib.patches import Arc
from itertools import product
def best(T):
    n=len(T); N=n-1; b=None
    for A in product(*[range(N-l+1) for l in range(N,0,-1)]):
        s=[y-x for x,y in zip(A,A[1:])]; j=sum(t not in(0,1) for t in s)
        if b and j>=b[0]: continue
        G=nx.Graph([(a,a+l) for a,l in zip(A,range(N,0,-1))])
        if len(G)==n and nx.is_tree(G) and nx.is_isomorphic(G,T): b=(j,A,s,G)
    return b
cat=nx.Graph([(0,1),(1,2),(2,3),(1,4),(2,5),(2,6)]); sp=nx.Graph([(0,1),(1,2),(0,3),(3,4),(0,5),(5,6)])
P1={0:(0,0),1:(1,0),2:(2,0),3:(3,0),4:(1,-1),5:(1.7,-1),6:(2.3,-1)}; P2={0:(0,0),1:(0,1),2:(0,2),3:(-.9,-.6),4:(-1.8,-1.2),5:(.9,-.6),6:(1.8,-1.2)}
fig,ax=plt.subplots(2,2,figsize=(10.5,6.4),dpi=110,gridspec_kw=dict(width_ratios=[1,1.7],hspace=.35)); g,o='#5B9BD5','#F0A93B'
for r,(T,P,name) in enumerate(((cat,P1,'a caterpillar'),(sp,P2,'the 7-node spider'))):
    j,A,s,G=best(T); N=6; m=next(nx.algorithms.isomorphism.GraphMatcher(T,G).isomorphisms_iter()); inv={v:P[u] for u,v in m.items()}
    col={l:(o if i and s[i-1] not in(0,1) else g) for i,l in enumerate(range(N,0,-1))}; p,q=ax[r]
    for a,l in zip(A,range(N,0,-1)):
        box=dict(boxstyle='round,pad=.13',fc='white',ec=col[l],lw=1.2); (x,y),(z,w)=inv[a],inv[a+l]
        p.plot([x,z],[y,w],color=col[l],lw=4,zorder=1); p.text((x+z)/2,(y+w)/2,str(l),ha='center',va='center',fontsize=9,bbox=box,zorder=2)
        q.add_patch(Arc((a+l/2,0),l,l*.8,theta1=0,theta2=180,color=col[l],lw=3)); q.text(a+l/2,l*.4,str(l),ha='center',va='center',fontsize=9,bbox=box,zorder=2)
    for v in range(7):
        for c,(x,y) in ((p,inv[v]),(q,(v,0))): c.scatter(x,y,s=280,color='#DDE6EE',edgecolor='black',zorder=3); c.text(x,y,str(v),ha='center',va='center',fontsize=11,weight='bold',zorder=4)
    X,Y=zip(*P.values()); p.set_xlim(min(X)-.4,max(X)+.4); p.set_ylim(min(Y)-.4,max(Y)+.4); p.set_aspect('equal'); p.axis('off'); p.set_title(name,fontsize=12); q.set_xlim(-.4,6.4); q.set_ylim(-.95,2.8); q.axis('off')
    q.text(3,-.75,'left ends, longest edge first: '+', '.join(map(str,A))+'     steps: '+', '.join(('+' if t>0 else '')+str(t).replace('-','−') for t in s),ha='center',fontsize=11)
    print(name,'left ends',A,'steps',s,'jumps',j)
fig.suptitle('Blue: the left end stays or moves up by 1.   Orange: a jump.',fontsize=13); fig.savefig('figures/shift_string.png',bbox_inches='tight')
