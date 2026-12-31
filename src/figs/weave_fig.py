"""figures/weave.png: a small tree built in rows of 5: fan, one row with a branch node, one leaf in the next row, mirrored fan.  Re-checks the labelling."""
import random,itertools;import networkx as nx
import matplotlib;matplotlib.use('Agg');import matplotlib.pyplot as plt
from matplotlib.patches import Arc
w,q=5,2;P=[p for p in itertools.permutations(range(w)) if sorted(x+p[x] for x in range(w))==list(range(q,3*q+1))]
rot=[(x+q)%w for x in range(w)];R=random.Random(3)
def fan():
    A=[0,0];lay=[];E=[]
    for i in range(2*q+1): lay.append((i%2,A[i%2],i+1));A[i%2]+=i+1
    for h in range(1,q+1):
        a,b,c=(lay[2*h-2+i][1] for i in range(3))
        for i in range(h): E+=[(a+h-1+i,b+i),(a+i,b+h+i),(c+h+1+i,b+i),(c+i,b+h+i)]
    return E,lay
F,lay=fan();best=None
for t in range(20000):
    rows=[(s,a,n) for s,a,n in lay];E=[((0,x),(1,y)) for x,y in F];side=0;A=[4,6]
    def stage(ed,size,nxt):
        global side
        for p,y in ed:E.append(((side,A[side]+p),(1-side,A[1-side]+y)))
        A[side]+=size;side=1-side;rows.append((side,A[side],nxt))
    for _ in range(R.choice([0,1])): p=R.choice(P);stage([(x,p[x]) for x in range(w)],w,w)
    br=(side,A[side]+q);stage([(x,rot[x]) for x in range(w)]+[(q,w)],w,w+1);lf=(side,A[side])
    p=R.choice(P);stage([(x+1,p[x]) for x in range(w)],w+1,w)
    for _ in range(R.choice([0,1])): p=R.choice(P);stage([(x,p[x]) for x in range(w)],w,w)
    sd=side;a,b=A[sd]+q*q+2*q,A[1-sd]+q*(q+1)-1
    E+=[((sd,a-x),(1-sd,b-y)) for x,y in F]
    for s,st,n in lay[-2::-1]: rows.append((sd if s==0 else 1-sd,(a if s==0 else b)-(st+n-1),n))
    N=len(E);f=lambda z:z[1] if z[0]==0 else N-z[1];G=nx.Graph([(f(u),f(v)) for u,v in E])
    if nx.is_tree(G) and sum(d==1 for _,d in G.degree())==3:
        B=f(br);H=G.copy();H.remove_node(B);l=sorted(len(c) for c in nx.connected_components(H))
        if l[0]>=8 and (best is None or l[0]>best[0]): best=(l[0],G,rows,B,N,l,f)
_,G,rows,B,N,l,f=best
assert sorted(G)==list(range(N+1)) and sorted(abs(a-b) for a,b in G.edges())==list(range(1,N+1));print('tree of',N+1,'nodes, three legs of',l,'nodes, branch node',B,'leaves',[x for x in G if G.degree(x)==1])
H=G.copy();H.remove_node(B);col={B:'#222222'}
for c,k in zip(sorted(nx.connected_components(H),key=min),('#d9822b','#2f7f6f','#8a5fb0')):
    for x in c: col[x]=k
ec=lambda a,b:col[a] if a!=B else col[b]
fig,(u,v,z)=plt.subplots(1,3,figsize=(19,8.5),gridspec_kw={'width_ratios':[1,1.1,1.6]})
pos={}
for i,(s,a,n) in enumerate(rows):
    for r in range(n): pos[f((s,a+r))]=(r-(n-1)/2,-i)
assert set(pos)==set(G)
for a,b in G.edges(): u.plot(*zip(pos[a],pos[b]),color=ec(a,b),lw=2,zorder=1);assert abs(pos[a][1]-pos[b][1])==1
for x in G: big=G.degree(x)!=2;u.scatter(*pos[x],s=230 if big else 150,color=col[x],edgecolor='k' if big else 'none',lw=2,zorder=2);u.text(*pos[x],str(x),color='w',fontsize=7,ha='center',va='center',zorder=3)
u.set_title('In rows: every edge joins neighbouring rows.\nFan, rows of 5, mirrored fan',fontsize=12)
pt=nx.kamada_kawai_layout(G)
for a,b in G.edges():
    v.plot(*zip(pt[a],pt[b]),color=ec(a,b),lw=2.2,zorder=1);d=abs(a-b);z.add_patch(Arc(((a+b)/2,0),d,d*.95,theta1=0,theta2=180,color=ec(a,b),lw=1.5))
for x in G: big=G.degree(x)!=2;v.scatter(*pt[x],s=170,color=col[x],edgecolor='k' if big else 'none',lw=2,zorder=2);v.text(*pt[x],str(x),color='w',fontsize=7,ha='center',va='center',zorder=3);z.scatter(x,0,s=18,color=col[x],zorder=3)
v.set_title('The same tree: three legs of %d, %d and %d nodes'%tuple(l),fontsize=12);z.set_title('Its linear diagram: nodes 0 to %d, every length from 1 to %d once'%(N,N),fontsize=12)
z.set_xlim(-1,N+1);z.set_ylim(-1.5,N*.49)
for s in range(0,N+1,5): z.text(s,-1.2,str(s),ha='center',fontsize=8)
[x.axis('off') for x in(u,v,z)];plt.tight_layout();plt.savefig('figures/weave.png',dpi=120)
