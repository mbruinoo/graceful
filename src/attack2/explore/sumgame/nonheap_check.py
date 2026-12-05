"""Independent check (pure Python, brute force over label vectors) of two claims about sum labellings
WITHOUT the growth condition (= odd harmonious = bigraceful labellings):
  (1) every vertex of every tree on n vertices has label 0 in some sum labelling;
  (2) the middle edge of the path P6 is never the sum-0 edge (and list all trees on n vertices with an
      edge that is never the sum-0 edge).
Usage: python3 nonheap_check.py n     (n <= 8 is quick)"""
import sys, itertools, warnings, networkx as nx
warnings.filterwarnings("ignore")
n = int(sys.argv[1]); q = n - 1
def labellings(T):
    col = nx.bipartite.color(T); A = [v for v in T if col[v] == 0]; B = [v for v in T if col[v] == 1]
    for la in itertools.permutations(range(q), len(A)):
        a = dict(zip(A, la))
        # b determined greedily is not possible; brute force over B too
        for lb in itertools.permutations(range(q), len(B)):
            lab = dict(a); lab.update(zip(B, lb))
            s = sorted(lab[u] + lab[v] for u, v in T.edges())
            if s == list(range(q)): yield lab
bad_v = 0; bad_e = []
for T in nx.nonisomorphic_trees(n):
    zero_v = set(); zero_e = set()
    for lab in labellings(T):
        for v in T:
            if lab[v] == 0: zero_v.add(v)
        for u, v in T.edges():
            if lab[u] == 0 and lab[v] == 0: zero_e.add(frozenset((u, v)))
    bad_v += sum(1 for v in T if v not in zero_v)
    for u, v in T.edges():
        if frozenset((u, v)) not in zero_e: bad_e.append((sorted(T.edges()), (u, v)))
print(f"n={n}: vertices never labelled 0: {bad_v}; edges never the sum-0 edge: {len(bad_e)}")
for e in bad_e[:4]: print("  ", e)
