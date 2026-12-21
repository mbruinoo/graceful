# missing.py N FILE: list the trees on N vertices whose canonical string is not in FILE (strings written by walk.cpp DUMP)
import sys, networkx as nx
def enc(r,p,A): return "("+"".join(sorted(enc(y,r,A) for y in A[r] if y!=p))+")"
def canon(G):
    A={v:list(G[v]) for v in G}; deg={v:len(A[v]) for v in A}; gone=set(); cur=[v for v in A if deg[v]<=1]; rem=len(A)
    while rem>2:
        nx_=[]
        for x in cur:
            gone.add(x); rem-=1
            for y in A[x]:
                if y not in gone:
                    deg[y]-=1
                    if deg[y]==1: nx_.append(y)
        cur=nx_
    return min(enc(c,-1,A) for c in A if c not in gone)
N=int(sys.argv[1]); have=set(open(sys.argv[2]).read().split())
for G in nx.nonisomorphic_trees(N):
    if canon(G) not in have:
        degs=sorted((d for _,d in G.degree()),reverse=True)
        print("missing:", sorted(G.edges()), "degrees", degs)
