# One pinned alpha-labelling drawn twice (arcs; dots in a rectangle, one on each slanted line), and how many places each
# length has on the line and round a circle. The labelling was found by src/rainbow/switch.cpp (alpha 12 5 1 2, k=1).
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
p,q=7,5; n=12
raw="0,1,1,0 0,1,1,1 1,0,0,4 1,0,0,0 0,4,1,4 0,4,1,3 1,4,0,6 1,4,0,5 1,1,0,2 1,3,0,3 0,3,1,2"
num=lambda s,x: p-1-x if s==0 else p+x
E=[]
for t in raw.split():
    a,b,c,d=map(int,t.split(",")); E.append(tuple(sorted((num(a,b),num(c,d)))))
assert sorted(j-i for i,j in E)==list(range(1,n)); assert len({x for e in E for x in e})==n
v=num(0,1); cm=plt.get_cmap("turbo"); col=lambda d: cm(.06+.88*(d-1)/(n-2))
f,ax=plt.subplots(1,3,figsize=(17,5.2),gridspec_kw={"width_ratios":[1.35,1.05,1]})
A=ax[0]
for i,j in E: A.add_patch(Arc(((i+j)/2,0),j-i,(j-i)*.95,theta1=0,theta2=180,color=col(j-i),lw=2.4))
for i in range(n):
    A.scatter(i,0,s=430,color="#c0392b" if i==v else "#333",zorder=3); A.text(i,0,str(i),color="w",ha="center",va="center",weight="bold",zorder=4)
A.axvline(p-.5,ls=":",color="#888",ymin=.02,ymax=.98); A.set_xlim(-.6,n-.4); A.set_ylim(-.6,5.6); A.set_aspect("equal"); A.axis("off")
A.set_title("A tree with 12 nodes: every length 1 to 11 once,\nevery arc above the dotted gap. The red node was told to stand on 5.",fontsize=11)
B=ax[1]
for d in range(1,n):
    pts=[(i,i+d) for i in range(p) if p<=i+d<n]; B.plot([x for x,y in pts],[y for x,y in pts],color=col(d),lw=1.3,alpha=.6)
for i in range(p):
    for j in range(p,n): B.scatter(i,j,s=14,color="#bbb",zorder=2)
for i,j in E: B.scatter(i,j,s=190,color=col(j-i),edgecolor="k",zorder=3); B.text(i,j,str(j-i),ha="center",va="center",fontsize=8,weight="bold",color="w",zorder=4)
B.set_xticks(range(p)); B.set_yticks(range(p,n)); B.get_xticklabels()[v].set_color("#c0392b"); B.set_xlabel("number of the left end"); B.set_ylabel("number of the right end"); B.set_aspect("equal")
B.set_title("The same arcs as dots: one on each slanted line.\nTwo corners have a single place: lengths 1 and 11.",fontsize=11)
for s in B.spines.values(): s.set_visible(False)
C=ax[2]; ds=list(range(1,n)); C.bar([d-.2 for d in ds],[sum(1 for i in range(p) if p<=i+d<n) for d in ds],.4,color="#2b6cb0",label="on the line, arcs above the gap")
C.bar([d+.2 for d in ds],[n-1]*len(ds),.4,color="#d99a1c",label="round a circle, both sides free")
C.set_xticks(ds); C.set_xlabel("length"); C.set_ylabel("places an arc of this length can go"); C.set_ylim(0,14.5); C.legend(frameon=False,fontsize=9,loc="upper center")
C.set_title("Why the circle is easier: there every length\nhas the same number of places",fontsize=11)
for s in ("top","right"): C.spines[s].set_visible(False)
plt.tight_layout(); f.savefig("figures/rainbow_line_cycle.png",dpi=140,bbox_inches="tight")
