"""Few inner nodes: all inner nodes 0, the leaves take what is missing (sums mod 5). Counts asserted before drawing."""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from collections import Counter
from math import cos,sin,pi
inner=[(0,0),(4.2,0),(8.4,0)]; leaves=[5,3,4]; nums=[1,2,3,4,1, 2,3,4, 1,2,3,4]
assert Counter([0]*3+nums)==Counter({r:3 for r in range(5)})
assert Counter([0]*2+nums)==Counter({0:2,1:3,2:3,3:3,4:3})
C={0:'#555555',1:'#1f77b4',2:'#d95f02',3:'#2ca02c',4:'#9467bd'}
fig,ax=plt.subplots(figsize=(11,5)); j=0
for a,b in zip(inner,inner[1:]):
    ax.plot([a[0],b[0]],[a[1],b[1]],color=C[0],lw=3,zorder=1); ax.text((a[0]+b[0])/2,.18,'0',ha='center',fontsize=13)
span={0:(70,290),1:(30,150),2:(-110,110)}
for v,(x,y) in enumerate(inner):
    lo,hi=span[v]; L=leaves[v]
    for t in range(L):
        th=(lo+(hi-lo)*t/(L-1))*pi/180; X,Y=x+1.7*cos(th),y+1.7*sin(th); r=nums[j]; j+=1
        ax.plot([x,X],[y,Y],color=C[r],lw=3,zorder=1); ax.scatter([X],[Y],s=520,color=C[r],zorder=2); ax.text(X,Y,str(r),color='w',ha='center',va='center',fontsize=14,zorder=3)
    ax.scatter([x],[y],s=620,color=C[0],zorder=2); ax.text(x,y,'0',color='w',ha='center',va='center',fontsize=15,zorder=3)
ax.text(4.2,2.75,'Every inner node gets 0, so each edge to a leaf has the leaf\'s own number as its sum (mod 5)',ha='center',fontsize=13)
ax.text(4.2,-2.45,'Nodes: 0, 1, 2, 3, 4 three times each.  Edges: 0 twice, 1, 2, 3, 4 three times each.',ha='center',fontsize=13)
ax.set_xlim(-2.4,10.8); ax.set_ylim(-2.8,3.1); ax.set_aspect('equal'); ax.axis('off')
fig.savefig('figures/inner_zero.png',dpi=120,bbox_inches='tight')
