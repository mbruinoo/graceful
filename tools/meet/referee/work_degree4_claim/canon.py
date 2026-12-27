"""Code of a tree: rooted code at the centre (the larger one for two centres)."""
def canon(n,E):
    a=[[] for _ in range(n)]
    for u,v in E: a[u].append(v); a[v].append(u)
    d=[len(x) for x in a]; L=[v for v in range(n) if d[v]<=1]; left=n
    while left>2:
        left-=len(L); M=[]
        for v in L:
            for u in a[v]:
                d[u]-=1
                if d[u]==1: M.append(u)
        L=M
    def code(v,p): return "("+"".join(sorted(code(u,v) for u in a[v] if u!=p))+")"
    return max(code(v,-1) for v in L)
