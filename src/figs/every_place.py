# One node, every number its side allows: a small caterpillar drawn once per number.
import itertools, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def cat(word):  # spine nodes 0..k-1, leaf at spine i if word[i]==1
    k=len(word); E=[(i,i+1) for i in range(k-1)]; pos={i:(i,0) for i in range(k)}; n=k
    for i,w in enumerate(word):
        if w: E.append((i,n)); pos[n]=(i,-1); n+=1
    return n,E,pos

def sides(n,E):
    adj={i:[] for i in range(n)}
    for a,b in E: adj[a].append(b); adj[b].append(a)
    col={0:0}; st=[0]
    while st:
        u=st.pop()
        for w in adj[u]:
            if w not in col: col[w]=1-col[u]; st.append(w)
    return col

def alpha_with(n,E,col,v,lab):
    low=[u for u in range(n) if col[u]==col[v]]; high=[u for u in range(n) if col[u]!=col[v]]
    a=len(low)
    others=[u for u in low if u!=v]; rest=[x for x in range(a) if x!=lab]
    for p in itertools.permutations(rest):
        f={v:lab}; f.update(zip(others,p))
        for q in itertools.permutations(range(a,n)):
            f.update(zip(high,q))
            if len({abs(f[x]-f[y]) for x,y in E})==n-1: return dict(f)
    return None

best=None
for k in range(4,7):
    for word in itertools.product([0,1],repeat=k):
        n,E,pos=cat(word)
        if n!=9 or max(sum(1 for e in E if u in e) for u in range(n))>3: continue
        col=sides(n,E)
        for v in range(1,k-1):
            a=sum(1 for u in range(n) if col[u]==col[v])
            labs=[alpha_with(n,E,col,v,l) for l in range(a)]
            if all(labs) and (best is None or a>best[0]): best=(a,word,v,labs,n,E,pos,col)
a,word,v,labs,n,E,pos,col=best
print(word,v,a,n)
fig,axs=plt.subplots(1,a,figsize=(3.4*a,3.2))
for ax,f,l in zip(axs,labs,range(a)):
    for x,y in E: ax.plot([pos[x][0],pos[y][0]],[pos[x][1],pos[y][1]],color="#555",lw=1.5,zorder=1)
    for u in range(n):
        c="#d1495b" if u==v else ("#2b6cb0" if col[u]==col[v] else "#999999")
        ax.scatter(*pos[u],s=520,color=c,zorder=2); ax.text(*pos[u],str(f[u]),ha="center",va="center",color="white",fontsize=11,fontweight="bold",zorder=3)
    ax.set_title(f"red node gets {l}",fontsize=12); ax.set_xlim(-.6,len(word)-.4); ax.set_ylim(-1.6,.6); ax.axis("off")
fig.suptitle(f"One tree, one chosen node (red). Its side (red and blue, {a} nodes) gets the numbers 0 to {a-1}; the other side (grey) gets {a} to {n-1}.\n"
             f"The red node can be given each of 0 to {a-1}: one graceful labelling for each.",fontsize=12,y=1.08)
fig.savefig("figures/every_place.png",dpi=150,bbox_inches="tight")
