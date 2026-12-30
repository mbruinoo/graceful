"""The four arrangements of a tip (GUESTS.md, third part) on one real 18-node tree, beside its linear diagram.
Tree and labellings from tip_example_find.py (seed 3), stored in tip_example.json; everything is re-checked here."""
import json, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Arc
H=os.path.dirname(os.path.abspath(__file__)); D=json.load(open(H+'/tip_example.json'))
C={'p0':'#5b9bd5','p1':'#f0a93b','p2':'#6fbf6f','G':'#e57373'}; Lt={'p0':'#cfe3f6','p1':'#fde3b3','p2':'#d8eed3','G':'#f4c6c3'}
n,E=D['n'],[tuple(e) for e in D['E']]; red='#c0392b'
# tree layout: spine left to right, legs down, the tip to the right
pos={}
for i,g in enumerate(D['grp']):
    for j,v in enumerate(g): pos[v]=(i,-j)
adj={v:[] for v in range(n)}
for a,b in E: adj[a].append(b); adj[b].append(a)
k=len(D['grp']); j0=[v for v in adj[D['sp'][-1]] if v in D['GN']][0]; pos[j0]=(k,0)
c=[v for v in adj[j0] if v in D['GN']][0]; pos[c]=(k+1,0)
for v,q in zip([v for v in adj[c] if v!=j0],[(k+1.7,.75),(k+2.05,0),(k+1.7,-.75)]): pos[v]=q
names=['I: root low','II: root in the lower middle','III: root in the upper middle','IV: root near the top']
fig,ax=plt.subplots(4,2,figsize=(18,17.2),gridspec_kw=dict(width_ratios=[1,1.35],wspace=.04,hspace=.10))
for r,(R,nm) in enumerate(zip(D['R'],names)):
    f={int(v):x for v,x in R['f'].items()}; b={int(v):x for v,x in R['blk'].items()}; col={int(v):x for v,x in R['col'].items()}
    assert sorted(f.values())==list(range(n)) and sorted(abs(f[a]-f[c]) for a,c in E)==list(range(1,n))
    a=ax[r,0]; root=D['sp'][0]
    for u,v in E:
        same=b[u]==b[v]
        a.plot(*zip(pos[u],pos[v]),color=C[b[u]] if same else 'black',lw=4 if same else 3,ls='-' if same else (0,(2,1.2)),zorder=1)
    for v in range(n):
        x,y=pos[v]
        if v==root: a.scatter(x,y,s=1250,color='none',edgecolor=red,lw=3.5,zorder=2)
        a.scatter(x,y,s=640,color=C[b[v]],edgecolor='black',lw=1,zorder=3)
        a.text(x,y,f[v],ha='center',va='center',fontsize=15,fontweight='bold',zorder=4)
    a.text(0,.5,'root',color=red,ha='center',fontsize=16)
    for p in R['order']:
        xs=[pos[v][0] for v in range(n) if b[v]==p]; a.text((min(xs)+max(xs))/2,-1.95,'the tip G' if p=='G' else p,ha='center',fontsize=17,color='black',bbox=dict(fc=Lt[p],ec='none',pad=4))
    a.set_xlim(-.7,k+2.5); a.set_ylim(-2.25,1.7); a.set_aspect('equal'); a.axis('off')
    a.text(-.6,1.15,f'{nm} (number {f[root]})',fontsize=20,fontweight='bold')
    a=ax[r,1]; at={x:v for v,x in f.items()}
    s=0
    while s<n:
        e=s
        while e+1<n and b[at[e+1]]==b[at[s]] and col[at[e+1]]==col[at[s]]: e+=1
        a.add_patch(Rectangle((s-.5,-1.5),e-s+1,2.1,fc=Lt[b[at[s]]],ec='white',lw=2,zorder=0)); a.text((s+e)/2,-1.15,b[at[s]],ha='center',va='center',fontsize=17); s=e+1
    for u,v in E:
        p,q=sorted((f[u],f[v])); same=b[u]==b[v]
        a.add_patch(Arc(((p+q)/2,0),q-p,(q-p)*.62,theta1=0,theta2=180,color=C[b[u]] if same else 'black',lw=3 if same else 2.6,ls='-' if same else (0,(3,1.6)),zorder=1))
    for x in range(n):
        v=at[x]
        if v==root: a.scatter(x,0,s=1000,color='none',edgecolor=red,lw=3.5,zorder=2)
        a.scatter(x,0,s=520,color=C[b[v]],edgecolor='black',lw=1,zorder=3); a.text(x,0,x,ha='center',va='center',fontsize=14,fontweight='bold',zorder=4)
    a.set_xlim(-.8,n-.2); a.set_ylim(-1.6,6.6); a.set_aspect('equal'); a.axis('off')
fig.suptitle('One tree of 18 nodes, cut and stacked in four ways',fontsize=26,y=.925)
fig.text(.5,.045,'Left: the tree. Right: the same labelling as a linear diagram. Same colour, same piece; dotted black edges join two pieces.\n'
 'On the right, each piece fills one block at each end, working inward, and its arcs form one band of lengths.\n'
 'So "low" in the bar means near the two outer ends of the line, and "high" means near its middle.',ha='center',fontsize=18)
fig.savefig(H+'/../../figures/guests_tip_example.png',dpi=95,bbox_inches='tight',facecolor='white')
