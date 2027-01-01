import networkx as nx,sys
for n in map(int,sys.argv[1:]):
    for T in nx.nonisomorphic_trees(n):
        par={v:u for u,v in nx.bfs_edges(T,0)}; order=[0]+[v for u,v in nx.bfs_edges(T,0)]
        idx={v:i for i,v in enumerate(order)}
        print(*[idx[par[v]] for v in order[1:]])
