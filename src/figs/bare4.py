"""python3 src/figs/bare4.py : the block for the start 4 followed by 11 bare nodes, from place 0 to place 5.  Row in bare4_row.txt.
(a block read backwards).  Row in bare4_row.txt.  -> figures/lobster_deg4_bare.png"""
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt; from matplotlib.patches import Arc
H=dict(zip("0123456789abcde",[(0,0),(0,1),(0,2),(0,3),(1,1),(1,2),(1,3),(2,2),(2,3),(3,3),(1,),(2,),(3,),(0,),()]))
_,p,w,q,_,*f=open(__file__.rsplit("/",1)[0]+"/bare4_row.txt").read().split(); f=list(map(int,f)); E=[]; col=[]; spine=[]; n=0; last=None
for c in w:
    s=n; n+=1; col.append(0 if last is None else 1-col[last]); spine.append(s)
    if last is not None: E.append((last,s))
    for j in H[c]:
        b=n; n+=1; col.append(1-col[s]); E.append((s,b))
        for _ in range(j): E.append((b,n)); col.append(col[s]); n+=1
    last=s
zeros=col.count(0); pos=[f[v] if col[v]==0 else n-1-f[v] for v in range(n)]
assert sorted(pos)==list(range(n)) and sorted(abs(pos[a]-pos[b]) for a,b in E)==list(range(1,n))
fig,ax=plt.subplots(figsize=(14,5.2),dpi=200)
for a,b in E:
    l,r=sorted((pos[a],pos[b])); sp=a in spine and b in spine
    ax.add_patch(Arc(((l+r)/2,0),r-l,(r-l)*0.55,theta1=0,theta2=180,color="#1f5fbf" if sp else "#999999",lw=2 if sp else .7))
ax.plot([0,n-1],[0,0],color="#333333",lw=.6)
for v in range(n): ax.plot(pos[v],0,"o",ms=5,color="#d9480f" if v in (spine[0],spine[-1]) else "#1f5fbf" if v in spine else "#333333")
A,B=(spine[0],spine[-1]) if w[0]=="4" else (spine[-1],spine[0])
ax.text(pos[A],-1,"first node: two arms of one leaf\nplace 0",ha="left",va="top",fontsize=8,color="#d9480f"); ax.text(pos[B],-2.6,"11th bare node\nplace 5",ha="center",va="top",fontsize=8,color="#d9480f")
ax.set_title(f"a start and 11 bare nodes, {n} nodes: from place 0 to place 5",fontsize=11); ax.set_xlim(-1,n); ax.set_ylim(-5,(n-1)*0.29); ax.axis("off"); ax.set_aspect("equal")
plt.tight_layout(); plt.savefig("figures/lobster_deg4_bare.png")
