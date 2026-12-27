# figures/three_levels_one_leaf.png : one leaf the wrong way is enough (branches with b, 1, 1 leaves; here b = 2)
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from matplotlib.patches import Arc
b=2; B=b+5; w,A,a,Y,y=b-1,b,b+3,b+4,b+2; n=b+6
rest=[q for q in range(n) if q not in (B,w,A,a,Y,y)]
E=[(w,B),(w,A),(w,Y),(A,a),(Y,y)]+[(q,B) for q in rest]
GREY,RED,ORG,LOW,HIGH="#555","#c62828","#e08a00","#9ec5e8","#1f5f99"
def lev(q): return "odd" if q==a else "high" if q in (B,A,Y) else "low"
COL={"low":LOW,"high":HIGH,"odd":ORG}
fig,ax=plt.subplots(1,3,figsize=(15,4.6),gridspec_kw={"width_ratios":[1,1.35,1.25]})
def node(x,p,q,t,red=False):
    x.plot(*p,"o",ms=21,mfc=COL[lev(q)],mec=RED if red else "k",mew=3 if red else 1,zorder=3)
    x.text(*p,t,ha="center",va="center",fontsize=11,color="w" if lev(q)=="high" else "k",zorder=4)
P={w:(0,0),B:(-1.6,-1),A:(0,-1),Y:(1.6,-1),a:(0,-2),y:(1.6,-2)}
for i,q in enumerate(rest): P[q]=(-2.0+.8*i,-2)
for s,t in E: ax[0].plot(*zip(P[s],P[t]),color=ORG if a in(s,t) else GREY,lw=2.2)
for q in P: node(ax[0],P[q],q,str(q),q==y)
ax[0].set_title("The tree: a centre with three branches\n(2, 1 and 1 leaves)",fontsize=12); ax[0].set_xlim(-2.6,2.2); ax[0].set_ylim(-2.4,.5)
def line(x,Ed,m,title,name=lambda q:q,skip=None):
    for s,t in Ed:
        l,r=sorted((name(s),name(t))); x.add_patch(Arc(((l+r)/2,0),r-l,(r-l)*.9,theta1=0,theta2=180,color=RED if skip in(s,t) else ORG if a in(s,t) else GREY,lw=2.2)); x.text((l+r)/2,(r-l)*.45+.06,str(r-l),ha="center",fontsize=9.5,color="#333",bbox=dict(fc="w",ec="none",pad=.6))
    for q in range(n):
        if q!=skip or skip==y and m==n: node(x,(name(q),0),q,str(name(q)),q==y)
    x.set_xlim(-.6,m-.4); x.set_ylim(-.5,3.6); x.set_title(title,fontsize=12)
line(ax[1],E,n,"Every dark node is above all its neighbours,\nevery light node below; only the orange leaf is the wrong way",skip=y)
line(ax[2],[e for e in E if y not in e],n-1,"The red leaf deleted, its gap closed:\nlengths 1 to 6, still graceful",name=lambda q:q-(q>y),skip=y)
for x in ax: x.axis("off"); x.set_aspect("equal")
plt.tight_layout(); plt.savefig("figures/three_levels_one_leaf.png",dpi=150)
