"""k = 1, 2: the gap must sit on the unit bracket (second lengths are {1} or {1,3}).  For a tree and vertex,
list every graceful labelling and say why the unique candidate cut fails."""
import sys, itertools, collections
import networkx as nx
from dump import solve
def run(edges, u, k):
    T = nx.Graph(edges); m = T.number_of_edges(); w = 2*k
    nodes = sorted(T.nodes); others = [v for v in nodes]
    why = collections.Counter(); okc = 0
    # enumerate graceful labellings by permutations (small trees only)
    for perm in itertools.permutations(range(m+1)):
        g = dict(zip(nodes, perm))
        if len({abs(g[a]-g[b]) for a, b in edges}) < m: continue
        unit = [(a, b) for a, b in edges if abs(g[a]-g[b]) == 1][0]
        p = max(g[unit[0]], g[unit[1]])
        st = lambda v: v if v < p else v + w
        D = {abs(st(g[a])-st(g[b])) for a, b in edges}
        if len(D) < m: why['stretch at the unit bracket collides'] += 1; continue
        R = set(range(1, m+w+1)) - D; x = st(g[u]); dd = p - x if x < p else x - (p+w-1)
        if k == 2 and 3 not in R: why['3 not free'] += 1; continue
        if solve(x, p, w, R) is None: why['free lengths %s, u at distance %d' % (sorted(R - ({1} if k == 1 else {1, 3})), dd)] += 1
        else: okc += 1
    return okc, why
if __name__ == "__main__":
    E = [(1,0),(1,2),(1,3),(1,4),(1,5),(0,6),(0,8),(6,7),(8,9)]
    for k in (1, 2):
        ok, why = run(E, 7, k); print("k=%d works in %d labellings; failures:" % (k, ok))
        for r, c in why.most_common(): print("   ", c, r)
