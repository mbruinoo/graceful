"""Every clock: number a tree at random mod 4, then change only a few separate nodes until both counts are even. Checks what it draws."""
import random, itertools
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, networkx as nx
K=4; COL=["#d9480f","#1971c2","#2b8a3e","#9c36b5"]
def counts(G,s,x):
    N=[0]*K; M=[0]*K
    for v in G: N[x[v]]+=1
    for a,b in G.edges:
        t,u=(a,b) if s[a]>0 else (b,a); M[(x[t]-x[u])%K]+=1
    return N,M
def find():
    n=21
    for seed in range(4000):
        r=random.Random(seed); G=nx.Graph(); G.add_node(0)
        for v in range(1,n):
            c=[u for u in G if G.degree(u)<4]; G.add_edge(v,r.choice(c[-7:]))
        if any(sum(G.degree(w)==1 for w in G[u])>=K for u in G): continue
        s=nx.single_source_shortest_path_length(G,0); s={v:1 if s[v]%2==0 else -1 for v in G}
        lv=[v for v in G if G.degree(v)==1 and s[v]==1]; I=[]
        for v in lv:
            if all(next(iter(G[v]))!=next(iter(G[u])) for u in I): I.append(v)
        if len(I)<5: continue
        I=I[:5]; x={v:r.randrange(K) for v in G}
        TN=[sum(i%K==q for i in range(n)) for q in range(K)]; TM=[sum(i%K==q for i in range(1,n)) for q in range(K)]
        N,M=counts(G,s,x)
        if sum(abs(a-b) for a,b in zip(N+M,TN+TM))<8: continue
        for y in itertools.product(range(K),repeat=5):
            z=dict(x); z.update(zip(I,y))
            if counts(G,s,z)==(TN,TM) and all(z[v]!=x[v] for v in I): return G,s,I,x,z,TN,TM
G,s,I,x,z,TN,TM=find(); assert counts(G,s,z)==(TN,TM); assert nx.is_tree(G)
pos=nx.kamada_kawai_layout(G)
f,ax=plt.subplots(2,3,figsize=(14,9),gridspec_kw=dict(width_ratios=[2.6,1,1]))
for r,(lab,t) in enumerate([(x,"1. Number the nodes at random (clock with 4 hours: 0, 1, 2, 3)"),(z,"2. Change only the five ringed nodes, which are far enough apart")]):
    a=ax[r][0]; a.set_title(t,fontsize=13,loc="left"); a.axis("off"); a.margins(.08)
    nx.draw_networkx_edges(G,pos,ax=a,edge_color="#888",width=1.6)
    nx.draw_networkx_nodes(G,pos,ax=a,node_color=[COL[lab[v]] for v in G],node_size=420,linewidths=[3.2 if v in I else 0 for v in G],edgecolors="black")
    nx.draw_networkx_labels(G,pos,{v:lab[v] for v in G},ax=a,font_color="white",font_size=13,font_weight="bold")
    N,M=counts(G,s,lab)
    for c,(C,name) in enumerate([(N,"nodes with each number"),(M,"edges with each length")]):
        b=ax[r][c+1]; b.bar(range(K),C,color=COL); b.set_ylim(0,max(counts(G,s,x)[0]+counts(G,s,x)[1])+1); b.set_xticks(range(K)); b.set_title(name,fontsize=12)
        for i,h in enumerate(C): b.text(i,h+.12,h,ha="center",fontsize=12)
        b.set_yticks([]); [b.spines[q].set_visible(False) for q in("top","right","left")]
f.text(.5,.015,"21 nodes, 20 edges: as even as 21 and 20 allow. The length of an edge is the number on one side of the tree's two-colouring minus the other, on the clock.",ha="center",fontsize=11.5)
plt.tight_layout(rect=(0,.04,1,1)); plt.savefig("figures/clock_step.png",dpi=110,facecolor="white"); print(I,counts(G,s,x),counts(G,s,z))
