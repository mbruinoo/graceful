# Candidate (efficiency session, 19 Dec): every tree has a graceful line in which EVERY dot can take a new leaf by an
# order-preserving gap insert with no further change.  Exhaustive: all trees on n vertices, all graceful labellings.
#   python3 host.py N        prints, per n, trees with such a line / trees, and the best coverage for trees without
import sys, networkx as nx
def labellings(n,E,adj):
    order=[0]; par={0:None}
    for v in order:
        for w in adj[v]:
            if w not in par: par[w]=v; order.append(w)
    p=[None]*n; out=[]
    def rec(i,occ,ds):
        if i==n: out.append(tuple(p)); return
        v=order[i]
        for t in range(n):
            if occ>>t&1: continue
            if i:
                d=abs(t-p[par[v]])
                if ds>>d&1: continue
                nd=ds|1<<d
            else: nd=ds
            p[v]=t; rec(i+1,occ|1<<t,nd)
        p[v]=None
    rec(0,0,0); return out
def hosts(n,E,p):
    """set of dots v that can take a leaf by some gap insert"""
    ok=set()
    for t in range(n+1):                      # new label t; old labels >= t shift up
        q=[x+1 if x>=t else x for x in p]; ds=set(abs(q[a]-q[b]) for a,b in E)
        if len(ds)<n-1: continue
        miss=[d for d in range(1,n+1) if d not in ds]
        if len(miss)!=1: continue
        for v in range(n):
            if abs(q[v]-t)==miss[0]: ok.add(v)
    return ok
for n in range(3,int(sys.argv[1])+1):
    tot=good=0; worst=None
    for T in nx.nonisomorphic_trees(n):
        E=list(T.edges()); adj=[list(T[v]) for v in range(n)]; best=0
        for p in labellings(n,E,adj):
            h=len(hosts(n,E,p))
            if h>best: best=h
            if best==n: break
        tot+=1; good+=best==n
        if best<n and (worst is None or best<worst[0]): worst=(best,E)
    print('n=%d: %d of %d trees have a line where every dot can take a leaf'%(n,good,tot), '' if worst is None else '| worst tree: best line serves %d of %d dots, edges %s'%(worst[0],n,worst[1]),flush=True)
