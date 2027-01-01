"""figures/coarse_tree.png: four pieces of 5 nodes (two different shapes), the coarse tree, and the linear diagram. Re-checks the labelling."""
import sys,os
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here+"/../coarse")
from check import good
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
Q=["#2a78d6","#d9622b","#3a9a5b","#8a56b8"];K="#222222";s,x,m=5,3,4
path=[(0,4),(4,1),(1,3),(3,2)]                 # path of 5 nodes, numbers 0 4 1 3 2
fork=[(0,4),(0,3),(3,1),(3,2)]                 # node 3 with leaves 1, 2 and the way 3-0-4
for P in(path,fork): assert good(P,5) and all(min(e)<x<=max(e) for e in P)
pieces=[path,fork,path,fork]                   # by coarse label 0..3
coarse=[(0,3),(0,2),(2,1)]; joint=[3,0,2]      # the number both joint nodes carry inside their own pieces
assert good(coarse,4)
N=lambda g,i:g*s+i if i<x else (m-1-g)*s+i
E=[(N(g,a),N(g,b),Q[g],2) for g in range(m) for a,b in pieces[g]]+[(N(g,i),N(h,i),K,3) for (g,h),i in zip(coarse,joint)]
assert good([e[:2] for e in E],20); own={N(g,i):g for g in range(m) for i in range(s)}
# tree drawing: each piece in its own corner
pp={0:(0,0),4:(1,0),1:(2,0),3:(3,0),2:(4,0)};ff={4:(0,0),0:(1,0),3:(2,0),1:(3,.55),2:(3,-.55)}
at={};off={0:(0,1.5),3:(4.2,3),2:(-.2,0),1:(5.1,-.55)}
for g in range(m):
    for i,(a,b) in (pp if g%2==0 else ff).items():
        at[N(g,i)]=(off[g][0]+(3-a if g==1 else a),off[g][1]+b)
fig=plt.figure(figsize=(13.5,10));gs=fig.add_gridspec(2,2,width_ratios=[2.2,1],height_ratios=[1,1.35])
A=fig.add_subplot(gs[0,0]);C=fig.add_subplot(gs[0,1]);L=fig.add_subplot(gs[1,:])
for a,b,c,w in E:A.plot(*zip(at[a],at[b]),color=c,lw=w,zorder=1)
for i,p in at.items():A.plot(*p,"o",ms=21,color=Q[own[i]],zorder=3);A.text(*p,str(i),color="w",ha="center",va="center",zorder=4)
A.axis("off");A.margins(.06);A.set_title("the tree: four pieces of 5 nodes, black edges join them",fontsize=12)
cp={3:(0,1),0:(0,0),2:(1,0),1:(1,1)}
for a,b in coarse:C.plot(*zip(cp[a],cp[b]),color=K,lw=3,zorder=1);C.text((cp[a][0]+cp[b][0])/2,(cp[a][1]+cp[b][1])/2,str(abs(a-b)),ha="center",va="center",bbox=dict(fc="w",ec="none"))
for g,p in cp.items():C.plot(*p,"o",ms=34,color=Q[g],zorder=3);C.text(*p,str(g),color="w",ha="center",va="center",fontsize=14,zorder=4)
C.set_xlim(-.5,1.5);C.set_ylim(-.4,1.4);C.axis("off");C.set_title("the coarse tree: any graceful labelling",fontsize=12)
for a,b,c,w in E:
    a,b=sorted((a,b));L.add_patch(Arc(((a+b)/2,0),b-a,(b-a)*.9,theta1=0,theta2=180,color=c,lw=w,zorder=2 if c==K else 1))
    L.text((a+b)/2,(b-a)*.45,str(b-a),ha="center",va="center",fontsize=9,color=c,fontweight="bold" if c==K else None,bbox=dict(fc="w",ec="none",pad=.5))
for i in range(20):L.plot(i,0,"o",ms=20,color=Q[own[i]],zorder=3);L.text(i,0,str(i),color="w",ha="center",va="center",zorder=4)
for g in range(1,4):L.plot([g*s-.5]*2,[-.8,.8],color="#999999",ls=":")
L.set_xlim(-.7,19.7);L.set_ylim(-.9,9);L.axis("off");L.set_title("linear diagram: black lengths are 5, 10, 15 (5 times the coarse lengths); the pieces use all the others",fontsize=12)
fig.tight_layout();fig.savefig(here+"/../../figures/coarse_tree.png",dpi=110);print(sorted(abs(e[0]-e[1]) for e in E))
