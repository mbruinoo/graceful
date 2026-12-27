# The reserve idea on one small tree: set the leaves aside, number the rest loosely, then marry leaves to missing lengths.
# The labelling is found by search here and checked (all lengths 1..n-1 once). Run: python3 src/figs/reserve_finish.py
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
core=[(0,1),(1,2),(1,3),(3,4),(3,5),(5,6)]; res=[(0,7),(2,8),(4,9),(6,10),(5,11)]
E=core+res; n=12; adj={i:[] for i in range(n)}
for a,b in E: adj[a].append(b); adj[b].append(a)
order=[1];
for v in order:
    for w in adj[v]:
        if w not in order: order.append(w)
par={order[0]:None}
for v in order:
    for w in adj[v]:
        if w not in par: par[w]=v
lab={}; usedL=set(); usedD=set()
def go(i):
    if i==n: return True
    v=order[i]
    for x in range(n):
        if x in usedL: continue
        d=None if par[v] is None else abs(x-lab[par[v]])
        if d is not None and d in usedD: continue
        lab[v]=x; usedL.add(x)
        if d is not None: usedD.add(d)
        if go(i+1): return True
        del lab[v]; usedL.discard(x)
        if d is not None: usedD.discard(d)
    return False
assert go(0) and sorted(abs(lab[a]-lab[b]) for a,b in E)==list(range(1,n))
def draw(ax,edges,shown,title,col):
    ax.plot([-.5,n-.5],[0,0],color="#bbb",lw=1,zorder=0)
    for (a,b),c in edges:
        x1,x2=sorted((lab[a],lab[b])); t=np.linspace(0,np.pi,60); r=(x2-x1)/2
        ax.plot((x1+x2)/2-r*np.cos(t),r*np.sin(t)*0.8,color=c,lw=1.8)
        ax.text((x1+x2)/2,r*0.8+.12,str(x2-x1),ha="center",fontsize=9,color=c,style="italic")
    for x in range(n):
        on=x in shown
        ax.add_patch(plt.Circle((x,0),.27,fc="white" if on else "#f3f3f3",ec=shown.get(x,"#bbb"),lw=1.6 if on else 1,ls="-" if on else ":",zorder=3))
        ax.text(x,0,str(x),ha="center",va="center",fontsize=9,color="#111" if on else "#aaa",zorder=4)
    ax.set_title(title,fontsize=12); ax.set_xlim(-.8,n-.2); ax.set_ylim(-.9,5.2); ax.set_aspect("equal"); ax.axis("off")
G="#2f855a"; K="#111"
fig,ax=plt.subplots(2,1,figsize=(9,8.2))
cs={lab[v]:K for v in range(7)}
miss=sorted(set(range(1,n))-{abs(lab[a]-lab[b]) for a,b in core})
draw(ax[0],[(e,K) for e in core],cs,"1. Leaves set aside. The rest is numbered loosely: lengths all different, some missing.",K)
ax[0].text(n/2-.5,-.75,"free numbers (dotted): "+", ".join(str(x) for x in range(n) if x not in cs)+"      missing lengths: "+", ".join(map(str,miss)),ha="center",fontsize=10)
al=dict(cs); al.update({lab[v]:G for v in range(7,12)})
draw(ax[1],[(e,K) for e in core]+[(e,G) for e in res],al,"2. Each leaf takes a free number so that every missing length appears once.",G)
ax[1].text(n/2-.5,-.75,"green: the five leaves and their arcs. Now the lengths are 1 to 11, each exactly once.",ha="center",fontsize=10)
plt.tight_layout(); plt.savefig("figures/reserve_finish.png",dpi=130)
print(lab,miss)
