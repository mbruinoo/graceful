# point 1: trees of the class by a definition of my own, against the words
import sys
from common import build
def canon(adj):
    n=len(adj); deg=[len(a) for a in adj]; layer=[i for i in range(n) if deg[i]<=1]; left=n
    while left>2:
        left-=len(layer); nx=[]
        for u in layer:
            for v in adj[u]:
                deg[v]-=1
                if deg[v]==1: nx.append(v)
        layer=nx
    def h(u,p): return "("+"".join(sorted(h(v,u) for v in adj[u] if v!=p))+")"
    return min(h(c,-1) for c in layer)
def lobster(adj):
    n=len(adj)
    core=set(range(n))
    for _ in range(2): core={u for u in core if sum(v in core for v in adj[u])>1}
    return all(sum(v in core for v in adj[u])<=2 for u in core)
def inclass(adj):
    n=len(adj); leaves=[i for i in range(n) if len(adj[i])==1]
    def path(a,b):
        par={a:None}; st=[a]
        while st:
            u=st.pop()
            for v in adj[u]:
                if v not in par: par[v]=u; st.append(v)
        P=[b]
        while P[-1]!=a: P.append(par[P[-1]])
        return P
    for i,a in enumerate(leaves):
        for b in leaves[i+1:]:
            P=path(a,b); S=set(P); ok=True
            for s in P[1:-1]:
                br=[c for c in adj[s] if c not in S]
                for c in br:
                    if any(len(adj[g])!=1 for g in adj[c] if g!=s): ok=False
                if not ok: break
                k=sorted(len(adj[c])-1 for c in br)
                if len(k)>2 or (len(k)==2 and not (k[0]==0 and k[1]<=2)): ok=False; break
            if ok: return True
    return False
def words(L,target,cur=""):
    from common import BR
    for ch in L:
        sz=1+sum(1+k for k in BR[ch])
        if len(cur) and False: pass
        if sz<target: yield from words(L,target-sz,cur+ch)
        elif sz==target: yield cur+ch
N=int(sys.argv[1]) if __name__=="__main__" else 0
level={canon([[1],[0]]):[[1],[0]]} if N else {}
for n in range(3,N+1):
    nx={}
    for adj in level.values():
        for u in range(len(adj)):
            if len(adj[u])<4:
                a=[list(x) for x in adj]; a[u].append(len(adj)); a.append([u])
                c=canon(a)
                if c not in nx and lobster(a): nx[c]=a
    level=nx
    if n<5: continue
    mine={c for c,a in level.items() if inclass(a)}
    W=set()
    for w in words('012abcde',n-2):
        m,E,_,_=build(w+'e',True)
        assert m==n
        a=[[] for _ in range(m)]
        for u,v in E: a[u].append(v); a[v].append(u)
        W.add(canon(a))
    print(n,"lobsters",len(level),"class",len(mine),"words",len(W),"only class",len(mine-W),"only words",len(W-mine),flush=True)
