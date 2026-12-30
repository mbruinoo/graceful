import sys, networkx as nx
n=int(sys.argv[1])
for T in nx.nonisomorphic_trees(n):
    r=max(T,key=T.degree); o=[r]; p={r:0}; 
    for u in o:
        for w in T[u]:
            if w not in p or (w!=r and w not in o): p[w]=o.index(u); o.append(w)
    print(*[p[x] for x in o[1:]])
