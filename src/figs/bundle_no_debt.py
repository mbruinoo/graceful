"""A bundle of 2k+1 equal pieces that leaves no debt in exact numbers (Bell and Cummins 2019, Theorem 3.1, k = 1). Own drawing."""
import sys; sys.path.insert(0,'src/lit')
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from graceful_pairings import glue,graceful,gracious,P2
E,f=glue([P2]*3,[(0,1)]); assert graceful(E,f) and gracious(E,f)
pos={0:(0,0),('G',1):(0,-1)}
for i,(x,y) in zip((-1,0,1),((-1,.35),(0,1),(1,.35))): pos[i,2]=(x,y); pos[i,1]=(2*x,2*y)
b,o='#5B9BD5','#F0A93B'; rest={0,('G',1)}
fig,(p,q)=plt.subplots(1,2,figsize=(10.8,4),dpi=110,gridspec_kw=dict(width_ratios=[1,1.7]))
for u,v in E:
    l=abs(f[u]-f[v]); c=b if {u,v}<=rest else o; box=dict(boxstyle='round,pad=.13',fc='white',ec=c,lw=1.2); (x,y),(z,w)=pos[u],pos[v]
    p.plot([x,z],[y,w],color=c,lw=4,zorder=1); p.text((x+z)/2,(y+w)/2,str(l),ha='center',va='center',fontsize=9,bbox=box,zorder=2)
    s,t=sorted((f[u],f[v])); q.add_patch(Arc(((s+t)/2,0),t-s,(t-s)*.85,theta1=0,theta2=180,color=c,lw=3)); q.text((s+t)/2,(t-s)*.425,str(l),ha='center',va='center',fontsize=9,bbox=box,zorder=2)
for v,n in f.items():
    for ax,(x,y) in ((p,pos[v]),(q,(n,0))):
        ax.scatter(x,y,s=300,color=b if v in rest else o,edgecolor='black',zorder=3); ax.text(x,y,str(n),ha='center',va='center',fontsize=11,weight='bold',zorder=4)
p.set_xlim(-2.4,2.4); p.set_ylim(-1.4,2.3); p.set_aspect('equal'); p.axis('off'); q.set_xlim(-.5,7.5); q.set_ylim(-.5,3.4); q.axis('off')
p.set_title('three equal legs (orange) on a rest (blue)',fontsize=12); q.set_title('the same tree on the number line',fontsize=12)
B=sorted(abs(f[u]-f[v]) for u,v in E if not {u,v}<=rest); assert B==list(range(2,8))
fig.text(.5,0,'Orange uses the lengths 2 to 7 and the numbers 2 to 7. Blue is left with 0, 1 and length 1:\na complete puzzle of its own. Cutting all three legs at once leaves nothing owed.',ha='center',va='center',fontsize=12)
fig.savefig('figures/bundle_no_debt.png',bbox_inches='tight')
