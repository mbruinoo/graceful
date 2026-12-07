"""Check the parity-cut theorem from the definition.  For every graceful labelling on m <= M edges, every cut p and
every vertex label x: if all odd brackets cross p, the even brackets crossing p are exactly the even lengths >= 2e
(2e = the even one of m+1, m+2 if none cross), and u sits at distance d in {2e-1, 2e} from the gap, then for
k = 1..K the nested legs (cells p+i and p+w-1-i, near end at even distance from u) give a graceful labelling
of T + k legs of length 2 at u.  Also checks: k = 1 works at (g,x,p) (by exhaustive search) iff the condition holds."""
import sys
from dump import gracefuls, attempt
M, K = int(sys.argv[1]), int(sys.argv[2])
def nested(E, m, p, x, k):
    w = 2*k; s = lambda v: v if v < p else v + w
    xs = s(x); newE = [(s(a), s(b)) for a, b in E]
    for i in range(k):
        c1, c2 = p+i, p+w-1-i
        near = c1 if abs(c1-xs) % 2 == 0 else c2; far = c2 if near == c1 else c1
        newE += [(xs, near), (near, far)]
    n = m + w
    labels = {v for e in newE for v in e}
    return labels == set(range(n+1)) and sorted(abs(a-b) for a, b in newE) == list(range(1, n+1))
checked = agree = 0
for m in range(1, M+1):
    for E in gracefuls(m):
        for p in range(1, m+1):
            C = {b-a for a, b in E if a < p <= b}
            odd_ok = all(L in C for L in range(1, m+1, 2))
            ev = [L for L in range(2, m+1, 2) if L in C]
            e2 = min(ev) if ev else (m+1 if (m+1) % 2 == 0 else m+2)
            ev_ok = set(ev) == set(range(e2, m+1, 2))
            for x in range(m+1):
                d = p - x if x < p else x - p + 1
                cond = odd_ok and ev_ok and d in (e2-1, e2)
                r = attempt(E, m, 1, x, p); k1 = bool(r and r[0] is not None)
                agree += (cond == k1); checked += 1
                if cond:
                    for k in range(1, K+1):
                        assert nested(E, m, p, x, k), (E, p, x, k)
print("triples (g,p,x) checked:", checked, " k=1 works <=> parity condition:", agree == checked, "; nested legs verified for k = 1..%d wherever the condition holds" % K)
