"""Across one raising shift T -> T' (same nodes): the least k such that the graceful labellings of T can be
sent one-to-one to those of T', changing the numbers of at most k nodes.  python3 shiftmatch.py n [maxN] [maxN']"""
import sys
import numpy as np
from trees import *
from check12 import shifts

def labellings(g):
    n = len(g); order = [0]; par = {0: None}
    for v in order:
        for u in g[v]:
            if u not in par:
                par[u] = v; order.append(u)
    out = []; lab = [0] * n
    def rec(i, used, lens):
        if i == n:
            out.append(tuple(lab)); return
        v = order[i]
        for x in range(n):
            if used >> x & 1:
                continue
            if i:
                l = abs(x - lab[par[v]])
                if lens >> l & 1:
                    continue
                lab[v] = x; rec(i + 1, used | 1 << x, lens | 1 << l)
            else:
                lab[v] = x; rec(1, 1 << x, 0)
    rec(0, 0, 0)
    return np.array(out, dtype=np.int8)

def saturates(adj, m):
    owner = [-1] * m
    def aug(i, seen):
        for j in adj[i]:
            if j not in seen:
                seen.add(j)
                if owner[j] < 0 or aug(owner[j], seen):
                    owner[j] = i; return True
        return False
    return all(aug(i, set()) for i in range(len(adj)))

def least_k(A, B):
    D = (A[:, None, :] != B[None, :, :]).sum(axis=2, dtype=np.int8)
    for k in range(A.shape[1] + 1):
        if D.min(axis=1).max() <= k and saturates([np.flatnonzero(r <= k).tolist() for r in D], len(B)):
            return k, int(D.min(axis=1).max())

def main():
    sys.setrecursionlimit(20000)
    n = int(sys.argv[1]); maxa = int(sys.argv[2]) if len(sys.argv) > 2 else 3000; maxb = int(sys.argv[3]) if len(sys.argv) > 3 else 8000
    T = all_trees(n)[n]; P = path(n); cache = {}; res = []; done = set(); skipped = 0
    def count_lab(s):
        if s not in cache:
            cache[s] = labellings(tree(s))
        return cache[s]
    import subprocess
    for s in T:
        g = tree(s); A = None
        for x, y, h in shifts(g):
            t = canon(h)
            if t == s or (s, t) in done:
                continue
            done.add((s, t))
            hub = max(len(a) for a in h)
            if max(len(a) for a in g) >= n - 3 or hub >= n - 2:
                skipped += 1; continue          # star-like: too many labellings to list
            A = count_lab(s)
            if len(A) > maxa:
                skipped += 1; continue
            # T' on the same node names as T
            B = labellings(h)
            if len(B) < len(A) or len(B) > maxb:
                continue
            k, near = least_k(A, B)
            res.append((k, near, s == P, len(A), len(B)))
    ks = [r[0] for r in res]
    print("n=%d raising shifts matched %d (skipped as too big %d): least k, distribution %s" % (n, len(res), skipped, {k: ks.count(k) for k in sorted(set(ks))}))
    print("   from the path: k = %s" % [r[0] for r in res if r[2]])

if __name__ == "__main__":
    main()
