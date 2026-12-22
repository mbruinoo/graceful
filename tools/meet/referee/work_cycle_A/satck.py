"""C_k line of ANY rooted tree by SAT (own code, referee cycle_A).  usage: satck.py family lo hi secs
families: comb (every inner spine node has one leaf), cat3 (every third), cat5 (every fifth), sp3 (three equal-ish legs), sp4
For each n and each node v of largest degree (up to mirror): least k with a C_k line; UNSAT below it is proved by the solver.
Prints the worst v."""
import sys,time,networkx as nx
from threading import Timer
from pysat.solvers import Solver
def least(T,v,secs,ks=(1,2,3,4,5,6)):
    for k in ks:
        r=ck(T,v,k,secs)
        if r is None: return f"{k}?"
        if r: return k
def ck(T,v,k,secs):
    n=T.number_of_nodes(); N=n-1; pr={b:a for a,b in nx.bfs_edges(T,v)}; nd=list(T); ix={}; 
    def V(*t): return ix.setdefault(t,len(ix)+1)
    S=Solver("glucose4")
    def one(l,least=True):
        if least:S.add_clause(l)
        for i in range(len(l)):
            for j in range(i): S.add_clause([-l[i],-l[j]])
    for u in nd: one([V("y",u,s) for s in range(n)])
    for s in range(n): one([V("y",u,s) for u in nd])
    S.add_clause([V("y",v,0)])
    R=range(1,n)
    for c in R: one([V("P",c,d) for d in R]); one([V("P",d,c) for d in R])
    for w,u in pr.items():
        for c in R:
            for p in range(n):
                if p!=c: S.add_clause([-V("y",w,c),-V("y",u,p),V("P",c,abs(c-p))])
        S.add_clause([-V("y",w,0)])
    for c in R:
        one([V("x",c,L,t) for L in range(1,c+1) for t in range(k)])
        for L in range(1,c+1):
            for t in range(k):
                if (t==0)!=(L==c): S.add_clause([-V("x",c,L,t)]); continue
                for d in R:
                    if d==L: continue
                    q=[-V("x",c,L,t),-V("P",c,d)]
                    if d>L and t+1<k: q.append(V("x",d,L,t+1))
                    S.add_clause(q)
    m=S.solve_limited(expect_interrupt=True) if secs is None else None
    if secs:
        tm=Timer(secs,lambda:S.interrupt()); tm.start(); m=S.solve_limited(expect_interrupt=True); tm.cancel()
    if m:
        M=set(x for x in S.get_model() if x>0); pos={u:s for u in nd for s in range(n) if ix[("y",u,s)] in M}
        L={pos[w]:abs(pos[w]-pos[u]) for w,u in pr.items()}; assert sorted(L.values())==list(R) and pos[v]==0
        for c in L:
            x=L[c];i=1
            while x!=c:x=L[x];i+=1
            assert i<=k
    S.delete(); return m
def cat(n,q):   # spine with a leaf at every q-th inner spine node, exactly n nodes
    T=nx.Graph(); s=[0]; nx_=1; i=0
    while nx_<n:
        T.add_edge(s[-1],nx_); s.append(nx_); nx_+=1; i+=1
        if i%q==0 and nx_<n-1: T.add_edge(s[-1],nx_); nx_+=1
    return T
def legs(n,q):
    T=nx.Graph(); x=1
    for j in range(q):
        p=0
        for _ in range((n-1+j)//q): T.add_edge(p,x);p=x;x+=1
    return T
if __name__=="__main__":
    f,lo,hi,secs=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]); t0=time.time()
    for n in range(lo,hi+1):
        T=cat(n,{"comb":1,"cat3":3,"cat5":5}[f]) if f[0]=="c" else legs(n,int(f[2]))
        assert len(T)==n; D=max(dict(T.degree).values()); vs=[v for v in T if T.degree(v)==D]
        r=[least(T,v,secs) for v in vs]; print(f,"n",n,"D",D,"least longest cycle per v:",*r,f"{time.time()-t0:.0f}s",flush=True)
