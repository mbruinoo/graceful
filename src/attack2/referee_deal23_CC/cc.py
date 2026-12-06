# Referee CC: own implementation, written from README definitions and the deal23 REPORT statements.
# Does not import lib23.py / rules.py / pieces.py.  Uses the repo base families only as data
# (allJ/coord_allj.py, m1hook/coord_m1.py), re-checked here with an own checker.
import sys, os, json, importlib.util, itertools, random
from functools import lru_cache
from collections import Counter

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    src = open(path).read()
    # coord_m1.py runs a check at import; strip module-level statements after the defs
    if name == 'coord_m1':
        src = src.split('\nbad=')[0]
    exec(compile(src, path, 'exec'), mod.__dict__)
    return mod

ALLJ = _load('coord_allj', os.path.join(ROOT, 'src/attack2/explore/allJ/coord_allj.py'))
M1 = _load('coord_m1', os.path.join(ROOT, 'src/attack2/explore/m1hook/coord_m1.py'))

# ---------------------------------------------------------------- checker
def check_tree(edges, J, A, sizes):
    """edges: list of (a,b) labels. Checks: labels 0..m once, lengths 1..m once, tree shape is
    centre(label 0) - J stems of A vertices - hub i with sizes multiset, and growth
    (edges longest first, each after the first brings exactly one new vertex).
    Returns None if ok, else a string."""
    m = len(edges)
    labs = set()
    for a, b in edges: labs.add(a); labs.add(b)
    if labs != set(range(m + 1)): return 'labels'
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)): return 'lengths'
    adj = {v: [] for v in labs}
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    # shape from centre 0
    if len(adj[0]) != J: return 'centre degree %d' % len(adj[0])
    got = []
    seen = {0}
    for w1 in adj[0]:
        prev, cur = 0, w1
        seen.add(cur)
        for step in range(A - 1):
            nb = [x for x in adj[cur] if x != prev]
            if len(nb) != 1: return 'stem not a path'
            prev, cur = cur, nb[0]; seen.add(cur)
        leaves = [x for x in adj[cur] if x != prev]
        for l in leaves:
            if len(adj[l]) != 1: return 'leaf not leaf'
            seen.add(l)
        got.append(len(leaves))
    if len(seen) != m + 1: return 'not connected / extra'
    if sorted(got) != sorted(sizes): return 'sizes %s vs %s' % (sorted(got), sorted(sizes))
    # growth
    es = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
    have = set(es[0])
    for a, b in es[1:]:
        n = (a in have) + (b in have)
        if n != 1: return 'growth'
        have.add(a); have.add(b)
    return None

# ---------------------------------------------------------------- A=2 bases as stems (mid, hub, leaves)
def thm203(J, M):
    m = J * M + 2 * J
    R = lambda c, lo, hi: [c + J * t for t in range(lo, hi + 1)]
    if J == 3:
        return [(m, 2, R(7, 0, M - 1)), (m - 1, 4, R(5, 0, M - 1)), (m - 3, 3, [1] + R(6, 0, M - 2))]
    if J == 6:
        return [(m, 5, [1] + R(9, 1, M - 1)), (m - 1, 7, R(7, 1, M)), (m - 2, 8, R(4, 1, M)),
                (m - 3, 4, R(5, 1, M)), (m - 4, 9, [6] + R(8, 1, M - 1)), (m - 6, 3, [2] + R(6, 1, M - 1))]
    raise ValueError

def base_stems(J, M):
    """the section-20 base placement of S(J,2,M) used by the REPORT"""
    if J in (3, 6): return thm203(J, M)
    if M == 1 and J % 4 in (2, 3):
        e, f = M1.fam(J)
        return [(J + e[h], h, [f[h]]) for h in e]
    return [tuple(s) for s in ALLJ.stems(J, M)]

def stems_edges(st):
    E = []
    for mid, hub, lv in st:
        E.append((0, mid)); E.append((mid, hub))
        for l in lv: E.append((hub, l))
    return E

def seams(st):
    E = stems_edges(st); m = len(E)
    hubs = [h for _, h, _ in st]
    out = []
    for p in range(max(hubs), m + 1):
        tau = sum(1 for a, b in E if max(a, b) <= p)
        if all((max(a, b) > p) == (abs(a - b) > tau) for a, b in E):
            out.append((p, tau))
    return out

# ---------------------------------------------------------------- jump multisets
def is_perm_with_jumps(rho, X):
    D = len(rho)
    if sorted(rho) != list(range(1, D + 1)): return False
    return Counter(rho[x - 1] - x for x in range(1, D + 1)) == Counter(X)

