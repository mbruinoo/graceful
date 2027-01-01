"""random50.py SEED COUNT [n] [secs]: random labelled trees on n nodes (Pruefer), v = a random node of 3 or more neighbours.
Cuts off a union T' of branches at some w (not holding v) with a quarter of the edges or more; asks a SAT solver for a hole with k>=2."""
import sys, random, threading
import networkx as nx
from pysat.solvers import Solver
def solve(P,v,w,t,N,k,c,e,secs):
    hole={c+e*k*x for x in range(1,t+1)}
    if min(hole)<1 or max(hole)>=N: return None
    nums=[i for i in range(N) if i not in hole]; lens=[l for l in range(1,N) if l%k or l>k*t]
    nodes=list(P); X={};cnt=0
    for u in nodes:
        for i in nums: cnt+=1;X[u,i]=cnt
    E=list(P.edges);Y={}
    for j in range(len(E)):
        for l in lens: cnt+=1;Y[j,l]=cnt
    s=Solver(name="glucose4")
    def one(L):
        nonlocal cnt
        s.add_clause(L); prev=None                  # sequential at-most-one
        for x in L:
            cnt+=1;r=cnt;s.add_clause([-x,r])
            if prev: s.add_clause([-prev,r]);s.add_clause([-prev,-x])
            prev=r
    for u in nodes: one([X[u,i] for i in nums])
    for i in nums: one([X[u,i] for u in nodes])
    for j in range(len(E)): one([Y[j,l] for l in lens])
    for l in lens: one([Y[j,l] for j in range(len(E))])
    ok=set(lens)
    for j,(a,b) in enumerate(E):
        for i in nums:
            for h in nums:
                if i==h: continue
                l=abs(i-h)
                s.add_clause([-X[a,i],-X[b,h],Y[j,l]] if l in ok else [-X[a,i],-X[b,h]])
            for l in lens: s.add_clause([-X[a,i],-Y[j,l]]+[X[b,h] for h in (i-l,i+l) if (b,h) in X])
    s.add_clause([X[v,0]])
    if w!=v: s.add_clause([X[w,c]])
    tm=threading.Timer(secs,lambda:s.interrupt());tm.start()
    r=s.solve_limited(expect_interrupt=True);tm.cancel(); f=None
    if r:
        M=set(x for x in s.get_model() if x>0); f={u:i for (u,i),x in X.items() if x in M}
        assert sorted(f.values())==nums and sorted(abs(f[a]-f[b]) for a,b in E)==lens and f[v]==0 and f[w]==c
    s.delete(); return f
def main():
    seed,count=int(sys.argv[1]),int(sys.argv[2]); n=int(sys.argv[3]) if len(sys.argv)>3 else 50; secs=float(sys.argv[4]) if len(sys.argv)>4 else 30
    R=random.Random(seed); got=0
    for z in range(count):
        T=nx.from_prufer_sequence([R.randrange(n) for _ in range(n-2)])
        v=R.choice([u for u in T if T.degree(u)>=3]); B=nx.bfs_tree(T,v); cs=[]
        sz={u:1+len(nx.descendants(B,u)) for u in T}
        for w in T:
            for _ in range(30):
                S=[u for u in B[w] if R.random()<.5]; t=sum(sz[u] for u in S)
                if (n-1)/4<=t<=(n-1)/2.2: cs.append((t,w,tuple(sorted(S))))
        cs=sorted(set(cs)); res=None; tries=0
        for t,w,S in cs[:3]:
            D=set()
            for u in S: D|={u}|nx.descendants(B,u)
            P=T.subgraph(set(T)-D)
            for k in (3,2):
                good=[(c,e) for c in range(1,n) for e in (1,-1) if 0<c+e*k*t<n and not (e<0 and c%k==0 and c<=k*t)] if w!=v else ([(0,1)] if k*t<n else [])
                if not good: continue
                c,e=R.choice(good); tries+=1
                if solve(P,v,w,t,n,k,c,e,secs): res=(t,k,c,e,w==v);break
            if res: break
        got+=bool(res); print("tree",z,"cuts",len(cs),"tries",tries,"found t,k,c,e,w=v:",res,flush=True)
    print("n",n,"found",got,"of",count)
main()
