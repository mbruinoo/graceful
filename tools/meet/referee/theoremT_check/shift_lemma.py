"""Section 5, point 4: W inside Q = x0 = v, ..., xm = q (numbered from v: left 0, right 0, left 1, ...).
If the sum over W is odd, some k <= m with x(k-1) having a neighbour off Q gives an even sum.
All patterns: each inner node has degree 2 (in W, nothing off Q), or more with even or odd degree."""
import itertools
bad = tried = 0
for m in range(1, 13):
    ends = [(w, True) for w in (0, 1)]                       # v: in W?, always has a neighbour off Q
    inner = [(1, False), (1, True), (0, True)]               # (in W, has a neighbour off Q)
    for v, mid, q in itertools.product(ends, itertools.product(inner, repeat=m - 1), (0, 1)):
        W = [i for i, c in enumerate([v] + list(mid) + [(q, True)]) if c[0]]
        off = [v[1]] + [c[1] for c in mid]
        N = (len(W) + 1) % 2 + 100                            # |W| and N+1 have the same parity
        def total(k):
            s = 0
            for i in W:
                h = i // 2 + (1 if k and i >= k and (i - k) % 2 == 0 else 0)
                s += h if i % 2 == 0 else N - h
            return s % 2
        if total(None):
            tried += 1
            bad += not any(off[k - 1] and total(k) == 0 for k in range(1, m + 1))
print("free-shift lemma: odd patterns", tried, "without a shift", bad)
