"""Lemma Q on small hostile systems, all outcomes, exact fractions. Written from notes/proofs/contacts_B.md only.
A: first update (means, tied weight, variance, excess).  B: one round (product formula, means, variance, collisions)."""
import random, itertools
from fractions import Fraction as F
rnd = random.Random(11)

def first_update(kind):
    nc = rnd.randint(3, 8); q = [F(rnd.randint(1, 3), 4) for _ in range(nc)]
    k = rnd.randint(4, 12)
    look = []                                   # choices each object's test looks at (all must be 'yes')
    for x in range(k):
        if kind == 'onecoin':   look.append([0] if x else [1])
        elif kind == 'twocoins':look.append([x % 2] if x else [2])
        elif kind == 'const':   look.append([] if x == 0 else [rnd.randrange(nc)])
        else:                   look.append(rnd.sample(range(nc), rnd.randint(0, 2)))
    p = []
    for L in look:
        v = F(1)
        for c in L: v *= q[c]
        p.append(v)
    rows = []
    for _ in range(rnd.randint(4, 24)):
        e = rnd.sample(range(k), rnd.randint(1, min(4, k)))
        if kind in ('onecoin', 'twocoins') and 0 not in e: e[0] = 0; e = list(set(e))
        cs = [c for x in e for c in look[x]]
        if len(cs) != len(set(cs)):             # row with two tests on one choice: left out (3.1); keep a sub-row
            f, s = [], set()
            for x in e:
                if not s & set(look[x]): f.append(x); s |= set(look[x])
            e = f
        rows.append(tuple(sorted(e)))
        if rnd.random() < .4: rows.append(rows[-1])            # repeated rows
    w = [F(rnd.randint(1, 9)) for _ in rows]
    load = [sum(a for a, e in zip(w, rows) if x in e) for x in range(k)]
    t = max(load[x] / p[x] for x in range(k)); w = [a / t for a in w]
    K = max(map(len, rows))
    b = max([1] + [len(L) for L in look] + [sum(c in L for L in look) for c in range(nc)])
    kap = max([F(0)] + [sum(a for a, e in zip(w, rows) if x in e and y in e) for x in range(k) for y in range(x)])
    used = sorted({x for e in rows for x in e}); pm = min(p[x] for x in used)
    if kap == 0: return None
    m1 = [F(0)] * len(rows); Z1 = {x: F(0) for x in used}; Z2 = dict(Z1); ex = dict(Z1)
    for o in itertools.product((0, 1), repeat=nc):
        pr = F(1)
        for c in range(nc): pr *= q[c] if o[c] else 1 - q[c]
        I = [all(o[c] for c in L) for L in look]
        v = []
        for a, e in zip(w, rows):
            r = a
            for x in e: r = r / p[x] if I[x] else F(0)
            v.append(r)
        for i, r in enumerate(v): m1[i] += pr * r
        for x in used:
            z = F(0)
            for a, e in zip(w, rows):
                if x in e:
                    r = a / p[x]
                    for y in e:
                        if y != x: r = r / p[y] if I[y] else F(0)
                    z += r
            Z1[x] += pr * z; Z2[x] += pr * z * z
            ex[x] += pr * max(F(0), (z if I[x] else 0) - 1)
    assert m1 == w
    worst = 0
    for x in used:
        assert Z1[x] <= 1
        var = Z2[x] - Z1[x] ** 2; bd = K * b * b * kap / pm ** K
        assert var <= bd and ex[x] ** 2 <= var
        worst = max(worst, var / bd)
        for e in rows:                                # the count: tied objects z != x, and the weight of tied rows
            if x in e:
                S = {c for y in e if y != x for c in look[y]}
                tied = [z for z in range(k) if z != x and S & set(look[z])]
                assert len(tied) <= K * b * b
                wt = sum(a for a, g in zip(w, rows) if x in g and any(z in tied for z in g))
                assert wt <= K * b * b * kap
    return worst

def one_round():
    k = rnd.randint(3, 7); n = rnd.randint(3, 9)
    rows = [tuple(rnd.sample(range(k), rnd.randint(1, 3))) for _ in range(n)]
    if rnd.random() < .5: rows[1] = rows[0]
    K = max(map(len, rows)); s = F(1, rnd.choice([4, 6, 12]) * K)
    u = [F(rnd.randint(1, 9)) for _ in rows]
    t = max(sum(a for a, e in zip(u, rows) if x in e) for x in range(k)); u = [a / t for a in u]
    Dx = [sum(a for a, e in zip(u, rows) if x in e) for x in range(k)]
    pl = lambda x, y: sum(a for a, e in zip(u, rows) if x in e and y in e)
    kap = max(pl(x, y) for x in range(k) for y in range(x))
    P = []
    for x in range(k):
        v = F(1)
        for a, e in zip(u, rows):
            if x in e: v *= 1 - s * a
        P.append(v); assert v >= 1 - s * Dx[x] >= 1 - s
    A = rnd.sample(range(k), rnd.randint(1, min(k, 2 * K)))
    EJ = F(0); Ev = [F(0)] * n; Z1 = [F(0)] * k; Z2 = [F(0)] * k; B = F(0); disc = F(0)
    for o in itertools.product((0, 1), repeat=n):
        pr = F(1)
        for i in range(n): pr *= s * u[i] if o[i] else 1 - s * u[i]
        J = [not any(o[i] and x in rows[i] for i in range(n)) for x in range(k)]
        EJ += pr * all(J[x] for x in A)
        for i, e in enumerate(rows):
            r = (1 - s) * u[i]
            for x in e: r = r / P[x] if J[x] else F(0)
            Ev[i] += pr * r
        for x in range(k):
            z = F(0)
            for a, e in zip(u, rows):
                if x in e:
                    r = a * (1 - s) / P[x]
                    for y in e:
                        if y != x: r = r / P[y] if J[y] else F(0)
                    z += r
            Z1[x] += pr * z; Z2[x] += pr * z * z
        on = [i for i in range(n) if o[i]]
        meet = [(i, j) for i in on for j in on if i < j and set(rows[i]) & set(rows[j])]
        B += pr * len(meet); disc += pr * len({i for m in meet for i in m})
    ratio = EJ
    for x in A: ratio /= P[x]
    f = F(1)
    for a, e in zip(u, rows):
        m = len(set(e) & set(A))
        if m >= 2: f /= (1 - s * a) ** (m - 1)
    assert ratio == f >= 1
    eps = 2 * K * kap
    if 4 * K * kap <= 1:
        assert ratio <= 1 + eps
        for x in range(k): assert Z1[x] <= 1 + eps and Z2[x] - Z1[x] ** 2 <= 4 * K * kap
        for i in range(n): assert u[i] <= s * u[i] + Ev[i] <= (1 + eps) * u[i]
    assert B <= sum((s * d) ** 2 for d in Dx) / 2 <= s * s * K * sum(u) / 2 and disc <= 2 * B
    return 4 * K * kap <= 1

for kind in ('onecoin', 'twocoins', 'const', 'mixed'):
    r = [first_update(kind) for _ in range(150)]; r = [x for x in r if x is not None]
    print(f'first update, {kind:8s}: {len(r)} systems, largest variance/bound {float(max(r)):.4f}')
r = [one_round() for _ in range(400)]
print('one round: 400 systems, product formula exact in all;', sum(r), 'with 4K*kappa <= 1, all bounds hold there')

