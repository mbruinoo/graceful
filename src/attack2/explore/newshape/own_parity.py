"""Own check of the cutrule helper's Theorem P (parity cut), written from its statement only.
g graceful on m edges, cut p, vertex u.  Condition: every odd old length crosses p; the even lengths crossing p are
exactly the evens >= 2e (2e = the even one of m+1, m+2 if none); d in {2e-1, 2e}, d = distance from u's new position
to the nearest gap cell.  Then for every k: gap cells paired (p+i, p+w-1-i), near end = the cell at even distance from u.
Verify the resulting labelling from the definition; also count how often the condition holds."""
import itertools, sys
import networkx as nx
tot = hit = 0
for m in range(2, 7):
    for T in nx.nonisomorphic_trees(m+1):
        E = list(T.edges)
        for g in itertools.permutations(range(m+1)):
            if len({abs(g[a]-g[b]) for a, b in E}) < m: continue
            for p in range(1, m+1):
                cross = {abs(g[a]-g[b]) for a, b in E if (g[a] < p) != (g[b] < p)}
                if any(L % 2 == 1 and L not in cross for L in range(1, m+1)): continue
                ev = sorted(L for L in cross if L % 2 == 0)
                e2 = ev[0] if ev else (m+1 if (m+1) % 2 == 0 else m+2)
                if set(ev) != {L for L in range(e2, m+1, 2)}: continue
                for u in range(m+1):
                    x = g[u]; d = p - x if x < p else x - p + 1
                    tot += 1
                    if d not in (e2-1, e2): continue
                    hit += 1
                    for k in range(1, 7):
                        w = 2*k; st = lambda y: y if y < p else y + w; xu = st(x)
                        lens = [abs(st(g[a])-st(g[b])) for a, b in E]; labs = [st(y) for y in g]
                        for i in range(k):
                            c1, c2 = p+i, p+w-1-i
                            near, far = (c1, c2) if abs(c1-xu) % 2 == 0 else (c2, c1)
                            lens += [abs(near-xu), abs(near-far)]; labs += [near, far]
                        assert sorted(labs) == list(range(m+w+1)) and sorted(lens) == list(range(1, m+w+1)), (m, g, p, u, k)
print("parity cuts met:", tot, "; with the right distance:", hit, "; all built and verified for k = 1..6")
