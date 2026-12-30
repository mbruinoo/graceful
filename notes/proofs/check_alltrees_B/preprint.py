"""The shapes of Cichacz, Krupinska, Wozniak (arXiv 2507.15083) at the order |A| and above it."""
from common import *

def decide_two(g, a, b):
    """Exact: is the double star C(a,b), with a+b+2 = t|A| nodes, A-cordial? Returns a numbering or None.
    x[u] = number of leaves at the first spine node numbered u. WLOG the first spine node is 0."""
    k = g.k
    n = a + b + 2
    assert n % k == 0
    t = n // k
    p = 0
    for q in range(k):
        P = [t] * k; P[p] -= 1; P[q] -= 1
        if min(P) < 0: continue
        for z in range(k):                       # the value used t-1 times
            M = [t] * k; M[z] -= 1
            M[g.add(p, q)] -= 1                  # the spine edge
            if min(M) < 0: continue
            x = solve(g, p, q, a, P, M)
            if x is not None:
                return q, z, x
    return None

def solve(g, p, q, a, P, M):
    """need x[l-p] + (P - x)[l-q] = M[l] for all l, 0 <= x <= P, sum x = a."""
    k = g.k
    R = {}
    for l in range(k):
        u = g.add(l, g.neg[p]); v = g.add(l, g.neg[q])
        R[u] = (M[l] - P[v], v)
    if p == q:
        if any(r for r, v in R.values()) or not 0 <= a <= sum(P): return None
        x = []; left = a
        for u in range(k):
            x.append(min(left, P[u])); left -= x[-1]
        return x
    seen = set(); cyc = []
    for s in range(k):
        if s in seen: continue
        u = s; off = 0; nodes = []; lo = 0; hi = 10**12
        while u not in seen:
            seen.add(u); nodes.append((u, off))
            lo = max(lo, -off); hi = min(hi, P[u] - off)
            r, v = R[u]                          # x[u] - x[v] = r
            off -= r; u = v
        if off != 0 or lo > hi: return None
        cyc.append((nodes, lo, hi))
    reach = {0: ()}
    for nodes, lo, hi in cyc:
        base = sum(o for _, o in nodes); L = len(nodes)
        new = {}
        for s, ws in reach.items():
            for w in range(lo, hi + 1):
                v = s + base + L * w
                if v <= a and v not in new: new[v] = ws + (w,)
        reach = new
    if a not in reach: return None
    x = [0] * k
    for (nodes, _, _), w in zip(cyc, reach[a]):
        for u, o in nodes: x[u] = w + o
    return x

def check_solution(g, a, b, q, x):
    n, edges = caterpillar([a, b])
    t = n // g.k
    lab = [0, q]
    for u in range(g.k): lab += [u] * x[u]
    rest = [t] * g.k; rest[0] -= 1; rest[q] -= 1
    for u in range(g.k): lab += [u] * (rest[u] - x[u])
    return len(lab) == n and cordial(g, edges, lab)

def inner_zero(g, hs):
    """spine on 0, the leaves get the wanted counts with the zeros of the spine taken off."""
    n, edges = caterpillar(hs)
    N = wanted(n, g.k)
    i = len(hs)
    if N[0] < i: return None
    N[0] -= i
    lab = [0] * i
    for u in range(g.k): lab += [u] * N[u]
    return len(lab) == n and cordial(g, edges, lab)

if __name__ == "__main__":
    print("1. order |A|: exact decision of C(a, |A|-2-a) for all a (exp m > 2)")
    for ds in [(3,), (5,), (7,), (9,), (3, 3), (9, 3), (3, 3, 3), (4, 4), (9, 9)]:
        g = G(ds); k = g.k; m = max(ds)
        bad = [a for a in range(k - 1) if decide_two(g, a, k - 2 - a) is None]
        pred = [a for a in range(k - 1) if a % m == m - 1]
        assert bad == pred, (g.name(), bad, pred)
        assert bool(bad) == (k > m), "control"    # for cyclic A no a <= k-2 is -1 mod k
        print("   %-8s not cordial exactly for a = -1 mod %d: %d values of a " % (g.name(), m, len(bad)))
    print("2. order t|A|, t = 2..6: exact decision, every a")
    tot = 0
    for ds in [(3,), (5,), (3, 3), (9, 3), (3, 3, 3), (4, 4), (9, 9)]:
        g = G(ds); k = g.k
        ts = range(2, 7) if k <= 27 else (2, 3)
        for t in ts:
            for a in range(t * k - 1):
                r = decide_two(g, a, t * k - 2 - a)
                assert r is not None, (g.name(), t, a)
                assert check_solution(g, a, t * k - 2 - a, r[0], r[2])
                tot += 1
    print("   %d double stars, all A-cordial" % tot)
    print("3. the one numbering 'spine on 0', recounted from the definition")
    tot = 0
    for ds in [(3,), (3, 3), (9, 3), (3, 3, 3), (2, 2), (4, 4), (5, 5), (9, 9)]:
        g = G(ds); k = g.k
        for n in list(range(k + 1, 4 * k + 1)) + [10 * k, 100 * k + 1]:
            for a in sorted({0, 1, max(0, (n - 2) // 2), n - 2, max(ds) ** 2 - 1, max(ds) - 1}):
                if 0 <= a <= n - 2:
                    assert inner_zero(g, [a, n - 2 - a]) is True; tot += 1
        # three spine nodes: C(a,b,c), every residue triple of their exceptions, n > 2|A|
        m = max(ds)
        for n in list(range(2 * k + 1, 4 * k + 1)) + [50 * k]:
            for a, b in [(m - 1, m - 1), (0, m - 2), (m - 1, m - 2), (m * m - 1, 0), (m - 1, 0), (m - 1, 1), (n - 3, 0)]:
                c = n - 3 - a - b
                if a >= 0 and b >= 0 and c >= 0:
                    assert inner_zero(g, [a, b, c]) is True; tot += 1
    print("   %d caterpillars with 2 or 3 spine nodes, all right" % tot)
    # their example family at a size near the theorem's: Z9xZ3
    g = G((9, 3))
    for a, b in [(80, 80), (10**6 * 9 - 1, 7), (8, 10**6)]:
        assert inner_zero(g, [a, b]) is True
    assert inner_zero(g, [80, 0, 10**6 + 9 * 9 - 1]) is True
    print("   Z9xZ3 sizes up to 9*10^6 right")
    n, e = caterpillar([2, 5]); assert inner_zero(G((3, 3)), [2, 5]) is None   # n = |A|: not enough zeros
