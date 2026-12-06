"""Even-J skeleton, P(k), and pairings of Theorems 22.13, 22.14, 22.15 exactly as printed."""
from common import *


def rng(a, b):
    return list(range(a, b + 1))


# ---------------------------------------------------------------- P(k) spec
def pk_spec(k):
    if k % 2 == 0:
        hubs = rng(k + 1, 2 * k - 2) + rng(2 * k + 3, 3 * k)
        lens_missing = {3, 2 * k - 1}
    else:
        hubs = rng(k + 1, 2 * k - 1) + [2 * k + 3] + rng(2 * k + 5, 3 * k)
        lens_missing = {1, 2 * k - 1}
    hubs = hubs + [2 * k + 1, 2 * k + 1]
    leaves = set(rng(1, k - 1)) | {3 * k + 1} | set(rng(3 * k + 3, 4 * k))
    lens = set(rng(1, 2 * k)) - lens_missing
    return sorted(hubs), leaves, lens


def pk_check(k, pairs):
    """pairs: list of (hub, leaf). returns None or reason"""
    hubs, leaves, lens = pk_spec(k)
    if sorted(h for h, _ in pairs) != hubs:
        hs = sorted(h for h, _ in pairs)
        from collections import Counter
        a, b = Counter(hs), Counter(hubs)
        return f"hub multiset wrong: extra {sorted((a - b).elements())[:6]} missing {sorted((b - a).elements())[:6]}"
    ls = [x for _, x in pairs]
    if sorted(ls) != sorted(leaves):
        from collections import Counter
        a, b = Counter(ls), Counter(leaves)
        return f"leaves wrong: extra {sorted((a - b).elements())[:6]} missing {sorted((b - a).elements())[:6]}"
    L = sorted(abs(h - x) for h, x in pairs)
    if L != sorted(lens):
        from collections import Counter
        a, b = Counter(L), Counter(lens)
        return f"lengths wrong: extra {sorted((a - b).elements())[:6]} missing {sorted((b - a).elements())[:6]}"
    return None


def arrow(pairs, X, c):
    for h in X:
        pairs.append((h, c - h))


