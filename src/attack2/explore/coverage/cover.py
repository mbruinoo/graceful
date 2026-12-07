# What share of all trees on n vertices is covered by Theorem F (README §15) on top of a small graceful core?
# A tree is "F-covered" if it has a vertex v, a >= 0 pendant leaves and b >= 1 pendant two-edge legs at v such that
# the rest T' (m edges, m >= 1) satisfies 2a+b >= 2m+1 (b odd) / 2m+2 (b even) and T' has a graceful labelling with v = 0.
# Compared with two classical classes that are easy to test: caterpillars (Rosa) and diameter <= 5 (Hrnciar-Haviar).
import sys, networkx as nx
from functools import lru_cache
def graceful_zero(T, v):
    nodes = list(T.nodes()); m = T.number_of_edges()
    if m == 0: return True
    order = list(nx.bfs_tree(T, v)); par = dict(nx.bfs_predecessors(T, v)); lab = {v: 0}; usedL = {0}; usedD = set()
    def rec(i):
        if i == len(order): return True
        x = order[i]; pl = lab[par[x]]
        for l in range(1, m + 1):
            d = abs(l - pl)
            if l in usedL or d in usedD: continue
            lab[x] = l; usedL.add(l); usedD.add(d)
            if rec(i + 1): return True
            usedL.discard(l); usedD.discard(d); del lab[x]
        return False
    return rec(1)
def covered(T):
    n = T.number_of_nodes()
    for v in T.nodes():
        leaves = [u for u in T[v] if T.degree(u) == 1]
        legs = [u for u in T[v] if T.degree(u) == 2 and any(T.degree(w) == 1 for w in T[u] if w != v)]
        for b in range(len(legs), 0, -1):
            for a in range(len(leaves), -1, -1):
                m = n - 1 - a - 2 * b
                if m < 1 or 2 * a + b < 2 * m + (1 if b % 2 else 2): continue
                R = T.copy(); R.remove_nodes_from(leaves[:a])
                for u in legs[:b]: R.remove_nodes_from([w for w in T[u] if w != v] + [u])
                if graceful_zero(R, v): return True
    return False
def caterpillar(T):
    S = T.subgraph([x for x in T if T.degree(x) > 1]); return S.number_of_nodes() == 0 or max(dict(S.degree()).values()) <= 2
if __name__ == "__main__":
  for n in range(6, int(sys.argv[1]) + 1):
      tot = cov = new = cat = d5 = 0
      for T in nx.nonisomorphic_trees(n):
          tot += 1; c = covered(T); k = caterpillar(T); d = nx.diameter(T) <= 5
          cov += c; cat += k; d5 += d; new += c and not k and not d
      print(f"n={n}: trees {tot}; caterpillars {cat} ({100*cat/tot:.1f}%); diameter<=5 {d5} ({100*d5/tot:.1f}%); F-covered {cov} ({100*cov/tot:.2f}%); F-covered and in neither classical class {new} ({100*new/tot:.3f}%)", flush=True)
