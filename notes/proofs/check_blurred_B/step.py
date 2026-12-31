"""Section 4 (the level step): each inequality tested on instances small enough to compute exactly.
The local lemma itself cannot be tested at the proof's constants."""
import random, itertools, math
from fractions import Fraction
from lib import *

def trap(y, a, wa, b, wb):
    """density at y of X+Z, X uniform on [a,a+wa), Z uniform on [b,b+wb)"""
    return max(0.0, min(y - b, a + wa) - max(y - b - wb, a)) / (wa * wb)

def dens(y, typ, gA, gB):
    (a, wa), (b, wb) = gA, gB
    if typ == 0: return trap(y, a, wa, b, wb)
    d = lambda z: trap(z, a, wa, -b - wb, wb)       # X_A - X_B
    return d(y) + d(-y) if y >= 0 else 0.0

def mean_step(sizes, factor):
    """exact expectation over all dealings of the two units A,B of one group of P slots into subgroups"""
    P = sum(sizes); starts = list(itertools.accumulate([0] + sizes[:-1]))
    worst = 0.0
    for typ in (0, 1):
        for k in range(1, 40 * P if typ == 0 else 20 * P):
            y = k / 20
            old = dens(y, typ, (0, P), (0, P))
            E = 0.0
            for i, ci in enumerate(sizes):
                for j, cj in enumerate(sizes):
                    pr = ci * (cj - (i == j)) / (P * (P - 1))
                    E += pr * dens(y, typ, (starts[i], ci), (starts[j], cj))
            if old > 0: worst = max(worst, E / old)
            else: assert E < 1e-12
    assert worst <= factor * P / (P - 1) + 1e-9, ('mean', sizes, worst, P / (P - 1))
    return worst

def shape_checks(rng, trials=20000):
    """height <= 2/G, Lipschitz <= 2/G^2, support <= wa+wb, for groups of width >= G"""
    for _ in range(trials):
        G = rng.randrange(2, 40)
        gA = (rng.randrange(60), rng.randrange(G, 2 * G)); gB = (rng.randrange(60), rng.randrange(G, 2 * G))
        if rng.random() < .3: gB = gA
        typ = rng.randrange(2)
        y = rng.uniform(0, 200); z = max(0, y + rng.uniform(-3, 3))
        f, g = dens(y, typ, gA, gB), dens(z, typ, gA, gB)
        assert f <= (1 if typ == 0 else 2) / G + 1e-12
        assert abs(f - g) <= 2 / G ** 2 * abs(y - z) + 1e-12
        if f > 0:
            a, wa = gA; b, wb = gB
            if typ == 0: assert a + b <= y <= a + b + wa + wb
            else: assert min(abs(a - b - wb), abs(a + wa - b)) - (wa + wb) <= y <= max(abs(a - b - wb), abs(a + wa - b))

