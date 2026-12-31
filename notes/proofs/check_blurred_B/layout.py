"""Sections 1-3 and 4's y-formulas, checked from the definition on built trees."""
import random, sys, math
from bisect import bisect_left, bisect_right
from lib import *

def check(kind, n, D, s, seed, **kw):
    rng = random.Random(seed)
    adj = tree(kind, n, D, rng); col = colours(adj)
    ch, parts, rem, par = chunks(adj, s); q = qof(D, s)
    assert max(parts, default=0) <= q, 'too many parts'
    N = len(ch); when = {v: i for i, c in enumerate(ch) for v in c}
    for i, c in enumerate(ch):
        later = sum(1 for v in c for w in adj[v] if when.get(w, N) > i)
        inner = sum(1 for v in c for w in adj[v] if when.get(w, N) == i) // 2
        assert later <= q and inner >= s - q
    U, lone, split = units(adj, ch, col, **kw)
    assert all(len(lo) == s and len(hi) == s for lo, hi in U), 'unit not balanced'
    L0 = s * (s + 1) * (s * D + 1) + s
    left = n - 2 * s * len(U); assert left <= L0
    slot = list(range(len(U))); rng.shuffle(slot)
    lab = number(n, s, U, slot)
    assert sorted(lab) == list(range(n)), 'not a numbering by 0..n-1'
    unit, side, r = {}, {}, {}
    for u, (lo, hi) in enumerate(U):
        for t, L in ((0, lo), (1, hi)):
            for i, v in enumerate(L): unit[v] = u; side[v] = t; r[v] = i
    chunk_of = when
    lengths, inside, conn = [], [], []
    for v in range(1, n):
        w = par[v]; L = abs(lab[v] - lab[w]); lengths.append(L)
        if v in unit and w in unit:
            A, B = unit[v], unit[w]
            if chunk_of[v] == chunk_of[w]:
                a = slot[A]; assert side[v] != side[w]
                assert n - 1 - 2 * a * s - 2 * s < L <= n - 1 - 2 * a * s, 'inside window'
                inside.append(L)
            else:
                assert A != B, 'edge between the two chunks of a unit'
                if side[v] != side[w]:
                    y = slot[A] + slot[B]; assert L == n - 1 - y * s - r[v] - r[w]; typ = 0
                else:
                    y = abs(slot[A] - slot[B]); assert y * s - s < L < y * s + s; typ = 1
                conn.append((L, typ, y))
    assert len(conn) <= 2 * q * len(U)
    lengths.sort(); inside.sort(); cl = sorted(c[0] for c in conn)
    other = len(lengths) - len(inside) - len(conn); assert other <= D * L0
    ys = [sorted(y for L, t, y in conn if t == typ) for typ in (0, 1)]
    worst = [0, 0]
    for _ in range(3000):
        ell = max(1, int(math.exp(rng.random() * math.log(n - 1))))
        a = rng.randrange(1, n - ell + 1); b = a + ell - 1          # interval [a,b]
        cnt = lambda X: bisect_right(X, b) - bisect_left(X, a)
        ins = cnt(inside)
        assert ell - q * ell / s - 4 * s - L0 <= ins <= ell + 4 * s, ('inside count', ell, ins)
        # y ranges of the two types
        lo0, hi0 = (n - 1 - b - 2 * s + 2) / s, (n - 1 - a) / s
        lo1, hi1 = (a - s + 1) / s, (b + s - 1) / s
        may = 0
        for typ, lo, hi in ((0, lo0, hi0), (1, lo1, hi1)):
            assert hi - lo <= ell / s + 2
            may += bisect_right(ys[typ], hi) - bisect_left(ys[typ], lo)
        assert cnt(cl) <= may, 'connecting edge outside its y range'
        tot = cnt(lengths)
        worst[0] = max(worst[0], (tot - ell) / s); worst[1] = max(worst[1], (ell - tot) / s)
    return len(U), len(lone), len(conn), worst

if __name__ == '__main__':
    jobs = [('random', 100000, 3, 40), ('random', 200000, 4, 60), ('random', 100000, 7, 30), ('path', 60000, 2, 20),
            ('full', 100000, 4, 50), ('comb', 100000, 5, 40), ('spider', 60000, 6, 25), ('random', 500, 3, 8),
            ('random', 3000, 3, 2), ('path', 101, 2, 100), ('random', 30, 3, 40)]
    for i, (k, n, D, s) in enumerate(jobs):
        M, lone, cn, w = check(k, n, D, s, i)
        print(f'{k:7s} n={n:6d} D={D} s={s:3d}: units {M}, unpaired chunks {lone}, connecting {cn}; '
              f'count-|I| in [-{w[1]:.1f}s, +{w[0]:.1f}s] over 3000 intervals: all asserts pass')
