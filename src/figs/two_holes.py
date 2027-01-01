"""figures/two_holes.png: one part P with two holes (at two different nodes), filled by small unknown trees.
Blue: P, the same numbers in both rows. Orange fills the first hole (stretch 3), green the second (stretch 1)."""
import os
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here=os.path.dirname(os.path.abspath(__file__))
B,Or,Gr,Gy="#2a78d6","#d9622b","#1a8a5a","#444444"
# found by src/two_holes/holes2.cpp (sizes 2,2); P has 7 edges, v=0
ed=[(0,1),(0,2),(0,3),(3,4),(3,5),(5,6),(6,7)]; f=[0,11,7,10,6,1,9,4]; N=12
holes=[(1,3,-1,Or),(5,1,1,Gr)]   # node, stretch k, direction e
pos={0:(0,3),1:(-1.6,2),2:(-.4,2),3:(1,2),4:(.4,1),5:(1.8,1),6:(1.8,0),7:(1.8,-1)}
def graceful(E):
    assert len(E)==N-1 and sorted(abs(a-b) for a,b in E)==list(range(1,N))
    p=list(range(N))
    def r(x):
        while p[x]!=x: x=p[x]
        return x
    for a,b in E: assert r(a)!=r(b); p[r(a)]=r(b)
# unknown trees: edges on the numbers 0,1,2 with the joint on 0
fork=[(0,1),(0,2)]; path=[(0,2),(2,1)]
rows=[("orange: two leaves; green: a path of 3 nodes",[fork,path]),("swapped: orange a path of 3 nodes; green two leaves",[path,fork])]
fig,ax=plt.subplots(2,2,figsize=(13,8.4),gridspec_kw={"width_ratios":[1,1.6]})
for r,(title,Ts) in enumerate(rows):
    full=[(f[a],f[b],B) for a,b in ed]; q={f[i]:pos[i] for i in pos}; colour={x:B for x in f}
    for (w,k,e,h),T,side in zip(holes,Ts,(-1,1)):
        c=f[w]; num=lambda y:c+e*k*y; x0,y0=pos[w]
        for a,b in T: full.append((num(a),num(b),h))
        for y in (1,2): colour[num(y)]=h
        if T is fork: q[num(1)]=(x0+side*1.0-.35,y0-.9); q[num(2)]=(x0+side*1.0+.35,y0-.9)
        else: q[num(2)]=(x0+side*.9,y0-.5); q[num(1)]=(x0+side*.9,y0-1.5)
    graceful([x[:2] for x in full])
    colour[0]=Gy
    A=ax[r,0]
    for a,b,h in full: A.plot(*zip(q[a],q[b]),color=h,lw=2,zorder=1)
    for i,(x,y) in q.items(): A.plot(x,y,"o",ms=20,color=colour[i],zorder=3); A.text(x,y,str(i),color="w",ha="center",va="center",zorder=4)
    A.text(q[0][0]+.25,q[0][1]+.1,"v")
    for j,(w,*_) in enumerate(holes): A.text(q[f[w]][0]+(.22 if j else -.55),q[f[w]][1]+.12,"w%d"%(j+1))
    A.axis("off"); A.margins(.12); A.set_title(title,fontsize=11)
    A=ax[r,1]
    for a,b,h in full:
        a,b=sorted((a,b)); A.add_patch(Arc(((a+b)/2,0),b-a,(b-a)*.9,theta1=0,theta2=180,color=h,lw=2))
        A.text((a+b)/2,(b-a)*.45,str(b-a),ha="center",va="center",fontsize=9,bbox=dict(fc="w",ec="none",pad=.5))
    for i in range(N): A.plot(i,0,"o",ms=20,color=colour[i],zorder=3); A.text(i,0,str(i),color="w",ha="center",va="center",zorder=4)
    A.set_xlim(-.6,N-.4); A.set_ylim(-.6,5.4); A.axis("off"); A.set_title("orange: edges of length 3 and 6; green: 1 and 2",fontsize=11)
fig.tight_layout(); fig.savefig(here+"/../../figures/two_holes.png",dpi=120)
