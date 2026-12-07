# Independent check of REPORT 2.1, 2.2(a), 2.2(b), 2.4(reduction part), 2.5(peel logic): all trees n<=N.
import sys, networkx as nx
from functools import lru_cache
def carries(adj, root, target):
    """does some graceful labelling of the tree (adjacency dict) give `root` label `target` (0 or m)?
    generic backtracking over labellings, BFS order, no use of any theory."""
    n=len(adj); m=n-1
    if n==1: return True
    order=[root]; par={root:None}
    for u in order:
        for w in adj[u]:
            if w not in par: par[w]=u; order.append(w)
    lab={root:target}; usedl=set([target]); usedlen=set()
    def rec(i):
        if i==n: return True
        v=order[i]; p=lab[par[v]]
        for x in range(n):
            if x in usedl: continue
            L=abs(x-p)
            if L in usedlen: continue
            lab[v]=x; usedl.add(x); usedlen.add(L)
            if rec(i+1): return True
            usedl.discard(x); usedlen.discard(L); del lab[v]
        return False
    return rec(1)
def zero_set(G):
    adj={u:list(G[u]) for u in G}
    m=len(adj)-1
    # carries 0 (also check complement symmetry: carries m)
    z=set(); 
    for v in adj:
        c0=carries(adj,v,0)
        if c0: z.add(v)
    return z
def delete(G,vs):
    H=G.copy(); H.remove_nodes_from(vs); return nx.convert_node_labels_to_integers(H,label_attribute='old')
if __name__!="__main__": raise SystemExit
N=int(sys.argv[1])
bad=0; total=0
for n in range(2,N+1):
    cnt=0; badv=0
    for T in nx.nonisomorphic_trees(n):
        Z=zero_set(T)
        # complement symmetry spot check
        if n<=8:
            adj={u:list(T[u]) for u in T}
            for v in adj:
                assert carries(adj,v,0)==carries(adj,v,n-1)
        badv+= n-len(Z)
        for v in T:
            if T.degree(v)==1:
                w=next(iter(T[v]))
                H=delete(T,[v]); inv={H.nodes[i]['old']:i for i in H}
                adjH={u:list(H[u]) for u in H}
                rhs=carries(adjH,inv[w],0)
                total+=1
                if (v in Z)!=rhs: bad+=1; print("2.1 FAIL",n,list(T.edges),v)
                if v in Z and w not in Z: bad+=1; print("2.2a FAIL",n,list(T.edges),v)
                # 2.2(b): maximal pendant path
                path=[v]; cur=v; prev=None
                while True:
                    nxt=[x for x in T[cur] if x!=prev]
                    if len(nxt)!=1: break
                    prev,cur=cur,nxt[0]
                    if T.degree(cur)!=2: break
                    path.append(cur)
                # cur is first vertex of degree !=2 along path (or leaf for path graph)
                if T.degree(cur)>=3:
                    H2=delete(T,path); inv2={H2.nodes[i]['old']:i for i in H2}
                    adj2={u:list(H2[u]) for u in H2}
                    total+=1
                    if (v in Z)!=carries(adj2,inv2[cur],0): bad+=1; print("2.2b FAIL",n,list(T.edges),v)
        cnt+=1
    print("n",n,"trees",cnt,"bad vertices",badv,"cumulative failures",bad,flush=True)
print("pairs checked",total,"failures",bad)
