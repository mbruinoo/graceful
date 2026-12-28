"""python3 src/figs/reset4.py : one stretch of five spine nodes (each with two leaves), labelled with the first end on place 0
and the last on place 0, and again with the last on place 3.  Rows from src/lobster/deg4/resets/kinds.py.  -> figures/lobster_deg4_reset.png"""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Arc
H={"0":(0,0)}
ROWS=[l.split() for l in open(__file__.rsplit("/",1)[0]+"/reset4_rows.txt")]
fig,axes=plt.subplots(2,1,figsize=(11,6.4),dpi=200)
for ax,t in zip(axes,ROWS):
    _,p,w,q,_,*f=t; f=list(map(int,f)); E=[]; col=[]; spine=[]; n=0; last=None
    for c in w:
        s=n; n+=1; col.append(0 if last is None else 1-col[last]); spine.append(s)
        if last is not None: E.append((last,s))
        for j in H[c]:
            b=n; n+=1; col.append(1-col[s]); E.append((s,b))
        last=s
    pos=[f[v] if col[v]==0 else n-1-f[v] for v in range(n)]
    assert sorted(pos)==list(range(n)) and sorted(abs(pos[a]-pos[b]) for a,b in E)==list(range(1,n))
    for a,b in E:
        l,r=sorted((pos[a],pos[b])); spineedge=a in spine and b in spine
        ax.add_patch(Arc(((l+r)/2,0),r-l,(r-l)*0.62,theta1=0,theta2=180,color="#1f5fbf" if spineedge else "#999999",lw=2.2 if spineedge else 1))
    ax.plot([0,n-1],[0,0],color="#333333",lw=.8)
    for v in range(n):
        c="#d9480f" if v in (spine[0],spine[-1]) else "#1f5fbf" if v in spine else "#333333"
        ax.plot(pos[v],0,"o",color=c,ms=8); ax.text(pos[v],-.55,str(pos[v]),ha="center",va="top",fontsize=8)
    ax.text(pos[spine[0]],-1.45,"first",ha="center",color="#d9480f",fontsize=9); ax.text(pos[spine[-1]],-1.45,"last",ha="center",color="#d9480f",fontsize=9)
    ax.set_title(f"five spine nodes with two leaves each: from place {p} to place {q}",fontsize=11)
    ax.set_xlim(-.8,n-.2); ax.set_ylim(-2,(n-1)*0.33); ax.axis("off"); ax.set_aspect("equal")
plt.tight_layout(); plt.savefig("figures/lobster_deg4_reset.png")
