"""Referee A: D(a,b) = root joined to the middles of two stars with a and b leaves."""
from trees import rooted, parents, labellings

def exists(a, b, k):
    m = a + b + 2
    A = set(range(k + 1, k + m + 1))
    # root 0, middles x, y: then each star takes numbers whose differences from its middle are fresh
    for x in sorted(A):
        for y in sorted(A):
            if x == y: continue
            L0 = {x, y}
            if len(L0) < 2: continue
            rest = sorted(A - {x, y})
            def go(i, na, nb, L):
                if i == len(rest): return True
                v = rest[i]
                for mid, n, cap in ((x, na, a), (y, nb, b)):
                    d = abs(v - mid)
                    if n < cap and 1 <= d <= m and d not in L:
                        if go(i + 1, na + (mid == x), nb + (mid != x), L | {d}): return True
                return False
            if all(v <= m for v in (x, y)) and go(0, 0, 0, L0): return True
    return False

for a, b in [(2, 1), (4, 1)] + [(a, 9 - a) for a in range(9, 4, -1)]:
    m = a + b + 2
    print(f"D({a},{b}) {m} edges: k with Z_k >= 1:", [k for k in range(0, m - 1) if exists(a, b, k)])
print("smallest rooted trees with Z = 0:")
for n in range(2, 12):
    bad = []
    for t in rooted(n):
        if all(c == () for c in t): continue
        p = parents(t)
        if next(labellings(p, 0, range(1, n), range(1, n)), None) is None: bad.append(t)
    if bad:
        print(" ", n, "nodes:", bad); break

print("S = D(2,1) (Z = 0) with j leaves added at the root (item 4 needs Z(S) >= 1):")
S = (((),), ((), ()))
for j in range(0, 5):
    t = tuple(sorted(S + ((),) * j)); p = parents(t); n = len(p)
    ok = next(labellings(p, 0, range(1, n), range(1, n)), None) is not None
    print(f"  T = root with {j} leaves: T v S has a labelling with 0 on the root: {ok}")
