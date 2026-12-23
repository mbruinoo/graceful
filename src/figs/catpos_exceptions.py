"""Two shapes where a node of a caterpillar (at most 3 edges per node) cannot take every place of its side
(src/catpos, ledger row 220). Output: figures/catpos_exceptions.png"""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
INK="#1f2937"; BLUE="#1d4ed8"; AMB="#b45309"
fig,ax=plt.subplots(1,2,figsize=(13,3.6),dpi=150)
def node(a,x,y,c): a.plot([x],[y],'o',ms=17,mfc=c,mec=INK,mew=1.6,zorder=3)
def edge(a,p,q): a.plot([p[0],q[0]],[p[1],q[1]],'-',color=INK,lw=2.2,zorder=1)
a=ax[0]
for i in range(8): edge(a,(i,0),(i+1,0))
for i in range(9): node(a,i,0,AMB if i==0 else BLUE)
a.set_title("A. The end node of a path of 5, 9, 13, … nodes\ncannot take the middle place of its side",fontsize=12,color=INK)
a.set_xlim(-.7,8.7); a.set_ylim(-1.6,1.2)
a=ax[1]
sp=[(i*1.6,0) for i in range(5)]
for i in range(4): edge(a,sp[i],sp[i+1])
lv=[]
for i,(x,y) in enumerate(sp):
    if i==2: continue
    if i in (0,4):
        for dx in (-.5,.5): lv.append(((x,y),(x+dx,-1.1)))
    else: lv.append(((x,y),(x,-1.1)))
for p,q in lv: edge(a,p,q); node(a,q[0],q[1],BLUE)
for i,(x,y) in enumerate(sp): node(a,x,y,AMB if i==2 else BLUE)
a.set_title("B. The amber node has 2 neighbours and every other inner node has 3:\nit takes only every second place of its side",fontsize=12,color=INK)
a.set_xlim(-1.2,7.6); a.set_ylim(-1.6,1.2)
for a in ax: a.axis("off")
fig.text(.5,.02,"Caterpillars with at most 3 edges per node, 16 to 23 nodes: every other node takes every place of its side (Observation).",ha="center",fontsize=11,color=INK)
plt.tight_layout(rect=(0,.06,1,1)); plt.savefig("figures/catpos_exceptions.png",facecolor="white")
