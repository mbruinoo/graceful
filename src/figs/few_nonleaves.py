"""figures/few_nonleaves.png: Lemma 1 of notes/proofs/few_nonleaves_number_B.md on a tree of 16 nodes.
Blue: the rest, 8 nodes, whose positive numbers and whose lengths are the same set. Orange: the pile at 0, which fills the gaps."""
import os
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
here=os.path.dirname(os.path.abspath(__file__))
Bl,Or="#2a78d6","#d9622b"
rest=[(0,12),(12,3),(3,9),(9,6),(0,5),(5,1),(5,4)]      # path of three below 12 with x = 3; pair 1, 4 below 5
N=15; num={x for e in rest for x in e}-{0}; ln=sorted(abs(a-b) for a,b in rest)
assert ln==sorted(num)==[1,3,4,5,6,9,12]                 # same set, with gaps
pile=[(0,x) for x in range(1,N+1) if x not in num]; assert [b for _,b in pile]==[2,7,8,10,11,13,14,15]
E=[(a,b,Bl) for a,b in rest]+[(a,b,Or) for a,b in pile]
assert sorted(abs(a-b) for a,b,_ in E)==list(range(1,N+1)) and sorted({x for a,b,_ in E for x in (a,b)})==list(range(N+1))
reach={0}
for _ in E: reach|={b for a,b,_ in E if a in reach}|{a for a,b,_ in E if b in reach}
assert len(reach)==N+1==len(E)+1                          # connected, so a tree
col={b:c for a,b,c in E}; col[0]="#222222"
fig,ax=plt.subplots(1,2,figsize=(17,7.6),gridspec_kw={"width_ratios":[1,1.55]})
A=ax[0]; pos={0:(0,0),12:(1.5,1.1),3:(3,1.1),9:(4.5,1.1),6:(6,1.1),5:(1.5,-1.1),1:(3.1,-.5),4:(3.1,-1.7)}
import math
for i,(_,x) in enumerate(pile): t=math.radians(100+i*160/7); pos[x]=(2.5*math.cos(t),2.5*math.sin(t))
for a,b,c in E:
    (x0,y0),(x1,y1)=pos[a],pos[b]; A.plot([x0,x1],[y0,y1],color=c,lw=2.2,zorder=1); f=.62 if c==Or else .5
    A.text(x0+(x1-x0)*f,y0+(y1-y0)*f,str(abs(a-b)),color=c,fontsize=12,ha="center",va="center",bbox=dict(fc="w",ec="none",pad=1.2),zorder=2)
for x,(u,v) in pos.items(): A.plot(u,v,"o",ms=25,color=col[x],zorder=3); A.text(u,v,str(x),color="w",ha="center",va="center",fontsize=13,zorder=4)
A.text(4.3,2.3,"the rest: numbers and lengths\nare both 1, 3, 4, 5, 6, 9, 12",color=Bl,fontsize=13,ha="center")
A.text(-1.2,-3.5,"the pile at 0: one leaf on each missing number,\n2, 7, 8, 10, 11, 13, 14, 15",color=Or,fontsize=13,ha="left",va="center")
A.set_xlim(-3,7); A.set_ylim(-4,3.1); A.set_aspect("equal"); A.axis("off"); A.set_title("The tree. In the nodes: numbers. At the edges: lengths",fontsize=14)
A=ax[1]
for a,b,c in E:
    a,b=sorted((a,b)); A.add_patch(Arc(((a+b)/2,0),b-a,(b-a)*.95,theta1=0,theta2=180,color=c,lw=2.2 if c==Bl else 1.6,zorder=2 if c==Bl else 1))
for x in range(N+1): A.plot(x,0,"o",ms=22,color=col[x],zorder=3); A.text(x,0,str(x),color="w",ha="center",va="center",fontsize=12,zorder=4)
A.set_xlim(-.7,N+.7); A.set_ylim(-1,7.8); A.axis("off"); A.set_title("The same tree as a linear diagram: an edge from 0 to x has length x",fontsize=14)
fig.tight_layout(); fig.savefig(here+"/../../figures/few_nonleaves.png",dpi=90)
print("ok: graceful,",N+1,"nodes")
