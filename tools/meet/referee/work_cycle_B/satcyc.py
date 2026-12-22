"""Any tree, exact by SAT: is there a graceful line with v on slot 0 and all cycles of pi of length <= k?
satcyc.py family secs n1 n2 ...   families: comb (spine, one leaf on every spine node), half (leaf on every second spine node), cubic (random, inner degrees 3), broom3
For each v of largest degree (up to symmetry) prints the least k; '?k' = clock ran out at k."""
import sys,random,networkx as nx,threading,time
from pysat.solvers import Cadical153,Solver
from pysat.card import CardEnc
def model(T,v,k):
    n=T.number_of_nodes();N=n-1;c=[0]
    def new():c[0]+=1;return c[0]
    par=dict((b,a) for a,b in nx.bfs_edges(T,v)); V=[v]+list(par); cl=[]
    x={(u,s):new() for u in V for s in range(n)}
    y={(s,d,e):new() for s in range(1,n) for d in range(1,n) for e in(1,-1) if 0<=s+e*d<=N}
    L={(s,d):new() for s in range(1,n) for d in range(1,n)}
    b={(s,r):new() for s in range(1,n) for r in range(1,s+1)}
    def one(l):
        cl.append(l)
        for i in range(len(l)):
            for j in range(i):cl.append([-l[i],-l[j]])
    for u in V:one([x[u,s] for s in range(n)])
    for s in range(n):one([x[u,s] for u in V])
    cl.append([x[v,0]])
    for s in range(1,n):one([L[s,d] for d in range(1,n)]);one([y[s,d,e] for d in range(1,n) for e in(1,-1) if (s,d,e) in y]);one([b[s,r] for r in range(1,s+1)])
    for d in range(1,n):one([L[s,d] for s in range(1,n)])
    for (s,d,e),z in y.items():
        cl.append([-z,L[s,d]])
        for u in par:cl.append([-z,-x[u,s],x[par[u],s+e*d]]);cl.append([-z,-x[par[u],s+e*d],x[u,s]]) if T.degree(par[u])-(par[u]!=v)==1 else None
    for s in range(1,n):
        for d in range(1,n):
            for r in range(1,s+1):
                if r<=d:cl.append([-L[s,d],-b[s,r],b[d,r]])
                else:cl.append([-L[s,d],-b[s,r]])
        for r in range(1,s):cl.append([-b[s,r],b[r,r]])
    for r in range(1,n):
        l=[b[s,r] for s in range(r,n)]
        if len(l)>k:
            E=CardEnc.atmost(lits=l,bound=k,top_id=c[0],encoding=1);c[0]=max(c[0],E.nv);cl+=E.clauses
    # twin leaves in order
    for u in V:
        t=[w for w in T[u] if w!=par.get(u) and T.degree(w)==1]
        for a,q in zip(t,t[1:]):
            for s in range(n):cl+= [[-x[a,s],-x[q,z]] for z in range(s)]
    return x,cl,V,par
def solve(T,v,k,secs):
    x,cl,V,par=model(T,v,k); S=Solver('glucose4',bootstrap_with=cl); tm=threading.Timer(secs,S.interrupt);tm.start()
    r=S.solve_limited(expect_interrupt=True);tm.cancel()
    if r:
        m=set(a for a in S.get_model() if a>0);pos={u:s for u in V for s in range(len(V)) if x[u,s] in m}
        pi={pos[u]:abs(pos[u]-pos[par[u]]) for u in par}; assert sorted(pi.values())==list(range(1,len(V))) and pos[v]==0 and len(set(pos.values()))==len(V)
        for s in pi:
            t=pi[s];j=1
            while t!=s:t=pi[t];j+=1
            assert j<=k
    S.delete();return r
def fam(f,n):
    G=nx.Graph()
    if f in('comb','half'):
        st=1 if f=='comb' else 2;m=0;i=0
        prev=None
        while m<n:
            G.add_node(m);cur=m;m+=1
            if prev is not None:G.add_edge(prev,cur)
            prev=cur
            if i%st==0 and m<n and i>0:G.add_edge(cur,m);m+=1
            i+=1
    elif f=='cubic':
        random.seed(n);G.add_edge(0,1)
        while len(G)<n-1:
            l=random.choice([u for u in G if G.degree(u)==1]);z=len(G);G.add_edge(l,z);G.add_edge(l,z+1)
    return G
if __name__=="__main__":
    f,secs=sys.argv[1],float(sys.argv[2])
    for n in map(int,sys.argv[3:]):
        T=fam(f,n);D=max(d for _,d in T.degree());seen=set();out=[]
        for v in T:
            if T.degree(v)<D:continue
            key=nx.weisfeiler_lehman_graph_hash(nx.contracted_nodes(T,v,v),iterations=n) if 0 else tuple(sorted(nx.single_source_shortest_path_length(T,v).values()))
            H=T.copy();nx.set_node_attributes(H,{u:int(u==v) for u in H},'r');h=nx.weisfeiler_lehman_graph_hash(H,node_attr='r',iterations=n)
            if h in seen:continue
            seen.add(h);k=1;q=''
            while True:
                r=solve(T,v,k,secs)
                if r:break
                if r is None:q+='?%d'%k
                k+=1
                if k>8:break
            out.append(str(k)+q)
        print(f,'n',len(T),'largest degree',D,'least longest cycle, each v:',' '.join(out),flush=True)
