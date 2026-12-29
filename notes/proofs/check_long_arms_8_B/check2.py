#!/usr/bin/env python3
"""Reader B's check of Theorem 2 (section 7) of ../long_arms_8_B_29dec.md. Uses only reader B's own check.py and lib.h.
  rough N SEED           -- exact numbers at the theorem's sizes, conditions at their limits: at every junction, the row the
                            proof names is built and re-checked; then the end places of section 3.
  control KIND N SEED    -- KIND = equal | near | wide: condition 3 broken; counts places of the claimed interval with no row.
  real H N SEED [noD]    -- whole trees at smaller sizes, tested from the definition.
"""
import sys, random
from fractions import Fraction as Q
from check import (Br, walk, Blk, E, root_end, positions, verify, places, unused, ends_of, meets_D,
                   word, nodes, piece_graph, oracle, is_alpha)

def kidsSB(N): return sorted(N.kids, key=lambda k: k.size)          # shorter S, longer B
def setup(T, mu):
    def down(N, above):
        N.m = mu + above
        for k in N.kids or []: down(k, above + N.R)
    down(T, 0)
def cd(N):
    """c(N), d(N) of section 7"""
    if not N.kids: return N.m, N.m
    S = kidsSB(N)[0]; c, d = cd(S)
    return N.R + c, d
def in_pos(N, t):
    """t in the set that section 7 guarantees for the branch N"""
    if not N.kids:
        s, m = N.size, N.m
        return t == s or m <= t <= Q(s - m, 2) or Q(s + m, 2) <= t <= s - m
    c, d = cd(N); return c <= t <= N.size - d
def hole(N, t): return not N.kids and abs(t - Q(N.size, 2)) < Q(N.m, 2)

def ROWS(N, z, A):
    """the four rows: (first branch, other, other above, t)"""
    S, B = kidsSB(N); w = N.R
    return {1: (S, B, True, z - w), 2: (B, S, False, z - S.size - w), 3: (B, S, True, z - w), 4: (S, B, False, z - B.size - w)}
def x_of(N, P, F, above, t): return P.size + N.R - t if above else F.size - t
def row_ok(N, row, A):
    P, F, above, t = row
    return in_pos(P, t) and A <= x_of(N, P, F, above, t) <= F.size - A

def proof_row(N, z, A):
    S, B = kidsSB(N); w = N.R; r = ROWS(N, z, A)
    if z <= S.size + w - A:  return 3 if hole(S, z - w) else 1
    if z >= B.size + w + A:
        if hole(S, z - B.size - w): return 2
        return 4
    if z <= B.size + w - A:  return 3
    return 2

