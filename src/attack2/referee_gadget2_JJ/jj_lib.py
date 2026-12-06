# Referee JJ: own helpers, written from the text of README/REPORTs only.
from collections import Counter

def jumps(perm):
    """perm: dict or list (1-indexed via dict) x -> rho(x). Returns sorted jump list; asserts permutation."""
    if isinstance(perm, list):
        perm = {i + 1: v for i, v in enumerate(perm)}
    D = len(perm)
    assert sorted(perm.keys()) == list(range(1, D + 1)), "domain"
    assert sorted(perm.values()) == list(range(1, D + 1)), "not a permutation"
    return sorted(perm[x] - x for x in perm)

def P(b):  return [s * i for i in range(1, b + 1) for s in (1, -1)]
def R(n):  return [n + 1 - 2 * x for x in range(1, n + 1)]
def F(p, q): return [2 * v for v in P(p)] + R(2 * q)
def Q(O):
    out = []
    for b in O: out += P(b)
    return out

def interleave(r1, r2):
    """r1 on odd positions, r2 on even positions (Lemma 22.18(a)); lists 0-indexed of images 1..len."""
    n1, n2 = len(r1), len(r2)
    assert n1 - n2 in (0, 1)
    res = [0] * (n1 + n2)
    for i, v in enumerate(r1): res[2 * i] = 2 * v - 1
    for i, v in enumerate(r2): res[2 * i + 1] = 2 * v
    return res

def concat(*rs):
    out = []; off = 0
    for r in rs:
        out += [v + off for v in r]; off += len(r)
    return out

def reversal(n): return [n + 1 - x for x in range(1, n + 1)]

def shuffle_P(a):
    """Lemma 21.4 punctured interval [-a,a]\\{0}, k=2a: sigma=t,pi=2t (t>0); sigma=t+2a+1, pi=2t+2a+1 (t<0)."""
    k = 2 * a; res = [0] * k
    for t in list(range(1, a + 1)) + list(range(-a, 0)):
        if t > 0: s, p = t, 2 * t
        else: s, p = t + 2 * a + 1, 2 * t + 2 * a + 1
        res[s - 1] = p
    return res

def skew_perm(b, c):
    """Lemma 21.11: b,c nondecreasing length alpha, b_i<=c_i<=beta. Return permutation list."""
    alpha = len(b); beta = max(c) if c else 0
    beta = max(beta, max(b) if b else 0)
    return skew_perm_beta(b, c, beta)

def skew_perm_beta(b, c, beta):
    alpha = len(b); D = alpha + beta
    rho = {}
    for i in range(1, alpha + 1):
        rho[i + b[i - 1]] = i + c[i - 1]
    for y in range(beta):
        x = y + 1 + sum(1 for v in b if v <= y)
        l = y + 1 + sum(1 for v in c if v <= y)
        rho[x] = l
    return [rho[x] for x in range(1, D + 1)]

def is_jm(X):
    """exact decision by backtracking: does some permutation of [1,len X] have jump multiset X?"""
    D = len(X); cnt = Counter(X); used = [False] * (D + 2)
    vals = sorted(cnt)
    def rec(x):
        if x > D: return True
        for d in vals:
            if cnt[d] and 1 <= x + d <= D and not used[x + d]:
                cnt[d] -= 1; used[x + d] = True
                if rec(x + 1): return True
                cnt[d] += 1; used[x + d] = False
        return False
    return rec(1)
