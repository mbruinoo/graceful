#!/usr/bin/env python3
"""C2a, C2b instances built from the statements; TB implication; top-block form; prime-obstruction scope."""
import itertools, random
from core import check, one_deal, path_deal, all_deals
from blocks import selfsim, is_selfsim_perm
from thmA import glue
from b34 import sat_selfsim

def skolem(t):
    pos = [0] * (2 * t + 1)
    def rec(i):
        if i == 0: return True
        for a in range(1, 2 * t + 1 - i):
            if not pos[a] and not pos[a + i]:
                pos[a] = pos[a + i] = i
                if rec(i - 1): return True
                pos[a] = pos[a + i] = 0
        return False
    if not rec(t): return None
    pairs = {}
    for p in range(1, 2 * t + 1): pairs.setdefault(pos[p], []).append(p)
    return [(i, pairs[i][0], pairs[i][1]) for i in range(1, t + 1)]

def triple_blocks(t):
    out = []
    for i, a_i, b_i in skolem(t):
        a, b = i, a_i + t
        assert a + b == b_i + t and 0 < a < b
        I = [a, b, a + b, -a, -b, -(a + b)]
        psi = {a: a + b, a + b: b, b: -a, -a: -(a + b), -(a + b): -b, -b: a}
        assert is_selfsim_perm(I, psi), I
        out.append((frozenset(I), psi))
    assert sorted(x for I, _ in out for x in I) == sorted(x for x in range(-3*t, 3*t+1) if x)
    return out

def legs_of(G): return sorted((len(l) for l in G), reverse=True)

# C2a: m in 3..30 via SAT psi on P_m; and m=3t via Skolem
random.seed(7)
for m in [3, 4, 5, 7, 10, 12, 13]:
    P = [x for x in range(-m, m + 1) if x]
    psi = sat_selfsim(P)
    S = one_deal([m]) if m % 2 else one_deal([2] * (m // 2))
    for T0legs, T1legs in [([2, 2, 2], [6]), ([3, 2, 1], [2, 2, 1, 1]), ([1] * 6, [5, 1])]:
        T0 = one_deal(T0legs); T1 = one_deal(T1legs)
        G = glue(S, m, [(frozenset([0]), {0: 0}, T0), (frozenset(P), psi, T1)])
        print('C2a m=%d' % m, check(G), 'legs', legs_of(G)[:12], '... edges', sum(map(len, G)))
# C2b: S={2^6}, m=12, t=4; types {2^6},{3^4}, n=12
t = 4; m = 12; k = 25
TB = triple_blocks(t)
S = one_deal([2] * 6); Tp = one_deal([2] * 6); Tq = one_deal([3] * 4)
for alpha in range(0, 26):
    if alpha % 6 not in (0, 1): continue
    j, z = divmod(alpha, 6)
    blocks = [(frozenset([0]), {0: 0}, Tp if z else Tq)]
    for idx, (I, psi) in enumerate(TB): blocks.append((I, psi, Tp if idx < j else Tq))
    G = glue(S, m, blocks)
    L = legs_of(G)
    print('C2b alpha=%2d' % alpha, check(G), '#2:', L.count(2), '#3:', L.count(3), 'pred', 6 + 6 * alpha, 4 * (25 - alpha))
# S={3}, t=1, n=12
S = path_deal(3); TB1 = triple_blocks(1); Tp = one_deal([2] * 6); Tq = one_deal([3] * 4)
for alpha in (0, 1, 6, 7):
    j, z = divmod(alpha, 6)
    blocks = [(frozenset([0]), {0: 0}, Tp if z else Tq)] + [(I, psi, Tp if j else Tq) for I, psi in TB1]
    G = glue(S, 3, blocks); L = legs_of(G)
    print('C2b S={3} alpha=%d' % alpha, check(G), '#3', L.count(3), '#2', L.count(2))

# TB implication: S={L} path deal + a top block at offset L of the remaining legs
for legs in [[2, 2, 2, 2, 2, 2, 2], [3] * 9, [3, 4, 4, 3, 5, 3, 3, 3, 3], [2, 5, 6, 2, 2, 3, 2]]:
    L = min(legs); rest = sorted(legs); rest.remove(L)
    X = one_deal(rest, base=L)
    if X is None: print('no top block found for', rest, 'at', L); continue
    print('TB-implication', legs, 'top block ok', check(X, base=L), 'stacked', check(path_deal(L) + X))

# top-block form of Theorem A, and the prime-obstruction scope: m=1 (k=3), top blocks {2^4} at offset m'=1
X = one_deal([2, 2, 2, 2], base=1)
print('top block {2^4} at offset 1:', X, check(X, base=1))
m, mp = 1, 1; k = 3
W = [-1, 0, 1]; psi = selfsim(W)
for Sl in ([4], [2, 2]):
    S = one_deal(Sl)  # deal on k*m'+m = 4 edges
    G = glue(S, m, [(frozenset(W), psi, X)])
    Mtot = sum(map(len, G))
    print('top-block-form gluing, S=%s:' % Sl, check(G), 'legs', legs_of(G), 'M', Mtot, '2M+1', 2 * Mtot + 1)
