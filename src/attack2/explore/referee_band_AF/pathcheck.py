"""Referee checks (referee_band_AF), independent of other code.

1. Graceful path labellings 0 = a_0, a_1..a_L with {a_j} = {1..L} and
   {|a_{j-1}-a_j|} = {1..L}: count them for L <= 10 (claimed unique: zigzag).
   Also count graceful labellings of the path on L+1 vertices where 0 is
   NOT required at an end (to show what the end condition buys).
2. #CP(m,0) for m <= 5 by brute force.
3. Constructive check: for each choice sequence (sigma_2..sigma_L) in CP^(L-1)
   build the block from the band recipe and verify it from the definition
   (labels once, lengths once, strictly decreasing); check that distinct
   sequences give distinct unordered blocks.
"""
from itertools import permutations, product


def graceful_paths_from0(L):
    out = []
    def rec(seq, usedv, usedd):
        if len(seq) == L + 1:
            out.append(tuple(seq)); return
        for v in range(1, L + 1):
            d = abs(v - seq[-1])
            if v not in usedv and d not in usedd:
                rec(seq + [v], usedv | {v}, usedd | {d})
    rec([0], set(), set())
    return out


def graceful_paths_any(L):
    c = 0
    for p in permutations(range(L + 1)):
        if len({abs(p[i] - p[i + 1]) for i in range(L)}) == L:
            c += 1
    return c // 2  # a path and its reverse are the same labelling


def cp_set(m):
    dom = list(range(-m, m + 1))
    S = []
    for p in permutations(dom):
        s = dict(zip(dom, p))
        if sorted(y - s[y] for y in dom) == dom:
            S.append(s)
    return S


def zigzag(L):
    a, lo, hi = [0], 1, L
    for j in range(L):
        if j % 2 == 0: a.append(hi); hi -= 1
        else: a.append(lo); lo += 1
    return a


def build(m, L, sigmas):
    k = 2 * m + 1
    a = zigzag(L)
    legs = []
    for u1 in range(-m, m + 1):
        u, leg = u1, [a[1] * k + u1]
        for s in sigmas:
            u = s[u]
            leg.append(a[len(leg) + 1] * k + u)
        legs.append(tuple(leg))
    return frozenset(legs)


def valid(m, L, block):
    k = 2 * m + 1; N = k * L
    labs, lens = [], []
    for leg in block:
        prev, pl = 0, 10 ** 9
        for x in leg:
            l = abs(prev - x)
            if l >= pl: return False
            labs.append(x); lens.append(l); prev, pl = x, l
    want = list(range(m + 1, m + N + 1))
    return sorted(labs) == want and sorted(lens) == want


if __name__ == "__main__":
    for L in range(1, 11):
        g = graceful_paths_from0(L)
        extra = graceful_paths_any(L) if L <= 8 else None
        print(f"L={L}: from-0 graceful paths = {len(g)} {g[0] if len(g)==1 else g}"
              f"  zigzag={tuple(zigzag(L))==g[0]}  all graceful paths on 0..L (unrooted) = {extra}")
    for m in range(1, 6):
        print(f"#CP({m},0) = {len(cp_set(m))}")
    for m, Lmax in [(1, 7), (2, 4), (3, 3), (4, 2)]:
        S = cp_set(m)
        for L in range(2, Lmax + 1):
            blocks = set(); ok = True; n = 0
            for sig in product(S, repeat=L - 1):
                b = build(m, L, sig); n += 1
                ok &= valid(m, L, b)
                blocks.add(b)
            print(f"m={m} L={L}: sequences={n} distinct blocks={len(blocks)} all valid={ok}")
