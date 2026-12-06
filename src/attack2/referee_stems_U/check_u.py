# Referee U: independent check of src/attack2/explore/pk2/REPORT.md, written from the report text and README §22.
# Does not import pk2.py for judging.  usage: python3 -B check_u.py PMAX TREEKMAX
import sys
from collections import Counter

def R(a, b, s=1): return list(range(a, b + 1, s))

def in_class(k):
    return (k % 4 == 3 and (k == 27 or k >= 35)) or (k % 16 in (5, 13) and k >= 21)

def pairing(k):
    """P(k) as list of (hub, leaf), from the report's tables."""
    P = []
    p = (3*k + 5)//2
    for h in R(k+1, (3*k+3)//2): P.append((h, 2*k - h))           # L1
    for h in R((3*k+7)//2, 2*k-1): P.append((h, 2*k + 1 - h))     # L2
    P.append((2*k+1, 1))                                           # L3
    P.append((p, 5*k + 1 - p))                                     # L4
    up = []                                                        # (i, d): hub 3k+1-i, leaf 3k+1+i+d
    m = (k - 1)//2
    if k % 4 == 3:
        t = (k - 3)//4
        tm = t % 4
        top, last, S = {2: (4*t-6, 4*t-3, (t-6)//4), 0: (4*t-8, 4*t-7, (t-8)//4),
                        1: (4*t-11, 4*t-9, (t-9)//4), 3: (4*t-15, 4*t-13, (t-11)//4)}[tm]
        assert last == 2*t + 9 + 8*S and S >= 0
        up += [(i, 1) for i in R(1, 2*t-4)] + [(i, 3) for i in R(2*t-3, 2*t+1)]
        up += [(2*t+9, -11), (4*t-5, -(4*t-5))]
        holes = {2*t + 9 + 8*s for s in range(S)}
        Hh = [2*t + 17 + 8*s for s in range(S)]
        assert (Hh[-1] if Hh else 2*t+9) == last
        up += [(i, 4) for i in R(2*t+2, top) if i not in holes]
        up += [(i, -12) for i in Hh]
        T = {2: [(4*t-4, 4), (4*t-2, 4), (4*t-1, 0), (4*t+1, -8), (4*t+3, -2)],
             0: [(4*t-6, 4), (4*t-4, 4), (4*t-2, 4), (4*t-3, 0), (4*t-1, 0), (4*t+1, -12), (4*t+3, -2)],
             1: [(4*t-10, 12)] + [(i, 2) for i in R(4*t-8, 4*t-6) + [4*t-4, 4*t-2]] + [(4*t-3, -10)]
                + [(i, -2) for i in (4*t-1, 4*t+1, 4*t+3)],
             3: [(4*t-14, 16)] + [(i, 2) for i in R(4*t-12, 4*t-8) + [4*t-6, 4*t-4, 4*t-2]] + [(4*t-7, -10)]
                + [(i, -2) for i in (4*t-3, 4*t-1, 4*t+1, 4*t+3)]}[tm]
        up += T
    else:
        assert k % 16 in (5, 13)
        if k % 16 == 13: last, top = k-6, k-9
        else: last, top = k-10, k-11
        up += [(i, 1) for i in R(1, m-5)] + [(i, 3) for i in R(m-4, m+1)] + [(k-8, -(k-8))]
        Hh = R(m+9, last, 8)            # m+9+8s, s = 0..S
        up += [(i, -12) for i in Hh]
        up += [(i, 4) for i in R(m+2, top) if i not in Hh]
        if k % 16 == 13:
            up += [(k-7, 4), (k-5, 4), (k-4, 0), (k-2, -8), (k, -2)]
        else:
            up += [(k-9, 4), (k-7, 4), (k-5, 4), (k-6, 0), (k-4, 0), (k-2, -12), (k, -2)]
    for i, d in up: P.append((3*k + 1 - i, 3*k + 1 + i + d))
    return P

def check_P(k, P):
    """P(k) from README §22 (k odd)."""
    hubs = Counter(R(k+1, 2*k-1) + [2*k+3] + R(2*k+5, 3*k) + [2*k+1, 2*k+1])
    leaves = sorted(R(1, k-1) + [3*k+1] + R(3*k+3, 4*k))
    lens = sorted(x for x in R(1, 2*k) if x not in (1, 2*k-1))
    if Counter(h for h, f in P) != hubs: return "hubs"
    if sorted(f for h, f in P) != leaves: return "leaves"
    if sorted(abs(h - f) for h, f in P) != lens: return "lengths"
    return "ok"

def tree(k, P, M):
    """Skeleton of README §22 (k odd) + P(k), Lemma 22.1 -> labelled edge list of S(2k,4,M)."""
    J = 2*k; m = J*(4 + M)
    r = lambda c: J-1 if c == 0 else (0 if c == 1 else J - c)
    def w(c):
        return {k-2: k, k-1: k-1, k: k+1}.get(c, J-1-c)
    core_leaves = {}
    def add(h, f): core_leaves.setdefault(h, []).append(f)
    for h in R(J+1, 2*J-3, 2): add(h, 2*h+2)
    for h in R(2*J+5, 3*J-1, 2): add(h, 2*h-2*J)
    add(2*J, 2*J-2); add(2*J, 2*J+3); add(2*J+2, 3*J+3); add(2*J+2, 4*J); add(2*J+7, 2*J+6)
    for H, L in P: add(2*H-1, 2*L-1)
    E = []
    hubs = []
    for c in range(J):
        u1, u3, dl = c, J + c, 2*J + 1 + c
        b2, b4 = J + r(c) - c, 2*J + w(c) - c
        hubs.append(b4)
        path = [0, m - u1, b2, m - u3, b4]
        E += list(zip(path, path[1:]))
        lv = core_leaves.get(b4, [])
        assert len(lv) == 2, (k, b4, lv)
        E += [(b4, f) for f in lv]
        E += [(b4, b4 + dl + J*t) for t in range(M - 2)]
    assert len(set(hubs)) == J
    return m, E

def check_tree(J, M, m, E):
    if len(E) != m: return "count"
    if sorted({x for e in E for x in e}) != R(0, m): return "labels"
    if sorted(abs(a-b) for a, b in E) != R(1, m): return "lengths"
    adj = {v: set() for v in R(0, m)}
    for a, b in E: adj[a].add(b); adj[b].add(a)
    # shape S(J,4,M): centre 0 degree J, each branch path of 4 then hub with M leaves
    if len(adj[0]) != J: return "centre"
    seen = {0}
    for v in adj[0]:
        prev, cur = 0, v
        for _ in range(3):
            nx = adj[cur] - {prev}
            if len(nx) != 1: return "stem"
            seen.add(cur); prev, cur = cur, nx.pop()
        seen.add(cur)
        lv = adj[cur] - {prev}
        if len(lv) != M or any(len(adj[f]) != 1 for f in lv): return "hub"
        seen |= lv
    if len(seen) != m + 1: return "span"
    # growth placement: longest first, each edge has exactly one foot already used
    order = sorted(E, key=lambda e: -abs(e[0]-e[1]))
    used = set(order[0])
    for a, b in order[1:]:
        if (a in used) + (b in used) != 1: return "growth"
        used |= {a, b}
    # centre 0 is the vertex: fine; also label 0 is the centre by construction
    return "ok"

if __name__ == "__main__":
    PMAX, TK = int(sys.argv[1]), int(sys.argv[2])
    ks = [k for k in range(21, PMAX + 1) if in_class(k)]
    bad = [k for k in ks if check_P(k, pairing(k)) != "ok"]
    byc = Counter(k % 16 for k in ks)
    print("P(k): %d class values of k in [21,%d], by k mod 16 %s; failures %s" % (len(ks), PMAX, dict(sorted(byc.items())), bad[:20] or "none"))
    # non-classes sanity: the class predicate matches the report's list of odd k without table
    odd_missing = [k for k in range(5, 200, 2) if not in_class(k) and not (k % 16 in (1, 9) and k >= 17)]
    print("odd k <200 without any table:", odd_missing)
    # compare with pk2.py afterwards
    sys.path.insert(0, '../explore/pk2'); sys.path.insert(0, '../explore/a4even')
    import pk2
    diff = [k for k in ks if sorted(pairing(k)) != pk2.pairs(k)]
    print("differs from pk2.pairs:", diff[:20] or "none")
    n = 0; tb = []
    smallest = [27, 35, 39, 47, 43, 51, 55, 63, 21, 29, 37, 45, 53]
    tks = sorted(set([k for k in range(21, TK + 1) if in_class(k)] + smallest))
    for k in tks:
        P = pairing(k)
        for M in (2, 3, 4, 7):
            if k > 200 and M > 3: continue
            res = check_tree(2*k, M, *tree(k, P, M)); n += 1
            if res != "ok": tb.append((k, M, res))
    print("trees: %d (k in %s..%s), failures %s" % (n, tks[0], tks[-1], tb[:20] or "none"))
