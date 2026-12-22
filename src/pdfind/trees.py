# trees.py N max|all: every tree on N nodes rooted at each node of largest degree (max) or at every node (all), one per symmetry class
import sys,networkx as nx
from pdlib import *
N=int(sys.argv[1]);out=set()
for T in nx.nonisomorphic_trees(N):
    E=list(T.edges());d=dict(T.degree());M=max(d.values())
    for v in T:
        if sys.argv[2]=='all' or d[v]==M: out.add(canon(E,v))
print('\n'.join(sorted(out)))
