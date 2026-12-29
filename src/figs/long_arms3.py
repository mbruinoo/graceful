# a real rough labelling (certificate of the 3-junction path), drawn: blocks as intervals, cut edges as arcs
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
B=[];E=[]
for line in open("src/lobster/longarms3/certs/path_3_1.txt"):
    f=line.split()
    if f[0]=="B": B.append((int(f[1]),int(f[2]),int(f[3]),float(f[4]),int(f[5]),int(f[6])))
    if f[0]=="E": E.append(tuple(map(int,f[1:])))
iv={};x=0;order=[]
for b,j,st,ln,pin,top in B: iv[b]=(x,x+ln,j,st,pin,top); order.append(b); x+=ln
cols=plt.get_cmap("tab10")
fig,ax=plt.subplots(figsize=(13,5))
for b,(lo,hi,j,st,pin,top) in iv.items():
    if j: ax.plot(lo,-.09,"k^",ms=8)
    else: ax.add_patch(Rectangle((lo,-.18),hi-lo,.18,color=cols(st%10),alpha=.45,ec="k",lw=.8)); ax.text((lo+hi)/2,-.09,str(st+1),ha="center",va="center",fontsize=8)
for k,(a,ae,b,be,lev) in enumerate(E):
    pos={c:i for i,c in enumerate(order)}
    if pos[a]>pos[b]: a,ae,b,be=b,be,a,ae
    l=iv[order[lev]][1]
    def rng(c,end):
        lo,hi,j,st,pin,top=iv[c]
        if j: return lo,lo
        if pin==end: v=hi if top else lo; return v,v
        d=.08*(hi-lo); return lo+d,hi-d
    p,q=rng(a,ae); r,t=rng(b,be)
    lo=max(l-q,r-l,0); hi=min(l-p,t-l); d=(lo+hi)/2
    if d>1e-9:
        ax.add_patch(Arc((l,0),2*d,min(2*d*.5,1.3)*1.6,theta1=0,theta2=180,color="0.25",lw=1))
        ax.plot([l-d,l+d],[0,0],"o",color="0.15",ms=3.5)
    else: ax.plot(l,0,"o",color="0.15",ms=3.5)
    ax.plot([l,l],[-.18,.06],color="crimson",lw=.8)
ax.set_xlim(-.05,x+.05); ax.set_ylim(-.45,max(1.2,.6)); ax.axis("off")
ax.text(0,1.12,"A rough labelling: 3 junctions in a row (7 stretches, each cut in 3). Numbers and colours = stretches, triangles = junctions.",fontsize=11)
ax.text(0,-.34,"Every red boundary has its own cut edge, and lies exactly halfway between that edge's two end points (dots). A dot on a boundary itself = the two blocks touch there.",fontsize=10)
plt.tight_layout(); plt.savefig("figures/long_arms3_rough.png",dpi=200)
