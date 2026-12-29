#!/usr/bin/env python3
"""Exhaustive search for alpha-labellings (places per colour, edge sums 0..n-2 once each); subdivided 1/3-trees."""
import sys
def alpha(n, edges):
    adj=[[] for _ in range(n)]
    for x,y in edges: adj[x].append(y); adj[y].append(x)
    col=[None]*n; col[0]=0; order=[0]
    for v in order:
        for u in adj[v]:
            if col[u] is None: col[u]=1-col[v]; order.append(u)
    size=[col.count(0),col.count(1)]; pl=[None]*n; used=[set(),set()]; sums=set()
    pos={v:i for i,v in enumerate(order)}
    par={v:next((u for u in adj[v] if pos[u]<pos[v]),None) for v in order}
    def go(i):
        if i==n: return True
        v=order[i]; c=col[v]
        for p in range(size[c]):
            if p in used[c]: continue
            s=None
            if par[v] is not None:
                s=p+pl[par[v]]
                if s in sums: continue
                sums.add(s)
            pl[v]=p; used[c].add(p)
            if go(i+1): return True
            used[c].discard(p)
            if s is not None: sums.discard(s)
        return False
    return go(0)
def subdivide(a, edges):
    out=[]
    for k,(x,y) in enumerate(edges): out+=[(x,a+k),(a+k,y)]
    return a+len(edges), out
def comb(internal):            # caterpillar with all degrees 1 or 3
    e=[(i,i+1) for i in range(internal-1)]; n=internal
    for i in range(internal):
        for _ in range(3-(1 if internal>1 and i in (0,internal-1) else 2 if internal>1 else 0)): e.append((i,n)); n+=1
    return n,e
for k in (1,2,3,4):
    a,e=comb(k); n,f=subdivide(a,e)
    print(f"C comb a={a} -> {n} nodes: alpha-labelling {'found' if alpha(n,f) else 'NONE (exhaustive)'}",flush=True)
