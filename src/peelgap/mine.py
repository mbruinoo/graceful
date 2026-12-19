"""Mine sorted gaps over all graceful lines of all trees on n dots (n from 4 to M).
Usage: python3 mine.py M"""
import sys
from collections import Counter
from peelgap import trees, sorted_gaps, served_by_rule, lines

def mincover(masks, full):
    masks = sorted(set(masks), key=lambda m: -bin(m).count("1"))
    for r in range(1, 8):
        def rec(i, cur, left):
            if cur == full: return True
            if left == 0: return False
            for j in range(i, len(masks)):
                if rec(j+1, cur | masks[j], left-1): return True
            return False
        if rec(0, 0, r): return r
    return None

def main():
    M = int(sys.argv[1])
    for n in range(4, M+1):
        dist = Counter(); kocc = Counter(); innerdist = Counter()
        cand = Counter(); cex = {}
        bestserve = Counter(); minlines = Counter(); worst = None; nlines = 0
        for T, adj, order, par, E in trees(n):
            maxinner = 0; maxall = 0; allsorted = False; best = 0
            cov_inner = set(); cov_any = set(); masks = []
            for lab in lines(n, adj, order, par):
                nlines += 1
                sg = sorted_gaps(n, lab, E)
                inner = [g for g in sg if 0 < g < n]
                dist[len(sg)] += 1; innerdist[len(inner)] += 1
                for g in inner: kocc[sg[g]] += 1
                srv = served_by_rule(n, lab, E, sg)
                m = 0; mi = set()
                for g, v in srv:
                    m |= 1 << v
                    if 0 < g < n: mi.add(v)
                masks.append(m); cov_any |= {v for _, v in srv}; cov_inner |= mi
                best = max(best, bin(m).count("1")); maxinner = max(maxinner, len(inner))
                if len(sg) == n+1: allsorted = True
            full = (1 << n) - 1
            bestserve[best] += 0
            ml = mincover(masks, full)
            minlines[ml] += 1
            key = lambda c, t: cex.setdefault(c, (sorted(E), t))
            if maxinner < 1: cand["A3: some line has >=3 sorted gaps"] += 1; key("A3", "")
            if not allsorted: cand["B: some line has all gaps sorted"] += 1; key("B", "")
            if len(cov_inner) < n: cand["C: every dot served by an inner sorted gap in some line"] += 1; key("C", sorted(set(range(n))-cov_inner))
            if len(cov_any) < n: cand["D: every dot served by some sorted gap in some line"] += 1; key("D", "")
            if best < n: cand["E: one line serves every dot"] += 1; key("E", best)
            if worst is None or best < worst[0]: worst = (best, sorted(E))
        print("n=%d lines %d" % (n, nlines))
        print("  sorted gaps per line (outer 2 included):", dict(sorted(dist.items())))
        print("  inner sorted gaps per line:", dict(sorted(innerdist.items())))
        print("  k at inner sorted gaps:", dict(sorted(kocc.items())))
        print("  fewest lines to serve all dots, tree counts:", dict(sorted(minlines.items())))
        print("  candidates, number of trees violating:", dict(cand), flush=True)
        print("  first violators:", cex, flush=True)
if __name__ == "__main__": main()
