"""Mine the peelable lines. For every tree on n dots, every leaf l (parent p), every graceful line from which l
peels: record the leaf's bracket length d, the leaf slot x, the parent slot. Also checks the bracket rule:
peelable  iff  every bracket longer than d passes over slot x and no bracket shorter than d does.
Usage: python3 leafpeelmine.py M"""
import sys
from collections import Counter
import networkx as nx
from leafpeel import lines

def main():
    M = int(sys.argv[1])
    for n in range(4, M+1):
        cd = Counter(); always = None; pairs = 0; rule_bad = 0; npeel = 0; nlines = 0
        odd = []; pair_has = Counter(); mind = Counter()
        for T in nx.nonisomorphic_trees(n):
            adj = [list(T[v]) for v in range(n)]
            order = [0]; par = [-1]*n; seen = {0}
            for v in order:
                for w in adj[v]:
                    if w not in seen: seen.add(w); par[w] = v; order.append(w)
            leaves = [v for v in range(n) if len(adj[v]) == 1]; E = list(T.edges())
            ds = {l: set() for l in leaves}; fl = {l: set() for l in leaves}
            for lab in lines(n, adj, order, par):
                nlines += 1
                for l in leaves:
                    x = lab[l]; p = adj[l][0]; d = abs(x-lab[p])
                    c = [y - (y > x) for y in lab]
                    peel = len({abs(c[a]-c[b]) for a, b in E if a != l and b != l}) == n-2
                    rule = all(((min(lab[a], lab[b]) < x < max(lab[a], lab[b])) == (abs(lab[a]-lab[b]) > d)) for a, b in E if l not in (a, b))
                    rule_bad += peel != rule
                    if peel:
                        npeel += 1; cd[d] += 1; ds[l].add(d)
                        if x in (0, n-1): fl[l].add("leaf at an end")
                        if lab[p] in (0, n-1): fl[l].add("parent at an end")
                        if lab[p] in (0, n-1) or x in (0, n-1): fl[l].add("leaf or parent at an end")
            for l in leaves:
                pairs += 1; always = set(ds[l]) if always is None else always & ds[l]
                for f in fl[l]: pair_has[f] += 1
                for d in ds[l]: pair_has["d=%d" % d] += 1
                mind[min(ds[l])] += 1
                if min(ds[l]) > 2: odd.append((sorted(E), l, sorted(ds[l])))
        print("n=%d pairs %d; graceful lines %d; peels %d; bracket rule disagreements %d" % (n, pairs, nlines, npeel, rule_bad))
        print("  pairs having a peel with leaf bracket d:", " ".join("%d:%d" % (d, pair_has["d=%d" % d]) for d in range(1, n)))
        print("  d present for every pair:", sorted(always), "| smallest d per pair:", dict(sorted(mind.items())))
        print("  pairs with a peel where:", {k: v for k, v in pair_has.items() if not k.startswith("d=")}, flush=True)
        for o in odd: print("  no peel with d of 1 or 2:", o, flush=True)
if __name__ == "__main__": main()
