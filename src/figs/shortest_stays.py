"""Star cutting where the edge of length 1 is in the rest after every cut: the spider with three legs of 2 nodes.
python3 src/figs/shortest_stays.py   (finds the labelling, re-checks it, draws figures/shortest_stays.png)"""
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from itertools import permutations
E=[(0,1),(0,2),(0,3),(1,4),(2,5),(3,6)]          # 0 the centre; 1,2,3 its neighbours; 4,5,6 the leaves
G=[E[2:3]+E[5:6],E[1:2]+E[4:5],E[0:1]+E[3:4]]     # first cut, second cut, what is left
runs=lambda s: sum(x-1 not in s for x in s)
def ok(f):
    L=lambda es:{abs(f[a]-f[b]) for a,b in es}
    if len(L(E))<6: return False
    r1,r2=L(G[1]+G[2]),L(G[2])
    return runs(r1)<=2 and runs(r2)<=2 and 1 in r1 and 1 in r2
S=[f for f in permutations(range(7)) if ok(f)]
assert S; f=S[0]; print(len(S),'labellings; drawn:',f,[sorted(abs(f[a]-f[b]) for a,b in g) for g in G])
C=['#F0A93B','#7BB662','#5B9BD5']; node={}
for i,g in enumerate(G):
    for a,b in g:
        for v in (a,b):
            if v: node[v]=C[i]
node[0]=C[2]
P={0:(0,0),1:(0,1),4:(0,2),2:(-.9,-.6),5:(-1.8,-1.2),3:(.9,-.6),6:(1.8,-1.2)}
fig,(a1,a2)=plt.subplots(1,2,figsize=(10.5,4.2),dpi=110,gridspec_kw=dict(width_ratios=[1,1.7]))
for i,g in enumerate(G):
    for u,v in g:
        l=abs(f[u]-f[v]); (x,y),(p,q)=P[u],P[v]; box=dict(boxstyle='round,pad=.15',fc='white',ec=C[i],lw=1.3)
        a1.plot([x,p],[y,q],color=C[i],lw=4,zorder=1); a1.text((x+p)/2,(y+q)/2,str(l),ha='center',va='center',fontsize=10,bbox=box,zorder=2)
        s,t=sorted((f[u],f[v])); a2.add_patch(Arc(((s+t)/2,0),t-s,(t-s)*.9,theta1=0,theta2=180,color=C[i],lw=3))
        a2.text((s+t)/2,(t-s)*.45,str(l),ha='center',va='center',fontsize=10,bbox=box,zorder=2)
for v in range(7):
    for ax,(x,y) in ((a1,P[v]),(a2,(f[v],0))):
        ax.scatter(x,y,s=330,color=node[v],edgecolor='black',zorder=3); ax.text(x,y,str(f[v]),ha='center',va='center',fontsize=11,weight='bold',zorder=4)
a1.set_xlim(-2.2,2.2); a1.set_ylim(-1.6,2.4); a1.set_aspect('equal'); a1.axis('off'); a1.set_title('the tree',fontsize=12)
a2.set_xlim(-.5,6.5); a2.set_ylim(-.5,3.1); a2.axis('off'); a2.set_title('the same tree on the number line',fontsize=12)
d=[sorted(abs(f[a]-f[b]) for a,b in g) for g in G]; j=lambda s:', '.join(map(str,sorted(s)))
fig.text(.5,-.02,f'Cut orange first: lengths left {j(d[1]+d[2])}.   Cut green next: lengths left {j(d[2])}.\nThe edge of length 1 is still there after every cut (blue).',ha='center',va='center',fontsize=12)
fig.savefig('figures/shortest_stays.png',bbox_inches='tight')
