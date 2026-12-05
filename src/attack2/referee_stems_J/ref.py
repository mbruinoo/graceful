# Independent referee checker, written from the REPORT tables only.
import sys
R = lambda a, b: list(range(a, b + 1))   # inclusive, empty if b<a

def lemma_check(J, H, e, f):
    """H: list of hubs; e: hub->slot; f: hub->leaf. Check Lemma hypotheses, then build and test the spider."""
    L = set(R(1, 2*J-1)) | {2*J+1}
    E = {J} | set(R(J+2, 2*J))
    D = sorted(R(1, J-1) + [J+1])
    assert len(H) == J and len(set(H)) == J and set(H) <= L, "H"
    assert set(e) == set(H) and set(f) == set(H)
    assert sorted(e.values()) == sorted(E), "slots not E"
    assert sorted(e[h]-h for h in H) == D, "d not D"
    assert sorted(f.values()) == sorted(L - set(H)), "leaves not L\\H"
    assert sorted(abs(f[h]-h) for h in H) == R(1, J), "leaf lengths"
    # build spider directly, test definition (not via Lemma proof)
    edges = []  # (u,v)
    for h in H:
        mid = J + e[h]
        edges += [(0, mid), (mid, h), (h, f[h])]
    labels = {0} | {x for ed in edges for x in ed}
    assert labels == set(range(3*J+1)), "labels"
    lens = sorted(abs(u-v) for u, v in edges)
    assert lens == R(1, 3*J), "lengths"
    # strict decrease away from 0
    adj = {}
    for u, v in edges:
        adj.setdefault(u, []).append(v); adj.setdefault(v, []).append(u)
    seen = {0}; stack = [(0, 10**9)]
    while stack:
        x, last = stack.pop()
        for y in adj[x]:
            if y in seen: continue
            seen.add(y)
            l = abs(x-y); assert l < last, ("not decreasing", x, y)
            stack.append((y, l))
    assert len(seen) == 3*J+1  # connected tree
    # definition: edges of length >= k connected for every k (growth)
    by = sorted(edges, key=lambda ed: -abs(ed[0]-ed[1]))
    comp = {by[0][0], by[0][1]}
    for u, v in by[1:]:
        assert (u in comp) != (v in comp), "growth order"
        comp |= {u, v}
    return True

def odd(s):
    J = 4*s+3; k = 2*s+1
    e = {}; f = {}; slotrows = []
    def put(d, h, v, name):
        assert h not in d, (name, "dup hub", h); d[h] = v
    put(e, k, 2*k+1, 'e'); put(e, k+1, 2*k+3, 'e')
    rows = [(R(k+3, k+s+3), lambda h: 4*k+8-h, (2*k+2, k+3, 2)),
            (R(k+s+4, 2*k+2), lambda h: 4*k+6-h, (k-1, 2, 2)),
            (R(2*k+3, 2*k+s+1), lambda h: 6*k+5-h, (2*k-1, k+4, 2)),
            (R(2*k+s+2, 2*k+s+3), lambda h: 5*k+6-h, (3, 1, 2)),
            (R(2*k+s+4, 3*k+1), lambda h: 6*k+7-h, (k, 5, 2))]
    for hs, fn, (dfirst, dlast, step) in rows:
        for h in hs: put(e, h, fn(h), 'e')
        if hs:
            ds = [fn(h)-h for h in hs]
            assert ds[0] == dfirst and ds[-1] == dlast and all(abs(ds[i]-ds[i+1]) == 2 for i in range(len(ds)-1)), ("d prog", ds)
    # stated slot ranges
    st = [2*k+1, 2*k+3] + R(2*k+4, 3*k+2-s) + R(3*k+3-s, 3*k+4-s) + R(3*k+5-s, 3*k+5) + R(3*k+6, 4*k+3-s) + R(4*k+4-s, 4*k+2)
    assert sorted(st) == sorted(e.values())
    # leaves
    put(f, k, k+2, 'f'); put(f, k+1, 1, 'f')
    for j in R(1, s-1): put(f, k+2+j, k-j, 'f')
    put(f, k+s+2, 3*k+s+2, 'f')
    for j in R(1, s): put(f, k+s+2+j, k-s+1-j, 'f')
    put(f, 2*k+2, 4*k+3, 'f')
    for j in R(1, s): put(f, 2*k+2+j, 4*k+2-j, 'f')
    for j in R(1, s): put(f, 2*k+2+s+j, 4*k+1-s-j, 'f')
    H = [k, k+1] + R(k+3, 3*k+1)
    assert sorted(f) == sorted(H) and sorted(e) == sorted(H)
    # stated length lists
    ev = [2] + R(4, 2*s)[::2] + [2*k] + R(k+1, 2*k-2)[::2]
    od = R(1, k-2)[::2] + [k] + R(k+2, 2*k-1)[::2] + [2*k+1]
    assert sorted(ev+od) == R(1, J)
    lemma_check(J, H, e, f)

