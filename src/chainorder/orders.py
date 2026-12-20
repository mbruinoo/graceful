"""Order rules. Each rule: f(adj, n) -> list of orders (one per root choice); an order is a vertex list, every prefix a subtree."""
import heapq, random
from collections import deque
def centers(adj):
    n=len(adj); deg=[len(a) for a in adj]; rem=n; layer=[v for v in range(n) if deg[v]<=1]; gone=[False]*n
    while rem>2:
        rem-=len(layer); nxt=[]
        for v in layer:
            gone[v]=True
            for u in adj[v]:
                if not gone[u]:
                    deg[u]-=1
                    if deg[u]==1: nxt.append(u)
        layer=nxt
    return sorted(v for v in range(n) if not gone[v])
def bfs(adj,r):
    seen={r}; q=deque([r]); o=[]
    while q:
        v=q.popleft(); o.append(v)
        for u in sorted(adj[v]):
            if u not in seen: seen.add(u); q.append(u)
    return o
def dfs(adj,r,key=None):
    o=[]; 
    def go(v,p):
        o.append(v)
        ch=[u for u in adj[v] if u!=p]
        if key: ch.sort(key=lambda u:key(u,v))
        else: ch.sort()
        for u in ch: go(u,v)
    go(r,-1); return o
def sizes(adj,r):
    sz={}
    def go(v,p):
        s=1
        for u in adj[v]:
            if u!=p: s+=go(u,v)
        sz[(v,p)]=s; return s
    go(r,-1); return sz
def dfs_size(adj,r,largest):
    n=len(adj)
    # subtree size away from parent
    memo={}
    def S(v,p):
        if (v,p) not in memo: memo[(v,p)]=1+sum(S(u,v) for u in adj[v] if u!=p)
        return memo[(v,p)]
    sg=-1 if largest else 1
    return dfs(adj,r,key=lambda u,v:(sg*S(u,v),u))
def prim(adj,r,prio):
    # frontier best-first; prio(u,parent,depth) smaller = earlier
    o=[]; h=[(prio(r,-1,0),r,-1,0)]; seen={r}
    while h:
        _,v,p,d=heapq.heappop(h); o.append(v)
        for u in adj[v]:
            if u!=p and u not in seen:
                seen.add(u); heapq.heappush(h,(prio(u,v,d+1),u,v,d+1))
    return o
def diam_path(adj):
    def far(s):
        dist={s:0}; q=deque([s]); par={s:-1}
        while q:
            v=q.popleft()
            for u in adj[v]:
                if u not in dist: dist[u]=dist[v]+1; par[u]=v; q.append(u)
        t=max(dist,key=lambda x:(dist[x],-x)); return t,par
    a,_=far(0); b,par=far(a); p=[]; v=b
    while v!=-1: p.append(v); v=par[v]
    return p
def longest_path_first(adj,orient):
    p=diam_path(adj)
    if orient: p=p[::-1]
    o=list(p); seen=set(p); q=deque(p)   # then the rest breadth-first outward from the path
    while q:
        v=q.popleft()
        for u in sorted(adj[v]):
            if u not in seen: seen.add(u); q.append(u); o.append(u)
    return o
def leaves_last(adj,r):
    n=len(adj); inner=[v for v in range(n) if len(adj[v])>1]
    if not inner: return list(range(n))
    seen={r}; q=deque([r]); o=[]
    while q:
        v=q.popleft(); o.append(v)
        for u in sorted(adj[v]):
            if u not in seen and len(adj[u])>1: seen.add(u); q.append(u)
    for v in list(o):
        for u in sorted(adj[v]):
            if len(adj[u])==1: o.append(u)
    return o
def peel_reverse(adj):
    n=len(adj); deg=[len(a) for a in adj]; gone=[False]*n; layers=[]; rem=n
    layer=[v for v in range(n) if deg[v]<=1]
    while rem>0:
        layers.append(layer); rem-=len(layer); nxt=[]
        for v in layer: gone[v]=True
        for v in layer:
            for u in adj[v]:
                if not gone[u]:
                    deg[u]-=1
                    if deg[u]==1 and u not in nxt: nxt.append(u)
        layer=nxt
    pos={}; o=[]
    for L in layers[::-1]:
        L=sorted(L,key=lambda v:(min([pos[u] for u in adj[v] if u in pos] or [-1]),v))
        for v in L: pos[v]=len(o); o.append(v)
    return [o]
