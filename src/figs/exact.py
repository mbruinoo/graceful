# Picture for src/blurred/TWO_STARS.md: the finish on a real tree of 15 nodes, and the strip. Re-checks the labelling.
import os,numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Polygon,Arc
M=14; u,v,a=0,14,9
E={'core':[(0,14),(14,9)],'cherry':[(9,2),(9,7)],'u':[(0,k) for k in(12,1,13,4,10)],'v':[(14,k) for k in(5,3,11,6,8)]}
al=[e for k in E for e in E[k]]; assert sorted(abs(x-y) for x,y in al)==list(range(1,15)) and sorted({x for e in al for x in e})==list(range(15)) and len(al)==14
C={'core':'#333333','cherry':'#d1495b','u':'#2a6fbb','v':'#e0912f'}
f,ax=plt.subplots(1,3,figsize=(17,5.6),gridspec_kw=dict(width_ratios=[1,1.5,1]))
P={0:(-1.5,0),14:(1.5,0),9:(1.5,-1.7),2:(.8,-2.9),7:(2.2,-2.9)}
for i,k in enumerate((12,1,13,4,10)): t=np.pi*(.55+.22*i); P[k]=(-1.5+1.35*np.cos(t),1.35*np.sin(t))
for i,k in enumerate((5,3,11,6,8)): t=np.pi*(.6-.2*i); P[k]=(1.5+1.35*np.cos(t),1.35*np.sin(t))
A=ax[0]
for k in E:
    for x,y in E[k]: A.plot(*zip(P[x],P[y]),color=C[k],lw=2,zorder=1)
for k,(x,y) in P.items():
    A.scatter(x,y,s=420,color='white',edgecolor='k',zorder=2); A.text(x,y,k,ha='center',va='center',zorder=3)
A.text(-1.5,-.5,'u',ha='center',style='italic'); A.text(1.05,-.45,'v',style='italic'); A.set_aspect('equal'); A.axis('off'); A.set_title('A tree on 15 nodes, numbered gracefully')
A=ax[1]
for k in E:
    for x,y in E[k]:
        d=abs(x-y); A.add_patch(Arc(((x+y)/2,0),d,d*.9,theta1=0,theta2=180,color=C[k],lw=2))
for k in range(15): A.scatter(k,0,s=300,color='white',edgecolor='k',zorder=2); A.text(k,0,k,ha='center',va='center',zorder=3)
A.set_xlim(-.7,14.7); A.set_ylim(-1.9,6.6); A.axis('off'); A.set_title('The same tree on the line')
A.text(7,-1.0,'red: 2 + 7 = 9, so the leaves 2 and 7 of node 9 have lengths 7 and 2\nblue: a leaf of 0 has length = number     orange: a leaf of 14 has length = 14 − number',ha='center',va='center',fontsize=10)
A=ax[2]; w=.16
A.add_patch(Polygon([(0,1),(0,1-w),(1-w,0),(1,0),(1,w),(w,1)],color='#9db9d6')); A.plot([0,1],[1,0],'k:',lw=1)
A.set_xlim(0,1); A.set_ylim(0,1); A.set_aspect('equal'); A.set_xticks([0,1],['0','M']); A.set_yticks([0,1],['0','M'])
A.set_xlabel('number of one end'); A.set_ylabel('number of the other end'); A.set_title('Where the edges of the rest go: a strip.\nThe two cut corners are made up by the leaves of u and v')
plt.tight_layout(); plt.savefig(os.path.join(os.path.dirname(__file__),'../../figures/exact.png'),dpi=110)
