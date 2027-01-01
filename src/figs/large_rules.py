"""figures/large_rules.png: a hole with k=3. Blue: the explicit part P. Orange: an unknown tree, here in two different labellings."""
import sys,os,random
here=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,here+"/../large_rules")
from glue import hole,graceful
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
B,Or,Gy="#2a78d6","#d9622b","#444444"
# P: v=0 with leaf 1, leg 2-3, and node w=4 below v carrying a leaf 5, and a child 6 with leaf 7
ed=[(0,1),(0,2),(2,3),(0,4),(4,5),(4,6),(6,7)]; adj=[[] for _ in range(8)]
for a,b in ed: adj[a].append(b);adj[b].append(a)
f,k,c,e=hole(adj,0,4,3,3,random.Random(5)); n=11; print(f,k,c,e)
T=[("joint, x, y, z: star at x",[(0,3),(3,1),(3,2)]),("the same tree, other numbers",None)]
L=[[(0,3),(3,1),(3,2)],[(0,2),(0,3),(0,1)]]
# two different trees in the same hole
fig,ax=plt.subplots(2,2,figsize=(13,7.6),gridspec_kw={"width_ratios":[1,1.35]})
pos={0:(0,3),1:(-1.6,2),2:(-.6,2),3:(-.6,1),4:(1,2),5:(.2,1),6:(.9,1),7:(.9,0)}
for r,E in enumerate(L):
    full=[(f[a],f[b],B) for a,b in ed]+[(c+e*k*a,c+e*k*b,Or) for a,b in E]; assert graceful([x[:2] for x in full],n)
    q={f[i]:p for i,p in pos.items()}; num=lambda x:c+e*k*x
    if r==0: q.update({num(3):(2,1),num(1):(1.6,0),num(2):(2.4,0)})
    else: q.update({num(1):(1.6,1),num(2):(2.3,1),num(3):(3,1)})
    col=lambda i:Gy if i in(0,c) else (B if i in [f[j] for j in pos] else Or)
    A=ax[r,0]
    for a,b,h in full: A.plot(*zip(q[a],q[b]),color=h,lw=2,zorder=1)
    for i,(x,y) in q.items(): A.plot(x,y,"o",ms=20,color=col(i),zorder=3);A.text(x,y,str(i),color="w",ha="center",va="center",zorder=4)
    A.text(*[q[0][0]+.22,q[0][1]+.1],"v");A.text(q[c][0]+.22,q[c][1]+.1,"w");A.axis("off");A.margins(.12)
    A.set_title("unknown part: "+("a fork" if r==0 else "three leaves"),fontsize=12)
    A=ax[r,1]
    for a,b,h in full:
        a,b=sorted((a,b));A.add_patch(Arc(((a+b)/2,0),b-a,(b-a)*.9,theta1=0,theta2=180,color=h,lw=2));A.text((a+b)/2,(b-a)*.45,str(b-a),ha="center",va="center",fontsize=9,bbox=dict(fc="w",ec="none",pad=.5))
    for i in range(n): A.plot(i,0,"o",ms=20,color=col(i),zorder=3);A.text(i,0,str(i),color="w",ha="center",va="center",zorder=4)
    A.set_xlim(-.6,n-.4);A.set_ylim(-.6,5);A.axis("off");A.set_title("orange lengths are always 3, 6, 9",fontsize=11)
fig.tight_layout();fig.savefig(here+"/../../figures/large_rules.png",dpi=120)
