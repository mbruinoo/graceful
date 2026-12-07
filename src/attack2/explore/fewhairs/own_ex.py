import networkx as nx, sys
from own_few import legs, gracefuls
T = nx.Graph([(0,1),(1,2),(2,3),(1,4),(4,5)]); v = 1; m = 5; k = 3; w = 6; n = m+w   # a small tree that is not a spider at v? (v has degree 3)
for g in gracefuls(T, v, m):
    for p in range(2, m+1):
        st = lambda x: x if x < p else x+w
        D = {abs(st(g[a])-st(g[b])) for a, b in T.edges}
        if len(D) < m: continue
        L = legs(set(range(p, p+w)), set(range(1, n+1))-D)
        if L:
            print("old labelling edges:", sorted((min(g[a],g[b]),max(g[a],g[b])) for a,b in T.edges))
            print("gap opened before old label", p, "-> new edges:", sorted((min(st(g[a]),st(g[b])),max(st(g[a]),st(g[b]))) for a,b in T.edges))
            print("new legs from 0:", L); sys.exit()