def build(N, z, A, rng):
    if not N.kids:
        s = N.size
        assert in_pos(N, z), "end stretch: t not in Pos"
        if z == s:
            blk = Blk(N, 'p', Q(s), 'all'); return [blk], [], blk
        a = Blk(N, 'p', Q(z), 'A'); b = Blk(N, 'p', Q(s - z), 'B')
        e = [E(a, 'last', 'free', 2 * z - s), E(b, 'first', 'pin1', s - z)] if z > Q(s, 2) else \
            [E(a, 'last', 'pin0', 0), E(b, 'first', 'free', z)]
        return [a, b], [e], a
    w = N.R; k = proof_row(N, z, A); P, F, above, t = ROWS(N, z, A)[k]
    assert row_ok(N, (P, F, above, t), A), f"row {k} named by the proof does not work"
    x = x_of(N, P, F, above, t)
    po, pe, Ablk = build(P, t, A, rng)
    if F.kids:
        c, d = cd(F); wF = F.R
        lo, hi = max(x + F.m, c), min(x + wF - F.m, F.size - d)
        assert lo <= hi, "no place for the free root"
        tF = rng.choice([lo, hi, (lo + hi) / Q(2)])
        fo, fe, FA = build(F, tF, A, rng)
        froot = E(FA, 'last', 'free', x - positions(fo)[id(FA)])
        assert F.m <= froot['off'] <= wF - F.m
    else:
        assert F.m <= x <= F.size - F.m
        FA = Blk(F, 'p', Q(F.size), 'all'); fo, fe = [FA], []; froot = E(FA, 'first', 'free', x)
    u = Blk(N, 'j', Q(0)); R = Blk(N, 'p', Q(w), 'R')
    i = po.index(Ablk)
    crossing = [e for e in pe if (po.index(e[0]['b']) <= i) != (po.index(e[1]['b']) <= i)]
    order = po[:i + 1] + [u, R] + po[i + 1:]
    e1 = [root_end(P, Ablk, 'pin1', Ablk.lam), E(u, 'j', 'pin0', 0)]
    e2 = [E(u, 'j', 'pin0', 0), E(R, 'first', 'pin0', 0)]
    edges = pe[:i] + [e1, e2] + pe[i:]
    link = [E(u, 'j', 'pin0', 0), froot]
    if above: edges = edges + [link] + fe; order = order + fo
    else:     edges = fe + [link] + edges; order = fo + order
    pos = positions(order)
    for k, e in enumerate(edges):
        if any(e is c for c in crossing):
            f = [j for j in (0, 1) if e[j]['type'] == 'free']; assert f, "(a) broken"
            j = f[0]; bd = pos[id(order[k])] + order[k].lam
            need = 2 * bd - (pos[id(e[1 - j]['b'])] + e[1 - j]['off']) - pos[id(e[j]['b'])]
            assert abs(need - e[j]['off']) == w
            e[j]['off'] = need
    return order, edges, R

