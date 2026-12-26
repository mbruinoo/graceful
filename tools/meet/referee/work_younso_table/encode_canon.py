"""Name of a tree up to relabelling (nested brackets from its centre)."""
def canon(adj):
    n=len(adj); deg=[len(a) for a in adj]; lay=[v for v in range(n) if deg[v]<=1]; left=n
    while left>2:
        left-=len(lay); nx=[]
        for v in lay:
            deg[v]=0
            for u in adj[v]:
                if deg[u]>0:
                    deg[u]-=1
                    if deg[u]==1: nx.append(u)
        lay=nx
    def h(v,p): return "("+"".join(sorted(h(u,v) for u in adj[v] if u!=p))+")"
    return min(h(c,-1) for c in lay)
def toadj(n,E):
    a=[[] for _ in range(n)]
    for u,v in E: a[u].append(v); a[v].append(u)
    return a
