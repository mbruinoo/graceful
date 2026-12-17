# All non-isomorphic trees on n vertices, part k of P (round robin), as "tN u v u v ..." lines for ldsearch.
import sys, networkx as nx
n, k, P = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
w = sys.stdout.write
for i, T in enumerate(nx.nonisomorphic_trees(n)):
    if i % P == k: w(f"t{i} " + ' '.join(f"{u} {v}" for u, v in T.edges()) + '\n')
