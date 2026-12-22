# allpairs.py N [NMIN]: every (T, v), v of largest degree, as a bracket string in the order used by pd.h's str(). Own generator: rooted trees level by level is too many, so via networkx free trees
import sys,networkx as nx
def enc(G,x,p):
    k=sorted((enc(G,y,x) for y in G[x] if y!=p),key=lambda s:(len(s),s));return '('+''.join(k)+')'
n=int(sys.argv[1])
for T in nx.nonisomorphic_trees(n):
    d=dict(T.degree());D=max(d.values())
    for s in sorted({enc(T,x,-1) for x in T if d[x]==D}): print(s)
