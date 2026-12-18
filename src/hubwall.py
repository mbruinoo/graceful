# For every tree on n dots: can a most-connected dot sit on the wall (slot 0) in some graceful line?
# And: can the wall-to-wall bracket be an edge at that dot whose other end is its most-connected neighbour?
import networkx as nx, sys
def solve(n, adj, order, par, fixed):
    pos=[-1]*n; usedS=[False]*n; usedD=[False]*n
    for v,s in fixed.items(): pos[v]=s; usedS[s]=True
    def rec(k):
        if k==n: return True
        v=order[k]; p=par[v]
        cands=[pos[v]] if pos[v]>=0 else [s for s in range(n) if not usedS[s]]
        for s in cands:
            d=abs(s-pos[p]) if p>=0 else None
            if d is not None and (d==0 or usedD[d]): continue
            was=pos[v]; pos[v]=s; usedS[s]=True
            if d: usedD[d]=True
            if rec(k+1): return True
            if d: usedD[d]=False
            if was<0: usedS[s]=False; pos[v]=-1
        return False
    return rec(0)
def bfs(n,adj,r):
    order=[r]; par=[-1]*n; seen={r}
    for v in order:
        for w in adj[v]:
            if w not in seen: seen.add(w); par[w]=v; order.append(w)
    return order,par
for n in range(4,int(sys.argv[1])+1):
    tot=f1=f2=0; ex1=ex2=None
    for T in nx.nonisomorphic_trees(n):
        adj=[sorted(T[v]) for v in range(n)]; tot+=1
        dmax=max(len(a) for a in adj); hubs=[v for v in range(n) if len(adj[v])==dmax]
        ok1=ok2=False
        for h in hubs:
            order,par=bfs(n,adj,h)
            if not ok1 and solve(n,adj,order,par,{h:0}): ok1=True
            m=max(len(adj[w]) for w in adj[h])
            for w in adj[h]:
                if len(adj[w])==m and not ok2 and solve(n,adj,order,par,{h:0,w:n-1}): ok2=True
        if not ok1: f1+=1; ex1=ex1 or sorted(T.edges())
        if not ok2: f2+=1; ex2=ex2 or sorted(T.edges())
    print(n,"trees",tot,"| hub cannot take the wall:",f1,ex1 or "","| hub + its busiest neighbour cannot take both walls:",f2,ex2 or "",flush=True)
