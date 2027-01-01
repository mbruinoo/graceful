import networkx as nx
# all trees on 1..N nodes: "n u v u v ..."
import sys
for n in range(1, int(sys.argv[1]) + 1):
    L = [nx.empty_graph(1)] if n == 1 else list(nx.nonisomorphic_trees(n))
    for T in L:
        print(n, *[x for e in T.edges() for x in e])