# ---------------------------------------------------------------- Families
def family_I(k):
    assert k % 4 == 0
    P = []
    arrow(P, rng(k + 1, 3 * k // 2), 2 * k)
    arrow(P, rng(3 * k // 2 + 1, 2 * k - 2), 2 * k - 1)
    arrow(P, [5 * k // 2 - 1], 3 * k - 2)
    arrow(P, rng(5 * k // 2 + 1, 3 * k - 1), 6 * k + 3)
    arrow(P, [3 * k], 6 * k + 1)
    arrow(P, [2 * k + 1], 5 * k + 4)
    arrow(P, [h for h in rng(2 * k + 4, 5 * k // 2) if h % 2 == 0], 6 * k + 4)
    arrow(P, [h for h in rng(2 * k + 1, 5 * k // 2 - 3) if h % 2 == 1], 6 * k)
    return P


def family_II(k):
    assert k % 12 in (2, 6)
    h0 = (k + 3) // 3 if k % 12 == 6 else (k + 7) // 3
    assert (h0 - 3) % 4 == 0
    x = (h0 - 3) // 4
    P = []
    arrow(P, rng(k + 1, 3 * k // 2), 2 * k)
    arrow(P, rng(3 * k // 2 + 1, 2 * k - 2), 2 * k - 1)
    arrow(P, [5 * k // 2 - 1], 3 * k - 2)
    arrow(P, [h for h in rng(5 * k // 2, 3 * k) if h not in (3 * k - 1, 3 * k + 1 - h0)], 6 * k + 1)
    arrow(P, [3 * k - 1], 6 * k + 2 * h0 - 3)
    arrow(P, [3 * k + 1 - h0], 7 * k + 4 - 2 * h0)
    arrow(P, [2 * k + 1], 5 * k + h0 + 1)
    arrow(P, [h for h in rng(2 * k + 1, 5 * k // 2 - 2 * x) if h % 2 == 1]
          + rng(5 * k // 2 - 2 * x + 1, 5 * k // 2 - 2), 6 * k)
    arrow(P, [h for h in rng(2 * k + 4, 5 * k // 2 - 2 * x - 1) if h % 2 == 0], 6 * k + 4)
    return P


def family_III(k):
    assert k % 16 in (1, 9)
    a = (k - 9) // 4
    q = (9 * k + 3) // 4
    if k % 16 == 1:
        L, Lp = 2 * k + 6, 2 * k + 1
    else:
        L, Lp = 2 * k + 5, 2 * k + 3
    P = []
    arrow(P, [h for h in rng(k + 1, 2 * k - 1) if h != (3 * k + 5) // 2], 2 * k)
    arrow(P, [2 * k + 1], (5 * k - 3) // 2)
    arrow(P, [(3 * k + 5) // 2], 5 * k + 5)
    arrow(P, rng(3 * k + 1 - a, 3 * k), 6 * k + 3)
    arrow(P, [(5 * k + 5) // 2], (11 * k + 7) // 2)
    arrow(P, [q], (11 * k + 3) // 2)
    arrow(P, [q - 4], (11 * k - 3) // 2)
    arrow(P, [h for h in rng(L, 3 * k - a)
              if h != (5 * k + 5) // 2 and not (h <= q and (h - q) % 4 == 0)], 6 * k + 5)
    arrow(P, [h for h in rng(Lp, q - 8) if (h - q) % 4 == 0], 6 * k - 3)
    if k % 16 == 1:
        arrow(P, [2 * k + 3], 6 * k + 3)
    else:
        arrow(P, [2 * k + 1], 6 * k - 1)
    return P


# ---------------------------------------------------------------- 22.14 (k odd)
def lower_odd(k):
    P = []
    arrow(P, rng(k + 1, (3 * k + 3) // 2), 2 * k)
    arrow(P, rng((3 * k + 7) // 2, 2 * k - 1), 2 * k + 1)
    arrow(P, [2 * k + 1], 2 * k + 2)
    arrow(P, [(3 * k + 5) // 2], 5 * k + 1)
    return P


def upper(k, rows):
    """rows: list of (list of i, d); hub 3k+1-i, leaf 3k+1+j with j=i+d"""
    P = []
    for I, d in rows:
        for i in I:
            P.append((3 * k + 1 - i, 3 * k + 1 + i + d))
    return P


def table_A(k):
    assert k % 4 == 3
    t = (k - 3) // 4
    tm = t % 4
    top, last = {2: (4 * t - 6, 4 * t - 3), 0: (4 * t - 8, 4 * t - 7),
                 1: (4 * t - 11, 4 * t - 9), 3: (4 * t - 15, 4 * t - 13)}[tm]
    S2 = last - (2 * t + 9)
    assert S2 % 8 == 0
    S = S2 // 8
    assert S >= 0, "S<0"
    rows = [(rng(1, 2 * t - 4), 1), (rng(2 * t - 3, 2 * t + 1), 3), ([2 * t + 9], -11),
            ([4 * t - 5], -(4 * t - 5))]
    holes = {2 * t + 9 + 8 * s for s in range(S)}
    chain = [i for i in rng(2 * t + 2, top) if i not in holes]
    rows.append((chain, 4))
    rows.append(([2 * t + 17 + 8 * s for s in range(S)], -12))
    if tm == 2:
        rows += [([4 * t - 4, 4 * t - 2], 4), ([4 * t - 1], 0), ([4 * t + 1], -8), ([4 * t + 3], -2)]
    elif tm == 0:
        rows += [([4 * t - 6, 4 * t - 4, 4 * t - 2], 4), ([4 * t - 3, 4 * t - 1], 0), ([4 * t + 1], -12), ([4 * t + 3], -2)]
    elif tm == 1:
        rows += [([4 * t - 10], 12), (rng(4 * t - 8, 4 * t - 6) + [4 * t - 4, 4 * t - 2], 2), ([4 * t - 3], -10),
                 ([4 * t - 1, 4 * t + 1, 4 * t + 3], -2)]
    else:
        rows += [([4 * t - 14], 16), (rng(4 * t - 12, 4 * t - 8) + [4 * t - 6, 4 * t - 4, 4 * t - 2], 2), ([4 * t - 7], -10),
                 ([4 * t - 3, 4 * t - 1, 4 * t + 1, 4 * t + 3], -2)]
    return lower_odd(k) + upper(k, rows)


def table_B(k):
    assert k % 16 in (5, 13)
    m = (k - 1) // 2
    if k % 16 == 13:
        top, last = k - 9, k - 6
    else:
        top, last = k - 11, k - 10
    S2 = last - (m + 9)
    assert S2 % 8 == 0
    S = S2 // 8
    assert S >= 0, "S<0"
    holes = [m + 9 + 8 * s for s in range(S + 1)]
    rows = [(rng(1, m - 5), 1), (rng(m - 4, m + 1), 3), ([k - 8], -(k - 8))]
    chain = [i for i in rng(m + 2, top) if i not in set(holes)]
    rows.append((chain, 4))
    rows.append((holes, -12))
    if k % 16 == 13:
        rows += [([k - 7, k - 5], 4), ([k - 4], 0), ([k - 2], -8), ([k], -2)]
    else:
        rows += [([k - 9, k - 7, k - 5], 4), ([k - 6, k - 4], 0), ([k - 2], -12), ([k], -2)]
    return lower_odd(k) + upper(k, rows)


# ---------------------------------------------------------------- 22.15
def table_R(k):
    assert k % 8 in (2, 6)
    u = (k + 2) // 4
    N = 3 * u
    P = []
    for a in range(1, k - 1):
        if a != k // 2 + 3:
            P.append((k + a, k - a))
    P.append((2 * k + 1, 1))
    P.append((2 * k + 1, k // 2 - 3))
    P.append((3 * k // 2 + 3, 7 * k // 2 + 1))
    rows = [(rng(N + 1, k - 2), 1)]
    if u % 2 == 0:
        v = u // 2
        rows += [([1], -1), (rng(2, v), 1), (rng(v + 1, 2 * v - 2), 3), ([2 * v - 1], 2 * v + 1), ([2 * v], 3),
                 ([2 * v + 1], 1 - 2 * v), (rng(2 * v + 2, 3 * v - 3), 3), ([3 * v - 2], 2 * v + 3),
                 ([3 * v - 1], 3 - 2 * v), ([3 * v], 1), ([3 * v + 1], 2 * v + 1), ([3 * v + 2], 1 - 2 * v),
                 (rng(3 * v + 3, 4 * v - 1), -1), ([4 * v], 1), ([4 * v + 1], 1 - 2 * v), ([4 * v + 2], 2 * v - 1),
                 (rng(4 * v + 3, 5 * v + 1), -1), (rng(5 * v + 2, 6 * v - 1), 1), ([6 * v], 4 - 4 * v)]
    else:
        v = (u - 1) // 2
        rows += [([1], -1), (rng(2, v), 1), (rng(v + 1, v + 2), 2 * v - 3), (rng(v + 3, 2 * v - 1), -1),
                 ([2 * v], 2 * v - 1), ([2 * v + 1], 1 - 2 * v), ([2 * v + 2], 2 * v + 3),
                 (rng(2 * v + 3, 3 * v - 1), -3), (rng(3 * v, 3 * v + 2), 1), ([3 * v + 3], 2 * v + 3),
                 (rng(3 * v + 4, 4 * v - 4), 1), ([4 * v - 3], 3), ([4 * v - 2], 1 - 2 * v),
                 (rng(4 * v - 1, 4 * v + 1), 3), ([4 * v + 2], 4), (rng(4 * v + 3, 5 * v - 3), 5),
                 ([5 * v - 2], -2 * v - 1), ([5 * v - 1], 1 - 2 * v), (rng(5 * v, 5 * v + 2), 3),
                 ([5 * v + 3], 1 - 2 * v), (rng(5 * v + 4, 6 * v + 1), 3), ([6 * v + 2], 5 - 2 * v),
                 ([6 * v + 3], -2 * v - 5)]
    return P + upper(k, rows)


# ---------------------------------------------------------------- skeleton
def skeleton_core(k, pairs):
    """J=2k, stems c=0..J-1, q=2, leaves at bottom.  pairs = solution of P(k) (hub,leaf in halved coords)."""
    J = 2 * k
    r = [J - 1, 0] + [J - c for c in range(2, J)]
    w = [J - 1 - c for c in range(J)]
    w[k - 2], w[k - 1], w[k] = k, k - 1, k + 1
    u1 = list(range(J))
    u3 = [J + c for c in range(J)]
    dl = [2 * J + 1 + c for c in range(J)]
    b2 = [J + r[c] - c for c in range(J)]
    b4 = [2 * J + w[c] - c for c in range(J)]
    lv = {b: [] for b in b4}

    def give(h, x):
        if h not in lv:
            raise KeyError(f"hub {h} not a skeleton hub")
        lv[h].append(x)

    for h in range(J + 1, 2 * J - 2, 2):
        give(h, 2 * h + 2)
    for h in range(2 * J + 5, 3 * J, 2):
        give(h, 2 * h - 2 * J)
    if k % 2 == 0:
        give(2 * J, 2 * J + 3); give(2 * J, 2 * J + 6)
        give(2 * J + 2, 3 * J + 3); give(2 * J + 2, 4 * J)
        give(2 * J - 3, 2 * J - 2)
    else:
        give(2 * J, 2 * J - 2); give(2 * J, 2 * J + 3)
        give(2 * J + 2, 3 * J + 3); give(2 * J + 2, 4 * J)
        give(2 * J + 7, 2 * J + 6)
    for a, b in pairs:
        give(2 * a - 1, 2 * b - 1)
    return make_core(J, u1, b2, u3, b4, dl, lv), lv, (b2, b4)


def full(k, pairs):
    """pk check + core check; return reason or None"""
    r = pk_check(k, pairs)
    if r:
        return "P(k): " + r
    try:
        core, lv, _ = skeleton_core(k, pairs)
    except KeyError as e:
        return "skeleton: " + str(e)
    if any(len(v) != 2 for v in lv.values()):
        return "leaf count != 2 at some hub"
    return check_core(2 * k, core, (2, 3))
