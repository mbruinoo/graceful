"""One tree per line as 2(n-1) numbers (needs networkx): python3 trees.py n"""
import sys
import networkx as nx
for T in nx.nonisomorphic_trees(int(sys.argv[1])):
    print(*[x for e in T.edges() for x in e])
