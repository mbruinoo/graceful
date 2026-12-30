"""Free nodes with two neighbours numbered alike (k = 3): give the free nodes 0, 1, 2 and every length comes twice.
Searches a labelling of a small tree of that kind and re-checks it from the definition of k-gracious."""
import itertools, random, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from collections import Counter
k=3
E=[(i,i+1) for i in range(12)]+[(4,13),(8,14),(13,15)]          # path of 13 nodes, two branches
free=[2,6,10]                                               # each has neighbours i-1, i+1 of 2 edges
pos={i:(i,0) for i in range(13)}; pos.update({13:(4,1.2),14:(8,1.2),15:(4.0,2.4)})
adj={v:[] for v in pos}
for a,b in E: adj[a].append(b); adj[b].append(a)
col={0:1}; st=[0]
while st:
    v=st.pop()
    for w in adj[v]:
        if w not in col: col[w]=1-col[v]; st.append(w)
assert all(col[u]==1 and len(adj[u])==2 and all(len(adj[v])==2 for v in adj[u]) for u in free)
L=lambda x,a,b:(x[a]-x[b])%k if col[a]==1 else (x[b]-x[a])%k
m=len(E); wn=Counter(i%k for i in range(m+1)); wl=Counter(i%k for i in range(1,m+1))
rng=random.Random(3); best=None
while best is None:
    v=[i%k for i in range(m+1)]; rng.shuffle(v); x=dict(enumerate(v))
    if any(x[u-1]!=x[u+1] for u in free): continue
    if sorted(x[u] for u in free)!=[0,1,2] or sorted((x[u]-x[u-1])%k for u in free)!=[0,1,2]: continue
    if len({x[u-1] for u in free})==1: continue
    if Counter(x.values())==wn and Counter(L(x,a,b) for a,b in E)==wl: best=x
x=best; print("free nodes",[(x[u-1],x[u],x[u+1]) for u in free],"numbers",Counter(x.values()),"lengths",Counter(L(x,a,b) for a,b in E))
f,ax=plt.subplots(figsize=(12,4.6))
for a,b in E:
    o=a in free or b in free; ax.plot(*zip(pos[a],pos[b]),color="#eb6834" if o else "#999",lw=3.5 if o else 2,zorder=1)
    mx,my=(pos[a][0]+pos[b][0])/2,(pos[a][1]+pos[b][1])/2
    ax.text(mx,my,str(L(x,a,b)),ha="center",va="center",fontsize=11,color="#a33c10" if o else "#555",bbox=dict(fc="white",ec="#eb6834" if o else "#bbb",pad=1.8),zorder=3)
for v,(a,b) in pos.items():
    fr=v in free; nb=v-1 in free or v+1 in free if v<13 else False
    ax.scatter([a],[b],s=560,color="#fbe3d8" if fr else "white",edgecolor="#eb6834" if fr else "#1971c2" if nb else "#777",lw=3.5 if fr or nb else 1.6,zorder=2)
    ax.text(a,b,str(x[v]),ha="center",va="center",fontsize=14,zorder=4)
ax.set_title("Mod 3. The two blue neighbours of each orange node have the same number.\n"
  "The three orange nodes get 0, 1, 2 once each; the lengths at them (orange boxes) are 0, 1, 2 twice each.",fontsize=12.5)
ax.set_ylim(-.6,2.9); ax.set_aspect("equal"); ax.axis("off"); f.tight_layout(); f.savefig("figures/two_neighbours.png",dpi=140)
