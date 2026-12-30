import sys,networkx as nx
n=int(sys.argv[1])
for T in nx.nonisomorphic_trees(n):
    p={w:v for v,w in nx.bfs_edges(T,0)}; o=[0]+[w for _,w in nx.bfs_edges(T,0)]; ix={v:i for i,v in enumerate(o)}; print(n,*[ix[p[v]] for v in o[1:]])