def find_perm(X):
    """return rho (list, rho[x-1]) with jump multiset X, or None. Exact search with memo."""
    X = list(X); D = len(X)
    if D == 0: return []
    vals = sorted(set(X)); cnt0 = tuple(X.count(v) for v in vals)
    K = max(abs(v) for v in vals)
    sys.setrecursionlimit(10000)
    memo = {}
    # state: position x (1-based), mask of used targets in window [x-K, x+K], counts
    def rec(x, mask, cnt):
        if x > D: return []
        key = (x, mask, cnt)
        if key in memo: return memo[key]
        # target x-K must be used by now (positions >= x cannot reach below x-K)
        res = None
        for i, v in enumerate(vals):
            if cnt[i] == 0: continue
            y = x + v
            if y < 1 or y > D: continue
            bit = 1 << (v + K)
            if mask & bit: continue
            nm = mask | bit
            # leaving target x-K: must be used if it exists
            low = x - K
            if 1 <= low and not (nm & 1): continue
            nc = cnt[:i] + (cnt[i] - 1,) + cnt[i + 1:]
            r = rec(x + 1, nm >> 1, nc)
            if r is not None:
                res = [y] + r; break
        memo[key] = res
        return res
    return rec(1, 0, cnt0)

def is_jump(X): return find_perm(X) is not None

def concat(*rhos):
    out = []; off = 0
    for r in rhos:
        out += [y + off for y in r]; off += len(r)
    return out

def reversal(n): return [n + 1 - x for x in range(1, n + 1)]

def sandwich(Y):  # Y a perm of [1,v-1] -> perm of [1,v+1] with extra jumps +v, -v
    v = len(Y) + 1
    return [v + 1] + [y + 1 for y in Y] + [1]

def comb(Ys):  # Ys perms with |Y_i| = w_i - 1 ; jumps {v, -w_1..-w_r} u Y_i
    ws = [len(Y) + 1 for Y in Ys]; v = sum(ws); D = v + 1
    rho = [0] * D
    pts = [1]; cur = v + 1
    rho[0] = v + 1
    for i, w in enumerate(ws):
        nxt = cur - w
        rho[cur - 1] = nxt
        # gap between nxt and cur: points nxt+1..cur-1 (w-1 of them)
        for j, y in enumerate(Ys[i]):
            rho[nxt + j] = nxt + y
        cur = nxt
    return rho

def rotation(p, q):  # jumps {p^q, (-q)^p} on [1,p+q]
    return [x + p if x <= q else x - q for x in range(1, p + q + 1)]

def lemmaZ(A):
    """greedy ordering of a minimal zero-sum multiset A of nonzero ints -> perm on [1, max-min]
    with jumps A plus zeros"""
    A = list(A); pos = sorted([a for a in A if a > 0]); neg = sorted([a for a in A if a < 0])
    s = 0; seq = []; sums = [0]
    while pos or neg:
        if s <= 0:
            a = pos.pop()  # any positive
        else:
            a = neg.pop()
        seq.append(a); s += a; sums.append(s)
    assert s == 0
    lo = min(A); D = max(A) - min(A)
    rho = list(range(1, D + 1))
    pts = sums[:-1]
    assert len(set(pts)) == len(pts), ('repeat', A, sums)
    for i, x in enumerate(pts):
        y = sums[i + 1]
        assert lo + 1 <= x <= max(A) and lo + 1 <= y <= max(A), ('range', A, sums)
        rho[x - lo - 1] = y - lo
    return rho

def window_full(r):  # Lemma 21.4, shifts [-r,r]; returns perm on [1,2r+1] with those jumps
    k = 2 * r + 1; rho = [0] * k
    for t in range(-r, r + 1):
        if t >= 0: s, p = t + 1, 2 * t + 1
        else: s, p = t + 2 * r + 2, 2 * t + 2 * r + 2
        rho[s - 1] = p
    return rho

def window_punct(r):
    k = 2 * r; rho = [0] * k
    for t in list(range(-r, 0)) + list(range(1, r + 1)):
        if t > 0: s, p = t, 2 * t
        else: s, p = t + 2 * r + 1, 2 * t + 2 * r + 1
        rho[s - 1] = p
    return rho

def jumps(rho): return [rho[x - 1] - x for x in range(1, len(rho) + 1)]

# ---------------------------------------------------------------- insertion (Lemma 21.2)
def insert(st, seam, rho):
    """st stems; seam (p,tau) with offset c; rho a permutation of [1,D]; jump at x is a shift t,
    leaf x goes to the (unique) hub with h - c = t, at label p + rho(x)."""
    p, tau = seam; c = p - tau; D = len(rho)
    byshift = {}
    for i, (mid, hub, lv) in enumerate(st):
        byshift.setdefault(hub - c, []).append(i)
    up = lambda y: y + D if y > p else y
    new = [(up(mid), hub, [up(l) for l in lv]) for mid, hub, lv in st]
    for x in range(1, D + 1):
        t = rho[x - 1] - x
        if t not in byshift: raise KeyError('shift %d not available' % t)
        i = byshift[t][0]
        new[i][2].append(p + rho[x - 1])
    return new

def shift_set(J, M=None):
    if M is None: M = 2
    st = base_stems(J, M); sm = seams(st)
    return st, sm
