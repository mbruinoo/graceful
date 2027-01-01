"""figures/gluing.png: two rooted trees glued at 0.  python3 src/figs/gluing.py   (counts by src/glue/brute.py's search, re-checked here)"""
import os, sys, itertools, math
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..",".."); sys.argv=["x","2"]; sys.path.insert(0,os.path.join(R,"src","glue")); import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): import brute as b
B,O,G="#2166ac","#d9730d","#222222"
def sols(up):
    n=len(up)+1
    for p in itertools.permutations(range(1,n)):
        f=(0,)+p
        if len({abs(f[v]-f[up[v]]) for v in up})==n-1: yield f
def draw(ax,ax2,up,P,col,f,title):
    n=len(up)+1; assert sorted(abs(f[v]-f[up[v]]) for v in up)==list(range(1,n)); c=lambda v:G if v==0 else col[v]
    for v,u in up.items(): ax.plot(*zip(P[v],P[u]),color=c(v),lw=2.8,zorder=1)
    for v in range(n): ax.scatter(*P[v],s=340,color=c(v),zorder=2); ax.text(*P[v],f[v],color="w",ha="center",va="center",weight="bold",fontsize=12,zorder=3)
    ax.set_title(title,fontsize=12.5); ax.set_xlim(-2.4,2.4); ax.set_ylim(-2.6,.6); ax.set_aspect("equal"); ax.axis("off")
    for v,u in up.items(): x,y=sorted((f[v],f[u])); ax2.add_patch(Arc(((x+y)/2,0),y-x,(y-x)*.8,theta1=0,theta2=180,color=c(v),lw=2))
    for v in range(n): ax2.scatter(f[v],0,s=260,color=c(v),zorder=3); ax2.text(f[v],0,f[v],color="w",ha="center",va="center",weight="bold",fontsize=10.5,zorder=4)
    ax2.set_xlim(-.6,6.6); ax2.set_ylim(-.5,2.7); ax2.set_aspect("equal"); ax2.axis("off")
fig=plt.figure(figsize=(13,11.5)); gs=fig.add_gridspec(3,3,height_ratios=[1,.8,1.5],hspace=.25)
T={1:0,2:1,3:1}; U={1:0,2:1,3:2}; J={1:0,2:1,3:1,4:0,5:4,6:5}
t=((((),()),)); T_=(((),()),); U_=((((),),),); zT,zU,zJ=b.Zc(T_),b.Zc(U_),b.Zc(tuple(sorted(T_+U_)))
assert (zT,zU,zJ)==(len(list(sols(T))),len(list(sols(U))),len(list(sols(J))))
PT={0:(0,0),1:(0,-.95),2:(-.7,-1.8),3:(.7,-1.8)}; PU={0:(0,0),1:(0,-.8),2:(0,-1.6),3:(0,-2.35)}
PJ={0:(0,0),1:(-.9,-.9),2:(-1.7,-1.75),3:(-.5,-1.85),4:(.8,-.8),5:(1.1,-1.6),6:(1.4,-2.35)}
for k,(u,P,col,ti) in enumerate(((T,PT,{v:B for v in T},f"blue tree: {zT} labellings with 0 on top"),(U,PU,{v:O for v in U},f"orange tree: {zU}"),(J,PJ,{v:B if v<4 else O for v in J},f"glued at 0: {zJ},  at least {zT} × {zU}"))):
    draw(fig.add_subplot(gs[0,k]),fig.add_subplot(gs[1,k]),u,P,col,next(sols(u)),ti)
ax=fig.add_subplot(gs[2,:]); n=9; X=[];Y=[];EX=[];seen=0
for n in (8,9):
  for a in range(3,(n+1)//2+1):
    for s in b.trees(a):
        for u in b.trees(n+1-a):
            if 2*a==n+1 and u<s: continue
            p=max(1,b.Zc(s))*max(1,b.Zc(u)); r=b.Zc(tuple(sorted(s+u)))
            if r: X.append(p);Y.append(r)
            else: EX.append(p)
assert all(y>=x for x,y in zip(X,Y))
ax.scatter(X,Y,s=22,color=B,alpha=.55,label=f"{len(X)} glued trees, 8 and 9 nodes, both parts with 3 nodes or more"); ax.scatter(EX,[.5]*len(EX),s=70,marker="x",color="#c51b7d",label="glued count 0: two stars, the known exceptions")
m=max(X); ax.plot([1,m],[1,m],color=G,ls="--",lw=1.4,label="glued = product"); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_yticks([.5,1,10,100,1000,10000]); ax.set_yticklabels(["0","1","10","100","1,000","10,000"]); ax.set_xticks([1,10,100]); ax.set_xticklabels(["1","10","100"]); ax.minorticks_off()
ax.set_xlabel("product of the two counts (a count of 0 taken as 1)",fontsize=11.5); ax.set_ylabel("count of the glued tree",fontsize=11.5); ax.legend(frameon=False,fontsize=11,loc="lower right"); ax.spines[["top","right"]].set_visible(False)
fig.savefig(os.path.join(R,"figures","gluing.png"),dpi=110,bbox_inches="tight"); print(zT,zU,zJ,len(X),len(EX))