def valid(adj,o):
    if len(set(o))!=len(adj): return False
    seen=set()
    for i,v in enumerate(o):
        if i==0: seen.add(v); continue
        if not any(u in seen for u in adj[v]): return False
        seen.add(v)
    return True
def fixfirst(adj,o):
    # first two must be adjacent: guaranteed when prefix connected
    return o
def R(adj,rule):
    n=len(adj); V=range(n)
    maxd=max(len(a) for a in adj); leaves=[v for v in V if len(adj[v])==1]
    inner=[v for v in V if len(adj[v])>1] or [0]
    if rule=="bfs_center": return [bfs(adj,r) for r in centers(adj)]
    if rule=="bfs_maxdeg": return [bfs(adj,r) for r in V if len(adj[r])==maxd]
    if rule=="bfs_leaf": return [bfs(adj,r) for r in leaves]
    if rule=="dfs_center": return [dfs(adj,r) for r in centers(adj)]
    if rule=="dfs_maxdeg": return [dfs(adj,r) for r in V if len(adj[r])==maxd]
    if rule=="dfs_leaf": return [dfs(adj,r) for r in leaves]
    if rule=="longest_path_first": return [longest_path_first(adj,0),longest_path_first(adj,1)]
    if rule=="large_first_center": return [dfs_size(adj,r,True) for r in centers(adj)]
    if rule=="large_first_any": return [dfs_size(adj,r,True) for r in V]
    if rule=="small_first_center": return [dfs_size(adj,r,False) for r in centers(adj)]
    if rule=="small_first_any": return [dfs_size(adj,r,False) for r in V]
    if rule=="leaves_last": return [leaves_last(adj,r) for r in inner]
    if rule=="peel_reverse": return peel_reverse(adj)
    # own rules
    if rule=="deg_desc_prim": return [prim(adj,r,lambda u,p,d:(-len(adj[u]),u)) for r in V]      # biggest degree next
    if rule=="deg_asc_prim": return [prim(adj,r,lambda u,p,d:(len(adj[u]),u)) for r in V]       # smallest degree next (leaves late)
    if rule=="deepest_prim": return [prim(adj,r,lambda u,p,d:(-d,u)) for r in V]               # deepest frontier first
    if rule=="spine_ribs": # diameter path then branches by depth-then-size: same as longest_path_first but ribs depth-first
        res=[]
        for orient in (0,1):
            p=diam_path(adj); p=p[::-1] if orient else p
            o=list(p); seen=set(p)
            for v in p:
                for u in sorted(adj[v]):
                    if u not in seen:
                        for x in dfs(adj,u,key=lambda a,b:a) : pass
                        sub=[]; 
                        def go(w,pp):
                            sub.append(w); seen.add(w)
                            for z in sorted(adj[w]):
                                if z!=pp and z not in seen: go(z,w)
                        go(u,v); o+=sub
            res.append(o)
        return res
    if rule=="random":
        rng=random.Random(12345+n); r=rng.choice(list(V)); seen={r}; fr=[u for u in adj[r]]; o=[r]
        while fr:
            u=fr.pop(rng.randrange(len(fr))); o.append(u); seen.add(u)
            fr+=[w for w in adj[u] if w not in seen]
        return [o]
    raise KeyError(rule)
ALLRULES=["bfs_center","bfs_maxdeg","bfs_leaf","dfs_center","dfs_maxdeg","dfs_leaf","longest_path_first",
 "large_first_center","large_first_any","small_first_center","small_first_any","leaves_last","peel_reverse",
 "deg_desc_prim","deg_asc_prim","deepest_prim","spine_ribs","random"]
import os
RULES=os.environ["RULES"].split(",") if os.environ.get("RULES") else ALLRULES
