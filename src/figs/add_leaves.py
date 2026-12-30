"""Adding k leaves whose neighbours' numbers add to 0 mod k keeps a tree k-gracious (k = 5). Checks both labellings."""
import itertools, random, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
from collections import Counter
k=5
E=[(0,1),(1,2),(2,3),(3,4),(2,5),(5,6),(1,7),(3,8),(5,9)]   # tree of 10 nodes
pos={0:(0,0),1:(1.5,0),2:(3,0),3:(4.5,0),4:(6,0),5:(3,-1.4),6:(1.5,-1.4),7:(1.5,1.4),8:(4.5,1.4),9:(4.5,-1.4)}
adj={v:[] for v in pos}
for a,b in E: adj[a].append(b); adj[b].append(a)
col={0:0}; st=[0]
while st:
    v=st.pop()
    for w in adj[v]:
        if w not in col: col[w]=1-col[v]; st.append(w)
L=lambda x,a,b:(x[a]-x[b])%k if col[a]==1 else (x[b]-x[a])%k
def ok(x,E):
    N=Counter(x.values()); M=Counter(L(x,a,b) for a,b in E); m=len(E)
    wn=Counter(i%k for i in range(m+1)); wm=Counter(i%k for i in range(1,m+1))
    return all(N[i]==wn[i] and M[i]==wm[i] for i in range(k))
rng=random.Random(5); P=[0,2,4,6,9]; P=[v for v in pos if col[v]==0]; print("one colour:",P)

hosts=None
while hosts is None:
    v=[i%k for i in range(len(E)+1)]; rng.shuffle(v); x=dict(enumerate(v))
    if ok(x,E):
        for h in itertools.combinations(P,min(k,len(P))):
            if len(h)==k and sum(x[p] for p in h)%k==0 and len({x[p] for p in h})<k: hosts=h; break
y=next(p for p in itertools.permutations(range(k)) if len({(p[i]-x[h])%k for i,h in enumerate(hosts)})==k)
off={0:(-.9,-.9),2:(-.8,.95),4:(.9,-.9),6:(-.9,-.8),9:(.9,-.8),8:(.9,.7),7:(-.9,.7),5:(0,-1.1)}
E2=list(E); pos2=dict(pos); x2=dict(x); new=[]
for i,h in enumerate(hosts):
    n=10+i; E2.append((h,n)); x2[n]=y[i]; col[n]=1-col[h]; pos2[n]=(pos[h][0]+off[h][0],pos[h][1]+off[h][1]); new.append(n)
assert ok(x2,E2); print("hosts",[(h,x[h]) for h in hosts],"leaves",y,"lengths",[L(x2,h,n) for h,n in zip(hosts,new)])
f,ax=plt.subplots(figsize=(10,6.2))
for a,b in E2:
    o=b in new; ax.plot(*zip(pos2[a],pos2[b]),color="#eb6834" if o else "#999",lw=3.5 if o else 2,zorder=1)
    mx,my=(pos2[a][0]+pos2[b][0])/2,(pos2[a][1]+pos2[b][1])/2
    if o: ax.text(mx,my,str(L(x2,a,b)),ha="center",va="center",fontsize=12,color="#a33c10",bbox=dict(fc="white",ec="#eb6834",pad=2),zorder=3)
for v,(a,b) in pos2.items():
    n=v in new; h=v in hosts
    ax.scatter([a],[b],s=620,color="#fbe3d8" if n else "white",edgecolor="#eb6834" if n else "#1971c2" if h else "#777",lw=3.5 if h or n else 1.6,zorder=2)
    ax.text(a,b,str(x2[v]),ha="center",va="center",fontsize=14,zorder=4)
ax.set_title("Mod 5. The five blue-ringed nodes have numbers "+" + ".join(str(x[h]) for h in hosts)+f" = {sum(x[h] for h in hosts)}, a multiple of 5.\nSo five new leaves (orange) fit: numbers 0, 1, 2, 3, 4 once each, lengths (boxes) 0, 1, 2, 3, 4 once each.",fontsize=12.5)
ax.set_aspect("equal"); ax.axis("off"); f.tight_layout(); f.savefig("figures/add_leaves.png",dpi=140)
