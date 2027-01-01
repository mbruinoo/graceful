"""Chain of tree shifts on 7 nodes, from the path to the star, with the number of graceful labellings (copies counted separately)."""
from itertools import permutations
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
def N(E):
    n=len(E)+1; return sum(len({abs(p[a]-p[b]) for a,b in E})==n-1 for p in permutations(range(n)))
# nodes 0..6; each step: (x, y): all branches of y except the one towards x move to x
E0=[(0,1),(1,2),(2,3),(3,4),(4,5),(5,6)]
def shift(E,x,y):
    nb=lambda v:[a+b-v for a,b in E if v in(a,b)]
    p,t=x,None
    def path(u,pr):
        if u==y: return [u]
        for w in nb(u):
            if w!=pr:
                r=path(w,u)
                if r: return [u]+r
    P=path(x,None); assert all(len(nb(v))==2 for v in P[1:-1])
    mv=[w for w in nb(y) if w!=P[-2]]
    return [e for e in E if not(y in e and (e[0]+e[1]-y) in mv)]+[(x,w) for w in mv], mv
steps=[(3,4),(3,2),(3,5),(3,1)]
pos=[{0:(-3,0),1:(-2,0),2:(-1,0),3:(0,0),4:(1,0),5:(2,0),6:(3,0)}]
T=[E0]; M=[]
for x,y in steps: E,mv=shift(T[-1],x,y); T.append(E); M.append((x,y,mv))
def layout(E):
    import math
    nb={v:[a+b-v for a,b in E if v in(a,b)] for v in range(7)}; P={3:(0,0)}
    order=sorted(nb[3]); k=len(order)
    for i,w in enumerate(order):
        a=math.pi*(1-(i/(k-1))) if k==2 else math.pi/2+2*math.pi*i/k
        pr,u,r=3,w,1
        while True:
            P[u]=(r*math.cos(a),r*math.sin(a)); nx=[z for z in nb[u] if z!=pr]
            if not nx: break
            assert len(nx)==1; pr,u,r=u,nx[0],r+1
    return P
fig,ax=plt.subplots(1,5,figsize=(15,4.6),dpi=130)
c=[N(E) for E in T]; print(c); assert c==sorted(c) and c[0]==32
name=["the path: the fewest","","","","the star: the most"]
for i,(a,E) in enumerate(zip(ax,T)):
    P=layout(E); mv=M[i] if i<4 else None
    moved=set()
    if mv:
        adj={v:[p+q-v for p,q in E if v in(p,q)] for v in range(7)}
        st=[(w,mv[1]) for w in mv[2]]
        while st:
            u,pr=st.pop(); moved.add(u); st+=[(z,u) for z in adj[u] if z!=pr]
    for p,q in E:
        col="#e08a1e" if (p in moved or q in moved) else "#333"
        a.plot(*zip(P[p],P[q]),color=col,lw=3,zorder=1)
    for v in range(7):
        col="#e08a1e" if v in moved else ("#1f5fa8" if mv and v==mv[1] else ("#222" if v==3 else "white"))
        a.scatter(*P[v],s=230,color=col,edgecolors="#222",linewidths=1.5,zorder=2)
    a.set_title(f"{c[i]:,}".replace(",", ",")+" labellings",fontsize=15,fontweight="bold"); a.text(0,-3.7,name[i],ha="center",fontsize=12)
    a.set_xlim(-3.5,3.5); a.set_ylim(-4,3.5); a.set_aspect("equal"); a.axis("off")
fig.suptitle("Seven nodes throughout. Each step: whatever hangs beyond the blue node (orange) moves to the black node.",fontsize=14)
fig.tight_layout(); fig.savefig("figures/shift_order.png")