def make(H, rng, wtop, fac, size_of_root, mode, control=None):
    """tree with branch sizes assigned from the root down, so that condition 3 can be met exactly"""
    def shape(h, w):
        if h == 0: return Br(size=0)
        k = [shape(h - 1, fac(w)), shape(rng.randrange(h), fac(w))]; rng.shuffle(k)
        return Br(R=w, kids=k)
    T = shape(H, wtop)
    W = max(N.R for N in walk(T) if N.kids)
    def size(N, total):
        if not N.kids: N.s = total; return
        rest = total - N.R
        a, b = N.kids
        S, B = (a, b) if rng.random() < .5 else (b, a)
        if control is None:
            least = -((-10 * (rest + 6 * W)) // 25) if not S.kids else -((-(rest + 10 * W)) // 3)   # B as long as allowed
            most = (rest - 6 * W) // 2                                                                # B - S = 6W
            assert least <= most
            s = {'high': least, 'low': most}.get(mode() , rng.randint(least, most))
        elif control == 'equal': s = rest // 2
        elif control == 'near':  s = (rest - 2 * W) // 2
        else:                    s = int(rest / Q(7, 2))
        size(S, s); size(B, rest - s)
    size(T, size_of_root(W))
    return T, W

def counts_and_places(order, edges, e, rng):
    count = {}; col = {}; cut = {}
    for b in order:
        if b.kind == 'j':
            c = rng.randrange(2); count[id(b)] = (1 - c, c); col[(id(b), 'j')] = c; continue
        if b.part in ('A', 'B'):
            s = b.br.size; t = b.lam if b.part == 'A' else s - b.lam
            if b.br not in cut: cut[b.br] = round(t) + rng.randint(-1, 1)
            n = cut[b.br] if b.part == 'A' else s - cut[b.br]
        else: n = int(b.lam)
        assert abs(n - b.lam) <= 2
        d = rng.choice([-2 * e, 2 * e, rng.randint(-2 * e, 2 * e)])
        if (n - d) % 2: d += -1 if d > 0 else 1
        count[id(b)] = ((n + d) // 2, (n - d) // 2)
        col[(id(b), 'first')] = rng.randrange(2); col[(id(b), 'last')] = rng.randrange(2)
    pl, idx, below = places(order, edges, count, col)
    unused(order, edges, pl, count, col, ends_of(order, edges))
    return sum(1 for b in order if b.kind == 'p' and not meets_D(b, pl, count, col))

def points(N, A, rng):
    S, B = kidsSB(N); w = N.R; c, d = cd(S)
    lo, hi = w + c, N.size - d
    pts = [lo, hi, S.size + w - A, B.size + w - A, B.size + w + A]
    for off in (w, B.size + w):
        for h in (-S.m, -S.m / Q(2), 0, S.m / Q(2), S.m): pts.append(off + Q(S.size, 2) + h)
    pts += [p + eps for p in pts for eps in (Q(1, 7), -Q(1, 7))]
    pts += [lo + (hi - lo) * Q(rng.randint(0, 10**6), 10**6) for _ in range(12)]
    return [p for p in pts if lo <= p <= hi]

def rough(ntree, seed):
    rng = random.Random(seed); trees = built = bad = 0; exact = [0, 0, 0, 0]; rows = [0] * 5
    for it in range(ntree):
        H = 1 + it % 6; e = rng.choice([1, 5, 50]); base = 2**H * (320 * e + 1200)
        mode = it % 3
        T, W = make(H, rng, base, lambda w: 4 * w + (rng.randrange(w) if mode == 2 else 0),
                    lambda W: 100 * W * 4**H * 4 + rng.randrange(W),
                    lambda: ('high', 'low', rng.choice(['high', 'low', 'mid']))[mode])
        wmin = min(N.R for N in walk(T) if N.kids); mu = Q(wmin, 20); setup(T, mu); trees += 1
        A = 3 * W
        for N in walk(T):                                   # the hypotheses, asserted
            if not N.kids: assert N.size >= 100 * W; continue
            S, B = kidsSB(N); d = B.size - S.size
            assert d >= 6 * W and B.size <= 2 * S.size - 10 * W and (S.kids or B.size <= Q(3, 2) * S.size - 6 * W)
            for k in N.kids:
                if k.kids: assert k.R >= 4 * N.R; exact[3] += k.R == 4 * N.R
            exact[0] += d - 6 * W < 2; exact[1] += 2 * S.size - 10 * W - B.size < 3
            exact[2] += (not S.kids) and Q(3, 2) * S.size - 6 * W - B.size < 3
        for N in walk(T):
            if not N.kids: continue
            zs = points(N, A, rng)
            if N is not T: zs = rng.sample(zs, min(8, len(zs)))
            for z in zs:
                rows[proof_row(N, z, A)] += 1
                order, edges, blk = build(N, z, A, rng)
                verify(N, order, edges, blk, z, mu); built += 1
                if N is T: bad += counts_and_places(order, edges, e, rng)
    print(f"rough2 seed={seed}: {trees} trees (heights 1-6), {built} places built at junctions and re-checked, 0 failures of the "
          f"rows; rows used {rows[1:]}; junctions at the limits B-S=6W: {exact[0]}, B=2S-10W: {exact[1]}, B=1.5S-6W: {exact[2]}, "
          f"ratio 4: {exact[3]}; pieces whose end places are not allowed by D: {bad}")

def controls(kind, ntree, seed):
    rng = random.Random(seed); hit = 0; tot = miss = 0
    for it in range(ntree):
        H = 1 + it % 4; base = 2**H * 1520
        T, W = make(H, rng, base, lambda w: 4 * w, lambda W: 100 * W * 4**H * 4, lambda: 'mid', kind)
        setup(T, Q(base, 20)); A = 3 * W; bad = 0
        for N in walk(T):
            if not N.kids: continue
            for z in points(N, A, rng):
                tot += 1
                if not any(row_ok(N, r, A) for r in ROWS(N, z, A).values()): miss += 1; bad += 1
        hit += bad > 0
    print(f"control {kind} seed={seed}: places with no row {miss} of {tot}; trees with such a place {hit} of {ntree}")

def real(H, ntree, seed, noD):
    rng = random.Random(seed); good = bad = nolab = refused = 0; big = 0
    for it in range(ntree):
        e = 1; mu = 40 if H == 1 else 20
        T, W = make(H, rng, 20 * mu, lambda w: 4 * w, lambda W: (75 if H == 1 else 150) * W + rng.randrange(W),
                    lambda: ('high', 'low', 'mid')[it % 3])
        # words fix the sizes; aim them at the assigned sizes (a few nodes off)
        for N in walk(T):
            if not N.kids: N.word = word(N.s, e, rng); N.s = nodes(N.word)
            else: N.word = word(N.R, e, rng); N.R = nodes(N.word)
        W = max(N.R for N in walk(T) if N.kids); wmin = min(N.R for N in walk(T) if N.kids)
        setup(T, Q(wmin, 20)); A = 3 * W
        for N in walk(T):
            if N.kids:
                S, B = kidsSB(N)
                # the limits move by the few nodes the words overshoot: allow that much
                assert B.size - S.size >= 6 * W - 40 and B.size <= 2 * S.size - 10 * W + 40
        c, d = cd(T); z = c + (T.size - d - c) * Q(rng.randint(0, 100), 100)
        z = Q(round(z))
        order, edges, blk = build(T, z, A, rng); verify(T, order, edges, blk, z, Q(wmin, 20))
        info = {}
        for b in order:
            if b.kind == 'j': continue
            if b.part in ('A', 'B'):
                wd = b.br.word; t = b.lam if b.part == 'A' else b.br.size - b.lam
                pref = [0]
                for ch in wd: pref.append(pref[-1] + ch + 1)
                k = min(range(len(pref)), key=lambda i: abs(pref[i] - t))
                info[id(b)] = wd[:k] if b.part == 'A' else wd[k:]
            else: info[id(b)] = b.br.word
        n = 0; te = []; bn = {}; en = {}
        for b in order:
            if b.kind == 'j': bn[id(b)] = range(n, n + 1); en[(id(b), 'j')] = n; n += 1; continue
            g = piece_graph(info[id(b)]); bn[id(b)] = range(n, n + g[0]); te += [(n + x, n + y) for x, y in g[1]]
            en[(id(b), 'first')] = n + g[3]; en[(id(b), 'last')] = n + g[4]; n += g[0]
        te += [(en[(id(x['b']), x['name'])], en[(id(y['b']), y['name'])]) for x, y in edges]
        adj = [[] for _ in range(n)]
        for x, y in te: adj[x].append(y); adj[y].append(x)
        colour = [-1] * n; colour[0] = 0; st = [0]; got = 1
        while st:
            v = st.pop()
            for u in adj[v]:
                if colour[u] < 0: colour[u] = 1 - colour[v]; st.append(u); got += 1
        assert got == n and max(map(len, adj)) <= 3
        count = {k: (sum(1 for v in r if colour[v] == 0), sum(1 for v in r if colour[v] == 1)) for k, r in bn.items()}
        col = {k: colour[v] for k, v in en.items()}
        pl, idx, below = places(order, edges, count, col, noD=noD)
        unused(order, edges, pl, count, col, ends_of(order, edges))
        if not all(meets_D(b, pl, count, col) for b in order if b.kind == 'p'):
            refused += 1; continue
        final = [0] * n; ok = True
        for i, b in enumerate(order):
            r = bn[id(b)]
            if b.kind == 'j': local = [0]
            else:
                local = oracle(info[id(b)], pl[(id(b), 'first')], pl[(id(b), 'last')])
                if local is None: ok = False; nolab += 1; break
            for v, p in zip(r, local): final[v] = below[i][colour[v]] + p
        if not ok: continue
        if is_alpha(n, te, colour, final): good += 1; big = max(big, n)
        else: bad += 1
    print(f"real2 H={H} seed={seed} noD={noD}: {good} whole trees right (largest {big} nodes), {bad} wrong labellings, "
          f"{refused} with an end place not allowed, {nolab} where the piece search failed", flush=True)

if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    a = sys.argv[1:]
    if a[0] == 'rough': rough(int(a[1]), int(a[2]))
    elif a[0] == 'control': controls(a[1], int(a[2]), int(a[3]))
    else: real(int(a[1]), int(a[2]), int(a[3]), len(a) > 4)
