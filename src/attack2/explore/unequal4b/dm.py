# dm.py -- exact decisions about jump multisets (own code).
# A multiset X of D integers is a jump multiset (JM) if X = {rho(x) - x : x in [1, D]} for a permutation rho.
from collections import Counter
from functools import lru_cache
from itertools import product

def jm_perm(X, limit=5_000_000):
    """Return a permutation rho (dict on 1..D) with jump multiset X, None if none, 'timeout' if limit hit."""
    D = len(X); cnt = Counter(X)
    if sum(X) != 0: return None
    if D and (max(X) > D - 1 or min(X) < -(D - 1)): return None
    vals = sorted(cnt); hit = [False] * (D + 2); rho = {}; steps = [0]
    def rec(x, low):                     # low: smallest target not hit yet
        if x > D: return True
        steps[0] += 1
        if steps[0] > limit: raise TimeoutError
        while hit[low]: low += 1
        # target `low` must be hit by some position >= x: needs a value <= low - x
        if not any(cnt[v] and v <= low - x for v in vals): return False
        for v in vals:
            if not cnt[v]: continue
            y = x + v
            if y < 1 or y > D or hit[y]: continue
            cnt[v] -= 1; hit[y] = True; rho[x] = y
            if rec(x + 1, low): return True
            cnt[v] += 1; hit[y] = False
        return False
    try:
        ok = rec(1, 1)
    except TimeoutError:
        return "timeout"
    return dict(rho) if ok else None

def is_jm(X):
    r = jm_perm(list(X))
    if r == "timeout": raise RuntimeError("timeout on %s" % (sorted(X),))
    return r is not None

def jumps(rho):
    return sorted(rho[x] - x for x in rho)

def check_perm(rho, X):
    D = len(X)
    return sorted(rho) == list(range(1, D + 1)) and sorted(rho.values()) == list(range(1, D + 1)) \
        and jumps(rho) == sorted(X)

@lru_cache(maxsize=None)
def _jm_cached(t):
    return is_jm(t)

def splits(X, first=True):
    """Splits X = Y1 + Y2, |Y1| - |Y2| in {0,1}, both JMs. Returns list of (Y1, Y2) (or first one / None)."""
    c = Counter(X); vals = sorted(c); D = len(X); n1 = (D + 1) // 2
    out = []
    for take in product(*[range(c[v] + 1) for v in vals]):
        if sum(take) != n1: continue
        if sum(t * v for t, v in zip(take, vals)) != 0: continue
        Y1 = tuple(sorted(v for t, v in zip(take, vals) for _ in range(t)))
        Y2 = tuple(sorted(v for t, v in zip(take, vals) for _ in range(c[v] - t)))
        if _jm_cached(Y1) and _jm_cached(Y2):
            if first: return (Y1, Y2)
            out.append((Y1, Y2))
    return None if first else out

def profile_multiset(e0, f):
    """half-shift multiset: e0 zeros, f[a-1] copies of each of +a, -a."""
    X = [0] * e0
    for a, x in enumerate(f, 1): X += [a] * x + [-a] * x
    return X

def majorized(X):
    """necessary condition: the j largest sum to at most j(D-j)."""
    D = len(X); s = sorted(X, reverse=True); t = 0
    for j in range(1, D + 1):
        t += s[j - 1]
        if t > j * (D - j): return False
    return True

def subms(c, n, vals=None):
    """sub-multisets of Counter c of size n with sum 0, as tuples of counts over vals."""
    vals = vals or sorted(c)
    def rec(i, left, s):
        if i == len(vals):
            if left == 0 and s == 0: yield ()
            return
        v = vals[i]
        for t in range(min(c[v], left) + 1):
            for rest in rec(i + 1, left - t, s + t * v): yield (t,) + rest
    yield from rec(0, n, 0)

def ksplit(X, sizes):
    """Split multiset X into JMs of the given sizes (in order). Returns list of tuples or None."""
    c = Counter(X)
    if not sizes: return [] if sum(c.values()) == 0 else None
    n = sizes[0]; vals = sorted(c)
    for take in subms(c, n, vals):
        Y = tuple(v for t, v in zip(take, vals) for _ in range(t))
        if not majorized(Y): continue
        rest = c.copy()
        for v in Y: rest[v] -= 1
        restl = [v for v in rest.elements()]
        if not _jm_cached(tuple(sorted(Y))): continue
        r = ksplit(restl, sizes[1:])
        if r is not None: return [Y] + r
    return None

def jm_sat(X, secs=120):
    """Exact (CP-SAT) search for a permutation with jump multiset X: dict, None (infeasible) or 'timeout'."""
    from ortools.sat.python import cp_model
    X = sorted(X); D = len(X)
    if D == 0: return {}
    if sum(X) != 0 or max(X) > D - 1 or min(X) < -(D - 1): return None
    md = cp_model.CpModel()
    src = [md.NewIntVar(max(1, 1 - v), min(D, D - v), "") for v in X]
    md.AddAllDifferent(src); md.AddAllDifferent([src[i] + X[i] for i in range(D)])
    for i in range(D - 1):
        if X[i] == X[i + 1]: md.Add(src[i] < src[i + 1])       # symmetry breaking
    so = cp_model.CpSolver(); so.parameters.max_time_in_seconds = secs; so.parameters.num_workers = 4
    r = so.Solve(md)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {so.Value(src[i]): so.Value(src[i]) + X[i] for i in range(D)}
    return None if r == cp_model.INFEASIBLE else "timeout"

def find_jm(X, limit=200_000):
    r = jm_perm(list(X), limit)
    if r == "timeout": r = jm_sat(X)
    return r
