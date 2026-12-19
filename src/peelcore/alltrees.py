import sys,networkx as nx
from mincore import *
n=int(sys.argv[1]); bad=0; tot=0; seeds={}
for T in nx.nonisomorphic_trees(n):
    tot+=1
    par={0:None}
    for u,v in nx.bfs_edges(T,0): par[v]=u
    sv=Solver(n,par,{})
    res=None
    for c in range(2,n+1):
        subs=connected_subsets(n,sv.nbr,c,{},{})
        seeds_=set()
        for S in subs:
            for ln in graceful_lines(sorted(S),sv.nbr):
                if c>2 and peelable(ln,sv.nbr): continue
                seeds_.add(sv.canon(ln))
        st=[0]
        for sd in seeds_:
            r=sv.grow(sd,st)
            if r is not None: res=(c,sd,r);break
        if res: break
    if res[0]>2:
        bad+=1
        print("tree edges",sorted(T.edges()),"core",res[0],"seed",res[1],"degs",sorted(d for _,d in T.degree()),flush=True)
print("n",n,"trees",tot,"core>2:",bad)
