# Explicit jump multisets (permutations rho of [1,n], rho[x-1] = image of x).  No search.
def jumps(r): return [r[i] - (i + 1) for i in range(len(r))]
def window(a):            # jumps [-a, a] once each (Lemma 21.4, full)
    r = [0] * (2*a + 1)
    for t in range(-a, a + 1):
        s, p = (t + 1, 2*t + 1) if t >= 0 else (t + 2*a + 2, 2*t + 2*a + 2)
        r[s - 1] = p
    return r
def punct(a):             # jumps [-a, a] minus 0 (Lemma 21.4, punctured)
    r = [0] * (2*a)
    for t in range(-a, a + 1):
        if t == 0: continue
        s, p = (t, 2*t) if t > 0 else (t + 2*a + 1, 2*t + 2*a + 1)
        r[s - 1] = p
    return r
def reversal(n): return [n + 1 - x for x in range(1, n + 1)]   # jumps n-1, n-3, ..., -(n-1)
def sandwich(Y):          # Y on [1, v-1]  ->  Y + {v, -v} on [1, v+1]
    v = len(Y) + 1
    return [v + 1] + [y + 1 for y in Y] + [1]
def concat(*ps):
    out = []; off = 0
    for p in ps:
        out += [y + off for y in p]; off += len(p)
    return out
def Y_even(n):            # n = 2i >= 4: {-3,0,1,2} + {+-5, +-7, ..., +-(n-1)}
    r = [2, 4, 3, 1]
    while len(r) < n: r = sandwich(r)
    return r
def rotation(p, q):       # p, q >= 1: jumps {p^q, (-q)^p} (cyclic shift of [1, p+q])
    n = p + q
    return [x + p if x <= q else x - q for x in range(1, n + 1)]
def atom(A):
    """A: minimal zero-sum list of nonzero integers.  Greedy cycle (partial sums distinct by
    minimality) on the block [min A + 1, max A], unvisited points fixed (jump 0)."""
    pos = sorted(v for v in A if v > 0); neg = sorted(v for v in A if v < 0)
    s = 0; pts = [0]; order = []
    while pos or neg:
        v = pos.pop() if s <= 0 else neg.pop(0)
        order.append(v); s += v; pts.append(s)
    assert s == 0 and len(set(pts[:-1])) == len(pts) - 1, "not minimal"
    lo = min(A) + 1; n = max(A) - min(A)
    r = list(range(1, n + 1))
    for i in range(len(order)):
        r[pts[i] - lo] = pts[i + 1] - lo + 1
    return r
if __name__ == "__main__":
    from collections import Counter
    for a in range(0, 30):
        assert sorted(jumps(window(a))) == list(range(-a, a + 1))
        if a: assert sorted(jumps(punct(a))) == [t for t in range(-a, a + 1) if t]
    for n in range(1, 40):
        assert sorted(jumps(reversal(n))) == list(range(-(n-1), n, 2))
    for i in range(2, 20):
        Y = Y_even(2*i); assert sorted(Y) == list(range(1, 2*i + 1))
        assert sorted(jumps(Y)) == sorted([-3, 0, 1, 2] + [s*o for o in range(5, 2*i, 2) for s in (1, -1)])
    for p in range(1, 12):
        for q in range(1, 12):
            r = rotation(p, q); assert sorted(r) == list(range(1, p + q + 1))
            assert Counter(jumps(r)) == Counter({p: q, -q: p})
    print("pieces ok")