def split(start, size, Gn):
    k = max(1, size // Gn); base, ex = divmod(size, k)
    out = []
    for i in range(k):
        c = base + (i < ex); out.append((start, c)); start += c
    assert all(Gn <= c < 2 * Gn for _, c in out) and sum(c for _, c in out) == size
    return out

def hierarchy(kind, n, D, s, g, expo, seed, resample):
    """the whole descent at toy sizes (exponent may differ from 3/4), with a crude resampling in place of the
    local lemma; checks the swap bound, the window/point bound, |R| <= eta(8G+lambda) and the final count bound"""
    rng = random.Random(seed); adj = tree(kind, n, D, rng); col = colours(adj)
    ch, parts, rem, par = chunks(adj, s); U, lone, sp = units(adj, ch, col); M = len(U)
    unit, side, r = {}, {}, {}
    for u, (lo, hi) in enumerate(U):
        for t, L in ((0, lo), (1, hi)):
            for i, v in enumerate(L): unit[v] = u; side[v] = t; r[v] = i
    when = {v: i for i, c in enumerate(ch) for v in c}
    E = [(unit[v], unit[par[v]], int(side[v] == side[par[v]]), v) for v in range(1, n)
         if v in unit and par[v] in unit and when[v] != when[par[v]]]
    inc = [[] for _ in range(M)]
    for i, (A, B, t, v) in enumerate(E): inc[A].append(i); inc[B].append(i)
    assert max(map(len, inc)) <= 2 * s * D
    q = qof(D, s); assert len(E) <= 2 * q * M
    groups = [(0, M)]; member = {(0, M): list(range(M))}; G = M; log = []
    grp = [(0, M)] * M
    def sup(eta_groups):
        best = [0.0, 0.0]
        for t in (0, 1):
            acc = defaultdict(float)
            for A, B, tt, v in E:
                if tt == t: acc[(eta_groups[A], eta_groups[B])] += 1
            span = 2 * M if t == 0 else M
            step = max(0.5, min(c for _, c in eta_groups) / 3)
            y = 0.0
            while y <= span:
                best[t] = max(best[t], sum(m * dens(y, t, a, b) for (a, b), m in acc.items()
                                           if (a[0] + b[0] <= y <= a[0] + b[0] + a[1] + b[1] if t == 0
                                               else abs(abs(a[0] - b[0]) - y) <= a[1] + b[1]))); y += step
        return best
    eta = max(sup(grp)); assert eta <= 4 * q + 1e-9, 'start bound'
    start = eta
    while G > g:
        Gn = math.ceil(G ** expo)
        def deal(gr):
            us = member[gr][:]; rng.shuffle(us); out = {}; i = 0
            for h in split(*gr, Gn): out[h] = us[i:i + h[1]]; i += h[1]
            return out
        dealt = {gr: deal(gr) for gr in member}
        def flat(d):
            a = [None] * M
            for o in d.values():
                for h, us in o.items():
                    for u in us: a[u] = h
            return a
        best = flat(dealt); bs = max(sup(best))
        for _ in range(resample):
            gr = rng.choice(list(member)); old = dealt[gr]; dealt[gr] = deal(gr)
            a = flat(dealt); v = max(sup(a))
            if v < bs: best, bs = a, v
            else: dealt[gr] = old
        new = best
        # |R| and window-to-point and swap checks against the old level
        lam = max(1.0, Gn ** 2 / G ** 1.125)
        for _ in range(30):
            t = rng.randrange(2); w0 = rng.uniform(0, (2 if t == 0 else 1) * M)
            R = []
            for i, (A, B, tt, v) in enumerate(E):
                if tt != t: continue
                pts = [w0 + lam * k / 8 for k in range(9)]
                (a, wa), (b, wb) = grp[A], grp[B]
                lo, hi = (a + b, a + b + wa + wb) if t == 0 else (max(0, a - b - wb, b - a - wa), max(a + wa - b, b + wb - a))
                if lo < w0 + lam and hi > w0: R.append(i)
            assert len(R) <= eta * (8 * G + lam) + 1e-9, 'R too large'
            K = 400
            ys = [w0 + lam * (k + .5) / K for k in range(K)]
            vals = [sum(dens(y, t, new[E[i][0]], new[E[i][1]]) for i in R) for y in ys]
            Z = sum(vals) / K
            slack = len(R) * 2 * lam / Gn ** 2
            assert max(vals) <= Z + slack + 1e-9, 'window to point'
            # swap two units of one old group
            x = rng.randrange(M); y_ = rng.choice([u for u in range(M) if grp[u] == grp[x]])
            sw = new[:]; sw[x], sw[y_] = sw[y_], sw[x]
            Z2 = sum(sum(dens(y, t, sw[E[i][0]], sw[E[i][1]]) for i in R) for y in ys) / K
            assert abs(Z2 - Z) <= 8 * s * D / Gn * 1.01 + 1e-9, 'swap bound'
        grp = new
        member = defaultdict(list)
        for u in range(M): member[grp[u]].append(u)
        neweta = max(sup(grp)); log.append((G, Gn, round(neweta, 2))); eta = max(neweta * 1.05, 1e-9); G = Gn
    # final count bound, with the measured final density in place of 5q
    slot = [None] * M
    for gr, us in member.items():
        us = us[:]; rng.shuffle(us)
        for k, u in enumerate(us): slot[u] = gr[0] + k
    lab = number(n, s, U, slot); assert sorted(lab) == list(range(n))
    L = sorted((abs(lab[v] - lab[par[v]]), t) for A, B, t, v in E)
    top = max(G_ for _, G_ in grp)
    ratio = 0.0
    for _ in range(400):
        ell = rng.randrange(1, max(2, n // 20)); a = rng.randrange(1, n - ell)
        have = sum(1 for x, t in L if a <= x < a + ell)
        bound = 2 * eta * (ell / s + 2 + 4 * top)
        assert have <= bound + 1e-9, ('final count', have, bound)
        ratio = max(ratio, have / bound)
    return M, len(E), q, start, log, ratio

if __name__ == '__main__':
    rng = random.Random(1)
    for sizes in ([2, 2], [3, 3, 3], [5, 7], [4, 4, 5, 6], [10, 11, 12], [20, 25, 21, 22]):
        print('mean step', sizes, 'sup E f\'/f = %.5f <= P/(P-1) = %.5f' % (mean_step(sizes, 1.0), sum(sizes) / (sum(sizes) - 1)))
    shape_checks(rng); print('density shape (height, Lipschitz, support): 20000 random trials pass')
    for kind, n, D, s, g, res in (('random', 24000, 4, 12, 4, 0), ('random', 24000, 4, 12, 4, 60), ('full', 24000, 4, 12, 4, 0),
                                  ('path', 24000, 2, 8, 4, 0)):
        M, m, q, st, log, ratio = hierarchy(kind, n, D, s, g, .75, 3, res)
        print(f'{kind} n={n} D={D} s={s} tries={res}: units {M}, connecting {m}, q={q}, start sup f={st:.2f} (bound {4*q});'
              f' levels (G,G\',sup f) {log}; final count/bound {ratio:.2f}')
