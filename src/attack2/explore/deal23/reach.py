# Exact reach of the deal (Lemma 21.2 with repeats / Lemma 22.17) from a base with hub shifts S
# and base size b0: sizes (multiset) reachable iff some bijection hubs->sizes makes
# {t_i repeated (M_i - b0) times} a jump multiset.
import itertools, sys
from collections import Counter
from jump import is_jump

_cache = {}
def jm(key):
    if key not in _cache:
        r = is_jump(key)
        _cache[key] = r
        _cache[tuple(sorted(-v for v in key))] = r
    return _cache[key]

def distinct_perms(seq):
    seq = sorted(seq)
    def rec(c, n):
        if n == 0: yield (); return
        for v in list(c):
            if c[v]:
                c[v] -= 1
                for r in rec(c, n-1): yield (v,) + r
                c[v] += 1
    yield from rec(Counter(seq), len(seq))

def reach(S, b0, sizes):
    if min(sizes) < b0: return None
    for asg in distinct_perms(sizes):
        X = []
        for t, M in zip(S, asg): X += [t] * (M - b0)
        key = tuple(sorted(X))
        if jm(key): return asg
    return None

def multisets(J, lo, hi):
    return itertools.combinations_with_replacement(range(hi, lo-1, -1), J)
