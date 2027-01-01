"""Trees whose only even-degree node is the hub: which labels can the hub carry?
Exhaustive over graceful labellings (place lengths N, N-1, ... ; each joins the built edges' nodes anywhere).
Claim: only even labels, since sum of labels = sum of lengths = sum over odd-degree nodes of labels (mod 2)."""
import sys, collections
def labels_of(n, edges, v):
    N=n-1; adj=[[] for _ in range(n)]
    for a,b in edges: adj[a].append(b); adj[b].append(a)
    res=collections.Counter()
    # order nodes by BFS from v, assign labels
    for lab0 in range(n):
        order=[v]; par={v:None}
        for u in order:
            for w in sorted(adj[u], key=lambda w:-len(adj[w])):
                if w not in par: par[w]=u; order.append(w)
        f={v:lab0}
        def rec(k,ul,ud):
            if k==n: return 1
            w=order[k]; p=f[par[w]]; t=0
            for x in range(n):
                d=abs(x-p)
                if ul>>x&1 or d==0 or ud>>d&1: continue
                # equal leaves of one parent: increasing order only
                q=order[k-1]
                if par[q]==par[w] and len(adj[q])==len(adj[w])==1 and f[q]>x: continue
                f[w]=x
                if rec(k+1,ul|1<<x,ud|1<<d): return 1
            return 0
        if rec(1,1<<lab0,0): res[lab0]=1
    return sorted(res)
for hubleaves,spine in ((3,1),(3,2),(5,1),(5,2),(3,3),(5,3)):
    # hub 0, leaves, then a path of `spine` nodes of degree 3 hanging at the hub
    e=[(0,i) for i in range(1,hubleaves+1)]; n=hubleaves+1; prev=0
    for s in range(spine):
        e+=[(prev,n),(n,n+1)]; prev=n; n+=2
    e.append((prev,n)); n+=1
    deg=collections.Counter(x for ed in e for x in ed)
    assert [v for v in deg if deg[v]%2==0]==[0]
    L=labels_of(n,e,0); print('n',n,'hub degree',deg[0],'hub labels possible',L); assert all(x%2==0 for x in L)
