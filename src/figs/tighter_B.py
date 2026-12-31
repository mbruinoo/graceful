"""figures/tighter_B.png: one small tree numbered by reader B's program (notes/proofs/check_tighter_B)."""
import os, random, math
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here=os.path.dirname(os.path.abspath(__file__)); root=os.path.join(here,'..','..')
exec(open(os.path.join(root,'notes','proofs','check_tighter_B','check.py')).read().split("{'small':mode_small")[0])
random.seed(4)
ps=[0,1,2, 0,4,4, 0,7,8, 0, 0, 11,11,11]      # one centre, three branches of 3, one leaf, a branch of 4
n,adj=fromparents(ps)
lab,I=recipe(n,adj,4,1)
par=I['par']
colour={}
pal=['#1b9e77','#d95f02','#7570b3','#e7298a','#66a61e','#e6ab02']
for i,p in enumerate(I['pieces']):
    for x in p[2]: colour[x]=pal[i%len(pal)]
nc=lambda v:'black' if I['cut'][v] else colour[v]
chosen={frozenset((p[0],p[1])) for p in I['pieces']}
pos={0:(0,0)}
def layout(v,x0,x1,d,pa):
    ch=[w for w in adj[v] if w!=pa]
    size=lambda w,u:1+sum(size(z,w) for z in adj[w] if z!=u)
    tot=sum(size(w,v) for w in ch); x=x0
    for w in ch:
        dx=(x1-x0)*size(w,v)/tot; pos[w]=(x+dx/2,-d); layout(w,x,x+dx,d+1,v); x+=dx
layout(0,0,14,1,-1); pos[0]=(7,0)
fig,(a,b)=plt.subplots(1,2,figsize=(13,4.6),gridspec_kw={'width_ratios':[1,1.7]})
for v in range(1,n):
    u=par[v]; e=frozenset((u,v))
    col=colour.get(v if v in colour else u,'black')
    ls='--' if e in chosen else '-'
    a.plot([pos[u][0],pos[v][0]],[pos[u][1],pos[v][1]],color=col,ls=ls,zorder=1)
    l,r=sorted((lab[u],lab[v]))
    b.add_patch(Arc(((l+r)/2,0),r-l,(r-l)*0.9,theta1=0,theta2=180,color=col,ls=ls,lw=1.5))
for v in range(n):
    a.scatter(*pos[v],s=330,color=nc(v),zorder=2); a.text(*pos[v],str(lab[v]),color='white',ha='center',va='center',zorder=3,fontsize=9)
    b.scatter(lab[v],0,s=250,color=nc(v),zorder=2); b.text(lab[v],0,str(lab[v]),color='white',ha='center',va='center',zorder=3,fontsize=8)
a.axis('off'); b.axis('off'); b.set_xlim(-.7,n-.3); b.set_ylim(-.8,(n-1)*0.46)
ls_=sorted(abs(lab[v]-lab[par[v]]) for v in range(1,n))
a.set_title('%d nodes: cut node black, chosen edges dashed'%n)
b.set_title('linear diagram; lengths, sorted: '+' '.join(map(str,ls_)),fontsize=10)
plt.tight_layout(); plt.savefig(os.path.join(root,'figures','tighter_B.png'),dpi=150)
print(ls_,len(I['pieces']),I['sig'],[I['cut'][v] for v in range(n)].count(True))
