# Referee's own helpers (independent of the helper's code).
from collections import Counter
import sys
sys.setrecursionlimit(100000)

def jumps(rho):
    """rho: list, rho[x-1] = image of x (1-based values)."""
    return sorted(rho[i] - (i + 1) for i in range(len(rho)))

def is_perm(rho):
    return sorted(rho) == list(range(1, len(rho) + 1))

def lemmaS(b, c, beta):
    """Lemma S from the text: returns rho as a list (1-based values)."""
    alpha = len(b)
    D = alpha + beta
    rho = [None] * D
    for i in range(1, alpha + 1):
        s = i + b[i - 1]; t = i + c[i - 1]
        assert rho[s - 1] is None
        rho[s - 1] = t
    for y in range(beta):
        x = y + 1 + sum(1 for v in b if v <= y)
        l = y + 1 + sum(1 for v in c if v <= y)
        assert rho[x - 1] is None
        rho[x - 1] = l
    return rho

def lemmaS_multiset(b, c, beta):
    cols = [ci - bi for bi, ci in zip(b, c)]
    rows = [-sum(1 for bi, ci in zip(b, c) if bi <= y < ci) for y in range(beta)]
    return sorted(cols + rows)

def is_jm(X):
    """Exact decider by backtracking with memo: is multiset X a jump multiset?"""
    D = len(X)
    if sum(X) != 0: return False
    vals = sorted(set(X))
    cnt0 = tuple(Counter(X)[v] for v in vals)
    memo = set()
    def rec(x, used, cnt):
        if x > D: return True
        key = (x, used, cnt)
        if key in memo: return False
        # pruning: any unused target t < x can never be filled later only if no
        # remaining jump <= t - x; checked implicitly: compute smallest unused target
        t = 1
        while t <= D and (used >> t) & 1: t += 1
        if t < x:
            need = t - x
            if not any(cnt[k] and vals[k] <= need for k in range(len(vals))):
                memo.add(key); return False
        for k, v in enumerate(vals):
            if cnt[k] == 0: continue
            tg = x + v
            if tg < 1 or tg > D or (used >> tg) & 1: continue
            nc = list(cnt); nc[k] -= 1
            if rec(x + 1, used | (1 << tg), tuple(nc)): return True
        memo.add(key)
        return False
    return rec(1, 0, cnt0)

def majorisation(X):
    D = len(X)
    s = sorted(X, reverse=True); t = 0
    for j in range(1, D + 1):
        t += s[j - 1]
        if t > j * (D - j): return False
    s = sorted(X); t = 0
    for j in range(1, D + 1):
        t += s[j - 1]
        if -t > j * (D - j): return False
    return True
