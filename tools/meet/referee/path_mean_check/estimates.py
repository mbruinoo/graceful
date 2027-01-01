"""The 1/N counting bounds and the arithmetic of (3) and the table."""
from common import *
from fractions import Fraction as Fr
for m in range(3, 14):
    p3 = p4 = one = two = 0
    for t in trees(m):
        a = adj(m, t); deg = [len(z) for z in a]
        p3 = max(p3, sum(k*(k-1)//2 for k in deg))
        p4 = max(p4, sum((deg[u]-1)*(deg[v]-1) for u, v in t))
        N = m - 1                      # tree on u plus N others
        for u in range(m):
            n1 = deg[u]
            n2 = sum(deg[b]-1 for b in a[u])
            n3 = sum(deg[c]-1 for b in a[u] for c in a[b] if c != u)
            good = 0
            E = {frozenset(e) for e in t}
            if N >= 3:
                rest = [w for w in range(m) if w != u]
                good = sum(1 for e2 in rest for f1 in rest for f2 in rest if len({e2,f1,f2}) == 3
                           and sum(frozenset((e,f)) in E for e in (u,e2) for f in (f1,f2)) >= 3)
                assert good == (2*(n3 + n2*(n1-1)) if n1 else 0), (m, t, u)
                assert good <= (N-1)*(N-2)
            g2 = sum(1 for e2 in rest for f in rest if e2 != f and frozenset((u,f)) in E and frozenset((e2,f)) in E) if N >= 3 else 0
            assert g2 <= N-1
    N = m
    assert p3 <= (N-1)*(N-2)//2 and Fr(p4) <= Fr((N-2)**2, 4)
    if N >= 5: assert Fr(8*p4, N*(N-1)*(N-2)*(N-3)) <= Fr(1, N)
    print("size", m, "max P3", p3, "max P4", p4, "ok", flush=True)
for n in range(7, 400):
    N = n-4; M = n//2
    loss = sum(Fr(n*n-4*d*d, N) for d in range(2, n) if 3*d < n)
    gain = sum(4*m*(m-1)*(1-Fr(2*(m-2), N)) for m in range(2, M+1))
    assert loss < Fr(n*n, 3) and gain >= Fr(M*(M*M-1), 3) and gain > loss
    if n in (7, 8, 9, 11): print("table n", n, float(loss), float(gain))
    if n == 10 or n >= 12: assert M*(M*M-1) > n*n
print("arithmetic ok 7..399")
