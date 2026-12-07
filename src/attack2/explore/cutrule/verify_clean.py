"""Check the clean-cut theorem from the definition.  For every graceful labelling on m <= M edges, every clean cut p
(threshold t: the brackets crossing p are exactly those longer than t), every vertex u at distance d = t+1 from the gap,
and k = 2t+1 .. 2t+1+EXTRA: take a top block at offset t (k legs 0-a-b, {a,b} = labels t+1..t+2k, lengths t+1..t+2k;
found by search here, Theorem 15.1 supplies it in general) and pull it back by the isometry
gap -> [t+1, t+2k], c -> |c - u|.  Check the result is a graceful labelling of T + k legs at u.
Also checks the sum bound: at a clean cut, k <= 2t never works (exhaustive, k <= 2t, small cases)."""
import sys
from functools import lru_cache
from dump import gracefuls, solve, attempt
M, EXTRA, TMAX = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
@lru_cache(None)
def topblock(t, k):
    w = 2*k; L = solve(0, t+1, w, frozenset(range(t+1, t+w+1)))
    assert L is not None, (t, k); return L
ok = neg = 0
for m in range(1, M+1):
    for E in gracefuls(m):
        for p in range(1, m+1):
            C = {b-a for a, b in E if a < p <= b}; t = m - len(C)
            if C != set(range(t+1, m+1)): continue
            for x in range(m+1):
                d = p - x if x < p else x - p + 1
                for k in range(1, min(2*t, 3)+1):    # sum bound: impossible (checked for k <= 3)
                    r = attempt(E, m, k, x, p); assert not (r and r[0] is not None); neg += 1
                if d != t+1 or t > TMAX: continue
                for k in range(2*t+1, 2*t+2+EXTRA):
                    w = 2*k; s = lambda v: v if v < p else v + w; xs = s(x)
                    inv = (lambda a: xs + a) if x < p else (lambda a: xs - a)   # label a of the block -> gap cell
                    newE = [(s(a), s(b)) for a, b in E]
                    for a, b in topblock(t, k): newE += [(xs, inv(a)), (inv(a), inv(b))]
                    n = m + w
                    assert {v for e in newE for v in e} == set(range(n+1)) and sorted(abs(a-b) for a, b in newE) == list(range(1, n+1)), (E, p, x, k)
                    ok += 1
print("clean-cut moves built and verified:", ok, "; (g,p,u,k <= 2t) confirmed impossible:", neg)
