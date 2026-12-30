"""The branches whose root cannot be 0 when everything below it is still free (to 12 nodes): two stars on one node, on a stem. python3 src/figs/zero_exceptions.py"""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt, networkx as nx
from matplotlib.patches import Arc
from itertools import permutations
fig,ax=plt.subplots(1,3,figsize=(13,4.6),dpi=105,gridspec_kw=dict(width_ratios=[1,1,1.7])); b,o,g='#5B9BD5','#F0A93B','#DDE6EE'
def two(a,stem,t):
    y=0
    for i in range(stem): a.plot([0,0],[-i,-i-1],color='#777',lw=2,zorder=1); a.scatter(0,-i,s=300,color=o if i==0 else g,edgecolor='black',zorder=2)
    y=-stem; a.scatter(0,y,s=300,color=o if stem==0 else g,edgecolor='black',zorder=2)
    for x,xs in ((-.9,(-1.35,-.45)),(.9,(.9,))):
        a.plot([0,x],[y,y-1],color='#777',lw=2,zorder=1); a.scatter(x,y-1,s=300,color=b,edgecolor='black',zorder=2)
        for z in xs: a.plot([x,z],[y-1,y-2],color='#777',lw=2,zorder=1); a.scatter(z,y-2,s=300,color=b,edgecolor='black',zorder=2)
    a.set_title(t,fontsize=12); a.set_xlim(-2,2); a.set_ylim(-4.5,.5); a.set_aspect('equal'); a.axis('off')
two(ax[0],0,'two stars: the orange node\ncannot be 0'); two(ax[1],2,'the same on a stem:\nstill cannot be 0')
E=[(0,1),(1,2),(1,3),(0,4),(4,5)]; best=None
for p in permutations(range(6)):
    if len({abs(p[a]-p[c]) for a,c in E})==5: assert p[0]!=0 and p[0]!=5; best=best or p
c=ax[2]; print(best)
for u,v in E: x,y=best[u],best[v]; l=abs(x-y); c.add_patch(Arc(((x+y)/2,0),l,l*.95,theta1=0,theta2=180,color=b,lw=2.5)); c.text((x+y)/2,l*.475,str(l),ha='center',va='center',fontsize=10,bbox=dict(boxstyle='round,pad=.12',fc='white',ec=b))
for v in range(6): c.scatter(best[v],0,s=420,color=o if v==0 else b,edgecolor='black',zorder=3); c.text(best[v],0,str(best[v]),ha='center',va='center',fontsize=12,weight='bold',zorder=4)
c.set_xlim(-.5,5.5); c.set_ylim(-.6,2.9); c.set_aspect('equal'); c.axis('off'); c.set_title('the left tree does have graceful labellings,\nbut never with the orange node at 0 (or 5)',fontsize=12)
fig.tight_layout(); fig.savefig('figures/zero_exceptions.png',bbox_inches='tight')
