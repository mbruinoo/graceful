"""Picture for src/stardebt/SLICE2.md: the 16-node tree on which "length 1 stays" fails, with a labelling obeying Rule S.
Run from the repository root: python3 src/figs/stardebt_slice.py"""
import sys, networkx as nx, matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
sys.path.insert(0,'src/stardebt'); sys.argv=['x','x']
exec(open('src/stardebt/slicesat.py').read().split('def one(')[0])
E=[(0,5),(0,9),(0,13),(1,0),(1,2),(2,3),(2,4),(5,6),(6,7),(6,8),(9,10),(10,11),(10,12),(13,14),(13,15)]
adj=mk(E)
for seq in job_every.__globals__['orders'](adj) if False else orders(adj):
    r,f=solve(adj,seq)
    if r: break
col=['#d1495b','#2a78c4','#2e9e6b','#c98a00','#777777','#444444']
step={}
for t,(c,L) in enumerate(seq):
    for v in [c]+L: step[v]=t
ec=lambda a,b: col[min(step.get(a,len(seq)),step.get(b,len(seq)))]
T=nx.Graph(E); pos=nx.kamada_kawai_layout(T)
fig,(a1,a2)=plt.subplots(2,1,figsize=(11,9),gridspec_kw=dict(height_ratios=[1.1,1]))
for a,b in E: a1.plot(*zip(pos[a],pos[b]),color=ec(a,b),lw=2.5,zorder=1)
for v in T:
    a1.scatter(*pos[v],s=420,color=col[step.get(v,len(seq))],zorder=2)
    a1.text(*pos[v],str(f[v]),color='white',ha='center',va='center',fontsize=10,zorder=3)
a1.axis('off'); a1.set_aspect('equal')
a1.set_title('16 nodes: a graceful labelling obeying Rule S. Cuts in the order '+', '.join(n for n,_ in zip(['red','blue','green','yellow'],seq))+'; grey is what is left.',fontsize=11)
for a,b in E:
    x,y=sorted((f[a],f[b])); a2.add_patch(Arc(((x+y)/2,0),y-x,(y-x),theta1=0,theta2=180,color=ec(a,b),lw=2))
for v in T:
    a2.scatter(f[v],0,s=200,color=col[step.get(v,len(seq))],zorder=2); a2.text(f[v],-.9,str(f[v]),ha='center',fontsize=9)
a2.set_xlim(-.7,15.7); a2.set_ylim(-1.5,8); a2.set_aspect('equal'); a2.axis('off')
a2.set_title('the same labelling as a linear diagram',fontsize=11)
plt.tight_layout(); plt.savefig('figures/stardebt_slice.png',dpi=160)
left=set(range(16))
for c,L in seq:
    left-=set(L)|{c}
    print('cut centre',f[c],'leaves',sorted(f[w] for w in L),'lengths left',sorted(abs(f[a]-f[b]) for a,b in E if a in left and b in left))
