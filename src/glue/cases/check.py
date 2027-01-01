"""python3 check.py N : second program, other method (numbers put on the nodes of each tree one by one), for what notes/gluing_cases.md uses.
1. Z_k by direct search; every T with Z>=1 that is not a star at its centre has some k>=1 with Z_k>=1;  parity rule.
2. builds the glued labellings of the pushing rule and of the exchange rule and verifies each one."""
import sys
from near import trees, parents, labs
N = int(sys.argv[1]); lab = {}
def L(t, k):
    if (t, k) not in lab: p = parents(t); lab[t, k] = labs(p, -k, len(p) - 1)
    return lab[t, k]
def good(par, f):
    m = len(par) - 1; return sorted(f) == list(range(m + 1)) and sorted(abs(f[i] - f[par[i]]) for i in range(1, m + 1)) == list(range(1, m + 1)) and f[0] == 0
def joined(p, q): return p + [0 if x == 0 else x + len(p) - 1 for x in q[1:]]
for n in range(3, N + 1):
    none = par = zero1 = fit = 0
    for t in trees(n):
        p = parents(t); m = n - 1; q = len(t); deg = [0] * n
        for i in range(1, n): deg[i] += 1; deg[p[i]] += 1
        z = [len(L(t, k)) for k in range(m)]; assert all(not z[k] for k in range(m) if k > m - q)
        if z[0] and not any(z[1:]): none += 1; assert all(c == () for c in t)
        if all(d % 2 for d in deg[1:]) and q % 2: assert not any(z[k] for k in range(1, m, 2)); par += m - 1 >= q
        zero1 += m - 1 >= q and not z[1]; fit += m - 1 >= q
    print(n, "Z>=1 but no Z_k (only the star):", none, "| Z_1 = 0:", zero1, "of", fit, "| of these by parity:", par, flush=True)
c = d = 0
for a in range(2, 7):
    for b in range(2, 7):
        for t in trees(a):
            for s in trees(b):
                p, r = parents(t), parents(s); m, e = a - 1, b - 1; J = joined(p, r)
                for g in L(s, 0):
                    lo = max(min(g[i], g[r[i]]) for i in range(1, b)); hi = min(max(g[i], g[r[i]]) for i in range(1, b))
                    if lo < hi:
                        for f in L(t, lo)[:40]: assert good(J, [0] + [x + lo for x in f[1:]] + [x if x <= lo else x + m for x in g[1:]]); c += 1
                for f in L(t, 0)[:10]:
                    for g in L(s, 0)[:10]:      # S scaled by m+1 on top of T, leaves on the other numbers
                        x = [0] + list(f[1:]) + [y * (m + 1) for y in g[1:]]; rest = [y for y in range(1, e * (m + 1) + 1) if y not in x]; assert len(rest) == (e - 1) * m
                        assert good(J + [0] * len(rest), x + rest); d += 1
print("pushed labellings verified", c, "| exchange labellings verified", d)
