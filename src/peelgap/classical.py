"""Which trees have a line with every gap sorted (candidate B)? Classical lines checked. Usage: python3 classical.py M"""
import sys
import networkx as nx
from peelgap import trees, sorted_gaps, lines

def is_caterpillar(T):
    L = [v for v in T if T.degree(v) == 1]
    H = T.copy(); H.remove_nodes_from(L)
    return H.number_of_nodes() == 0 or max(dict(H.degree()).values(), default=0) <= 2

def main():
    M = int(sys.argv[1])
    # classical lines
    for n in range(3, 40):
        zz = []; a, b = 0, n-1
        for i in range(n):
            zz.append(a if i % 2 == 0 else b)
            if i % 2 == 0: a += 1
            else: b -= 1
        E = [(i, i+1) for i in range(n-1)]; lab = zz
        assert sorted(abs(lab[i]-lab[i+1]) for i in range(n-1)) == list(range(1, n))
        ok = len(sorted_gaps(n, lab, E)) == n+1
        st = list(range(n)); E2 = [(0, i) for i in range(1, n)]
        ok2 = len(sorted_gaps(n, st, E2)) == n+1
        if not (ok and ok2): print("FAIL classical at", n, ok, ok2)
    print("zigzag path and star with centre at slot 0: all gaps sorted for n = 3..39")
    for n in range(3, M+1):
        tot = nb = cat = 0; catbad = []; firstbad = None
        for T, adj, order, par, E in trees(n):
            tot += 1; ok = False
            for lab in lines(n, adj, order, par):
                if len(sorted_gaps(n, lab, E)) == n+1: ok = True; break
            if not ok:
                nb += 1
                if firstbad is None: firstbad = sorted(E)
            if is_caterpillar(T):
                cat += 1
                if not ok: catbad.append(sorted(E))
        print("n=%d trees %d, without an all-sorted line %d, caterpillars %d, caterpillars without %d %s first bad %s" % (n, tot, nb, cat, len(catbad), catbad[:1], firstbad), flush=True)
main()