def even(r):
    J = 4*r+2; k = 2*r+1
    e = {}; f = {}
    def put(d, h, v, n):
        assert h not in d, (n, "dup", h); d[h] = v
    put(e, 1, 2*k, 'e'); put(e, k, 3*k+1, 'e')
    for h in R(k+3, 2*k+1): put(e, h, 4*k+3-h, 'e')
    for h in R(2*k+2, 3*k): put(e, h, 6*k+2-h, 'e')
    assert sorted(e.values()) == sorted([2*k, 3*k+1] + R(2*k+2, 3*k) + R(3*k+2, 4*k))
    put(f, 1, k+1, 'f'); put(f, k, k+2, 'f')
    for i in R(0, r-1): put(f, 3*k-i, 3*k+1+i, 'f')
    if r % 2 == 0:
        q = r//2
        for j in R(1, r-1): put(f, k+2+j, k-j, 'f')
        put(f, k+r+2, 3*k+r+2, 'f')
        for j in R(1, r): put(f, k+r+2+j, k-r+1-j, 'f')
        for m in R(0, q-1): put(f, 2*k+2+2*m, 4*k-2-2*m, 'f'); put(f, 2*k+3+2*m, 4*k+1-2*m, 'f')
    else:
        t = (r-1)//2; assert k == 4*t+3
        for j in R(1, 3*t): put(f, k+2+j, k-j, 'f')
        put(f, k+3*t+3, 3*k+3*t+3, 'f')
        for j in R(1, t): put(f, k+3*t+3+j, t+2-j, 'f')
        put(f, 2*k+1, 3*k+2*t+2, 'f')
        for j in R(1, t-1): put(f, 2*k+1+j, 4*k-j, 'f')
        put(f, 2*k+t+1, t+2, 'f')
        for j in R(1, t): put(f, 2*k+t+1+j, 4*k-t-j, 'f')
        put(f, 2*k+2*t+2, 4*k+1, 'f')
    H = [1, k] + R(k+3, 3*k)
    assert sorted(f) == sorted(H) and sorted(e) == sorted(H)
    lemma_check(J, H, e, f)

def stated_lengths_odd_r(t):
    k = 4*t+3
    ev = [2] + R(4, 6*t+2)[::2] + [6*t+4] + R(6*t+6, 8*t+4)[::2] + [8*t+6]
    od = R(1, 4*t+1)[::2] + [k] + R(4*t+5, 6*t+3)[::2] + [6*t+5] + R(6*t+7, 8*t+3)[::2] + [8*t+5]
    assert sorted(ev+od) == R(1, 2*k), "stated lengths odd r"

if __name__ == "__main__":
    N = int(sys.argv[1])
    bad = []
    for s in range(1, N+1):
        try: odd(s)
        except AssertionError as x: bad.append(("odd", s, x))
    for r in range(2, N+1):
        try:
            even(r)
            if r % 2: stated_lengths_odd_r((r-1)//2)
        except AssertionError as x: bad.append(("even", r, x))
    print("odd s=1..%d, even r=2..%d, failures: %d" % (N, N, len(bad)), bad[:5])
    for r in (0, 1):
        try: even(r); print("even r=%d unexpectedly passes" % r)
        except (AssertionError, Exception) as x: print("even r=%d fails as stated:" % r, repr(x)[:60])
    try: odd(0); print("odd s=0 passes")
    except (AssertionError, Exception) as x: print("odd s=0 fails:", repr(x)[:60])
