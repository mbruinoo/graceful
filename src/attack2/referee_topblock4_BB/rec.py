"""Own implementation of the recursion T -> 3T+s+e (L4), offset m, from bases_unified.json."""
import json, sys
from tb import *
import fam
U = json.load(open(DATA + '/bases_unified.json'))
sys.setrecursionlimit(10000)
def stored(m, e):
    return {int(t): [tuple(x) for x in l] for t, l in U.get(f"{m}:{e}", {}).items()}
def direct(m):
    return {int(t): [tuple(x) for x in l] for t, l in U.get(f"{m}:direct", {}).items()}
def classes(m): return (1, -1, 3) if m % 2 else (0, 2, -2)

_cache = {}
def cls(m, e, T):
    """block at offset m with split T and excess e (k = (2T+e-m)/2 legs)"""
    key = (m, e, T)
    if key in _cache: return _cache[key]
    st = stored(m, e)
    if T in st: r = st[T]
    else:
        ep = 2 - e
        cands = []
        for s in (1, 4, 7):
            if (T - s - ep) % 3: continue
            Tp = (T - s - ep) // 3
            if Tp % 3 == (-ep) % 3 and Tp >= min(stored(m, ep) or [10**9]):
                cands.append((s, Tp))
        if len(cands) != 1: raise ValueError(f"no unique predecessor m={m} e={e} T={T}: {cands}")
        s, Tp = cands[0]
        Bp = cls(m, ep, Tp)
        Hh = fam.H(s + 1, Tp)
        r = merge(Bp, m, Tp, Hh, 2 * Tp + s)
    _cache[key] = r
    return r

def build(m, k):
    d = direct(m)
    if k in d: return d[k]
    for e in classes(m):
        T = k + (m - e) // 2
        if T % 3 == (-e) % 3: return cls(m, e, T)
    raise ValueError
