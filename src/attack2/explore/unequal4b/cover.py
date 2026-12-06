# cover.py -- exact decision: is a size vector reached by the deal lemma (Lemma 22.17) with the
# Theorem 22.8 core?  Tries every arrangement of the sizes on the hubs (half-shifts -k..k).
import sys
from functools import lru_cache
from collections import Counter
from itertools import combinations_with_replacement as cwr
from dm import jm_perm, jm_sat

@lru_cache(maxsize=None)
def is_jm2(X):
    """X: sorted tuple of half-shifts; is 2X a jump multiset?  Exact (DFS, then CP-SAT)."""
    Y = [2 * v for v in X]
    r = jm_perm(Y, 300_000)
    if r == "timeout": r = jm_sat(Y, 600)
    if r == "timeout": raise RuntimeError("undecided %s" % (X,))
    return r is not None

def arrangements(sizes):
    ms = sorted(sizes); used = [False] * len(ms); cur = []
    def rec():
        if len(cur) == len(ms): yield tuple(cur); return
        prev = None
        for i, x in enumerate(ms):
            if used[i] or x == prev: continue
            prev = x; used[i] = True; cur.append(x)
            yield from rec()
            cur.pop(); used[i] = False
    yield from rec()

def reached(J, sizes):
    """returns an arrangement (size of hub with half-shift -k..k) or None."""
    k = (J - 1) // 2
    if min(sizes) < 2: return None
    for arr in arrangements(sizes):
        e = [x - 2 for x in arr]
        if sum((i - k) * e[i] for i in range(J)) != 0: continue
        X = tuple(sorted(i - k for i in range(J) for _ in range(e[i])))
        if is_jm2(X): return arr
    return None

def odd_mults(sizes):
    return sum(1 for v in Counter(sizes).values() if v % 2)

def vectors(J, lo, hi):
    for v in cwr(range(hi, lo - 1, -1), J): yield v
