"""Share of trees with at least k equal branches at one node: all trees of n nodes against the longest-first misses."""
import sys, networkx as nx
def code(g, v, p):
    return "(" + "".join(sorted(code(g, w, v) for w in g[v] if w != p)) + ")"
def most_equal(g):
    best = 0
    for v in g:
        c = [code(g, w, v) for w in g[v]]
        best = max([best] + [c.count(x) for x in set(c)])
    return best
for f in sys.argv[1:]:
    miss = {}
    for l in open(f):
        n, *es = l.split()
        miss.setdefault(int(n), []).append(nx.Graph([tuple(e.split("-")) for e in es]))
    for n in (11, 12, 13):
        every = list(nx.nonisomorphic_trees(n))
        for k in (2, 3):
            a = sum(most_equal(g) >= k for g in every); b = sum(most_equal(g) >= k for g in miss.get(n, []))
            print(f"{f} n={n} at least {k} equal branches: all trees {a}/{len(every)}, missed {b}/{len(miss.get(n, []))}")
