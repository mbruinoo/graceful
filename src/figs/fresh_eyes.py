"""figures/fresh_eyes.png: a 4-node tree stretched by 3 into an 11-node tree; each with its linear diagram. Re-checks both labellings."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import os
def ok(E,n):
    assert sorted(abs(a-b) for a,b in E)==list(range(1,n)); seen={0}
    for _ in range(n):
        for a,b in E:
            if a in seen or b in seen: seen|={a,b}
    assert len(seen)==n and len(E)==n-1
COL={"v":"#444444","a":"#2a78d6","b":"#d9622b","c":"#2e9e5b"}
g={"v":0,"a":3,"b":1,"c":2}; small=[("v","a"),("a","b"),("a","c")]
ok([(g[x],g[y]) for x,y in small],4)
mid={-1:0,0:0,1:0}; cross={-1:-1,0:1,1:0}
big=[(0,1,"v")]
for (x,y),pi in zip(small,[mid,mid,cross]):
    big+=[(3*g[x]+pi[r],3*g[y]+r,y) for r in (-1,0,1)]
ok([e[:2] for e in big],11)
grp=lambda n:"v" if n<2 else {g[k]:k for k in g}[(n+1)//3]
fig,ax=plt.subplots(2,2,figsize=(12.5,8),gridspec_kw={"width_ratios":[1,1.5],"height_ratios":[1.15,1]})
def node(A,x,y,t,c): A.plot(x,y,"o",ms=20,color=c,zorder=3); A.text(x,y,str(t),color="w",ha="center",va="center",fontsize=11,zorder=4)
def tree(A,pos,E,lab,title):
    for a,b,c in E: A.plot(*zip(pos[a],pos[b]),color=COL[c],lw=2,zorder=1)
    for n,(x,y) in pos.items(): node(A,x,y,n,COL[lab(n)])
    A.set_title(title,fontsize=12); A.axis("off"); A.margins(.12)
tree(ax[0,0],{0:(0,2),3:(0,1),1:(-.6,0),2:(.6,0)},[(g[x],g[y],y) for x,y in small],lambda n:{g[k]:k for k in g}[n],"Smaller tree: 4 nodes, v on 0")
pos={0:(0,3),1:(-2.2,2),8:(-.9,2),9:(.4,2),10:(1.9,2),2:(-.9,1),3:(-.1,1),4:(.6,1),5:(-1.7,1),7:(1.3,1),6:(2.1,1)}
tree(ax[0,1],pos,big,grp,"Stretched by 3: 11 nodes, v still on 0")
def line(A,E,n,lab,t):
    for a,b,c in E:
        a,b=sorted((a,b)); A.add_patch(Arc(((a+b)/2,0),b-a,(b-a)*.9,theta1=0,theta2=180,color=COL[c],lw=2)); A.text((a+b)/2,(b-a)*.45,str(b-a),ha="center",va="center",fontsize=9,bbox=dict(fc="w",ec="none",pad=.6))
    for i in range(n): node(A,i,0,i,COL[lab(i)])
    A.set_xlim(-.6,n-.4); A.set_ylim(-.6,(n-1)*.5); A.axis("off"); A.set_title(t,fontsize=11)
line(ax[1,0],[(g[x],g[y],y) for x,y in small],4,lambda n:{g[k]:k for k in g}[n],"lengths 3, 2, 1")
line(ax[1,1],big,11,grp,"lengths 9±1, 6±1, 3±1 (one colour each), and 1")
fig.tight_layout(); fig.savefig(os.path.join(os.path.dirname(__file__),"../../figures/fresh_eyes.png"),dpi=130)
