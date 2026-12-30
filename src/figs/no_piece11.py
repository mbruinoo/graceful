"""The 21-edge tree with no piece of 11 edges at one or two cut nodes, and its piece at three. Checks both claims."""
import itertools, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import networkx as nx
G=nx.Graph(); pos={0:(0,0)}; n=1
for b in range(3):
    X=(b-1)*8; t=n; n+=1; G.add_edge(0,t); pos[t]=(X,-1.2)
    for s in (-1,1):
        c=n; n+=1; G.add_edge(t,c); pos[c]=(X+2*s,-2.4)
        for d in (-1,1):
            l=n; n+=1; G.add_edge(c,l); pos[l]=(X+2*s+.9*d,-3.6)
assert G.number_of_edges()==21
def branch(u,x):
    H=G.copy(); H.remove_edge(u,x); return frozenset(nx.node_connected_component(H,x))
def sums(u,avoid):
    """edge counts of nonempty sets of branches at u that contain no other cut node"""
    S={0}
    for x in G[u]:
        B=branch(u,x)
        if not (B & avoid): S|={a+len(B) for a in S}
    return S-{0}
def has(j,k=11):
    return any(sum(p)==k for cs in itertools.combinations(G,j) for p in itertools.product(*[sums(u,set(cs)-{u}) for u in cs]))
assert not has(1) and not has(2) and has(3); print("one, two cut nodes: no; three: yes")
a=1; t=8; c=[x for x in G[t] if x!=0][0]; c2=[x for x in G[t] if x!=0][1]; l=[x for x in G[c] if x!=t][0]
P=branch(0,a)|branch(t,c2)|branch(c,l); assert len(P)==11
cuts=[0,t,c]
f,ax=plt.subplots(figsize=(11,5.4))
for x,y in G.edges:
    o=x in P or y in P; ax.plot(*zip(pos[x],pos[y]),color="#d9480f" if o else "#999",lw=5 if o else 2.5,zorder=1)
for v,(x,y) in pos.items():
    ax.scatter([x],[y],s=330,color="#d9480f" if v in P else "white",edgecolor="#1971c2" if v in cuts else "#666",linewidth=4 if v in cuts else 1.5,zorder=2)
ax.set_title("21 edges. No set of whole branches at one node, or at two nodes, has exactly 11 edges.\nWith three cut nodes (blue rings) there is one: 7 + 3 + 1 = 11 (orange).",fontsize=13)
ax.axis("off"); f.tight_layout(); f.savefig("figures/no_piece11.png",dpi=140)
