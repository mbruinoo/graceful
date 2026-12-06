# lib.py -- unequal hub sizes for stems of length 4 (and any A): the "deal" construction.
#
# Core format (as in stems3/certs_*.jsonl): {"J","A","q","core": [[path coords c_1..c_A], [[same_side, coord], ...], delta]}.
# deal(C, d, rho): hub i gets q + d[i] leaves; the extra leaves are placed by a permutation rho of [1, D]
# (D = sum d) whose displacement multiset {rho(x) - x} equals {t_i ^ d_i}, t_i = hub coord - (beta - s).
# check(...) tests the tree definition directly (own code; growth simulated edge by edge, not via Theorem 7).
import json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
EXP = os.path.dirname(HERE)

# ---------------------------------------------------------------- cores
def core_odd(J):
    """Theorem 22.8 core (A=4, q=2, odd J>=5), written from the README text."""
    assert J % 2 == 1 and J >= 5
    k = (J - 1) // 2
    if J % 4 == 1:          # Family 1 of Thm 20.8 (hub h -> first leaf), from the README table of 20.8
        s = (J - 1) // 4; kk = 2 * s; f = {}
        for j in range(1, s + 1): f[kk + j] = [kk + 1 - j]
        f[kk + s + 1] = [4 * kk + 2 - s]
        for j in range(1, s + 1): f[kk + s + 1 + j] = [s + 1 - j]
        f[2 * kk + 2] = [3 * kk + 2]
        for j in range(1, s + 1): f[2 * kk + 2 + j] = [4 * kk + 3 - j]
        for j in range(1, s): f[2 * kk + 2 + s + j] = [3 * kk + 2 + s - j]
    else:                   # pairing R of Thm 22.8 (table A..G)
        s = (k - 1) // 2; f = {}
        for h in range(k + 1, k + s + 2): f[h] = [2 * k + 1 - h]
        f[k + s + 2] = [3 * k + s + 3]
        for h in range(k + s + 3, 2 * k + 1): f[h] = [2 * k + 2 - h]
        f[2 * k + 1] = [1, 3 * k + 2]
        for h in range(2 * k + 3, 2 * k + s + 3): f[h] = [6 * k + 5 - h]
        for h in range(2 * k + s + 3, 3 * k + 2): f[h] = [6 * k + 4 - h]
    core = []
    for j in range(J):
        path = [J - 1 - j, 2 * j + 1, 2 * J - 1 - j, J + 1 + 2 * j]
        if J % 4 == 1: ts = [2 * j if j <= k else 2 * j - J]
        else: ts = [2 * j + 1] if j < k else [] if j == k else [0, 2] if j == k + 1 else [2 * (j - k)]
        lv = [[True, 2 * J + 1 + 2 * t] for t in ts] + [[True, 2 * x] for x in f.get(k + 1 + j, [])]
        assert len(lv) == 2
        core.append([path, lv, 3 * J - j])
    return {"J": J, "A": 4, "q": 2, "core": core, "src": "Thm22.8"}

def core_even(J):
    """Even J >= 8: skeleton of Thm 22.13 with a pairing P(k) from the pk/pk2/pk4 tables."""
    k = J // 2
    sys.path.insert(0, os.path.join(EXP, "a4even"))
    import construct
    for mod in ("pk", "pk2", "pk4"):
        sys.path.insert(0, os.path.join(EXP, mod))
        P = __import__(mod)
        sys.path.pop(0)
        if mod in sys.modules: pass
        if P.classes(k):
            out = construct.core(J, P.pairs(k))
            core = [[[c, b2, u3, b4], [[True, f] for f in lv], dl] for (c, b2, u3, b4, lv, dl) in out]
            return {"J": J, "A": 4, "q": 2, "core": core, "src": "skeleton+" + mod}
    return None

def stored(path):
    out = {}
    for line in open(os.path.join(EXP, path)):
        C = json.loads(line); C["src"] = path; out[C["J"]] = C
    return out

# ---------------------------------------------------------------- geometry
def geom(C):
    """T, B, s, beta (last core cell on the hub side) and hub-side flag."""
    J, A, q = C["J"], C["A"], C["q"]
    ht = A % 2 == 1
    top = bot = s = 0
    for path, leaves, d in C["core"]:
        for k in range(1, A + 1):
            if k % 2: top += 1
            else: bot += 1
        for same, c in leaves:
            s += same
            if (ht if same else not ht): top += 1
            else: bot += 1
    T, B = top, bot
    beta = T - 1 if ht else B
    return T, B, s, beta, ht

def shifts(C):
    T, B, s, beta, ht = geom(C)
    return [path[-1] - (beta - s) for path, leaves, d in C["core"]]

# ---------------------------------------------------------------- displacement multisets
def dm_solve(vals, limit=2_000_000):
    """Find a permutation rho of [1, D] with multiset {rho(x)-x} == vals. Returns list of (x, t) or None.
    Depth-first over x = 1..D; prunes on 'largest remaining positive must fit'. None also if node limit hit
    (then returns 'timeout')."""
    D = len(vals)
    if D == 0: return []
    if sum(vals) != 0: return None
    cnt = Counter(vals)
    used = [False] * (D + 2)
    out = []
    nodes = [0]
    keys = sorted(cnt)
    def rec(x):
        if x > D: return True
        nodes[0] += 1
        if nodes[0] > limit: raise TimeoutError
        # targets < x that are still unused can only be hit by later positions with negative t: fine.
        # prune: some target y < x unused and no remaining negative t large enough -> dead
        for t in keys:
            if cnt[t] == 0: continue
            y = x + t
            if y < 1 or y > D or used[y]: continue
            cnt[t] -= 1; used[y] = True; out.append((x, t))
            # prune: smallest unused target must still be reachable: y0 >= x+1 + min remaining t
            ok = True
            y0 = 1
            while y0 <= D and used[y0]: y0 += 1
            if y0 <= D:
                mn = min((u for u in keys if cnt[u] > 0), default=None)
                if mn is None or x + 1 + mn > y0: ok = False
            if ok and rec(x + 1): return True
            cnt[t] += 1; used[y] = False; out.pop()
        return False
    try:
        return out if rec(1) else None
    except TimeoutError:
        return "timeout"

# ---------------------------------------------------------------- the deal construction
def dm_cpsat(vals, secs=60):
    """CP-SAT version of dm_solve."""
    from ortools.sat.python import cp_model
    D = len(vals)
    if D == 0: return []
    if sum(vals) != 0: return None
    md = cp_model.CpModel()
    sg = [md.NewIntVar(max(1, 1 - v), min(D, D - v), "") for v in vals]
    md.AddAllDifferent(sg); md.AddAllDifferent([sg[i] + vals[i] for i in range(D)])
    for i in range(D - 1):
        if vals[i] == vals[i + 1]: md.Add(sg[i] < sg[i + 1])
    so = cp_model.CpSolver(); so.parameters.max_time_in_seconds = secs; so.parameters.num_workers = 4
    r = so.Solve(md)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE): return [(so.Value(sg[i]), vals[i]) for i in range(D)]
    if r == cp_model.INFEASIBLE: return None
    return "timeout"

def core_row(C):
    """The row given by (P): hub i gets sigma = delta_i - s, pi = c_A + delta_i - beta."""
    T, B, s, beta, ht = geom(C)
    return [(i, dl - s, path[-1] + dl - beta) for i, (path, lv, dl) in enumerate(C["core"])]

def concat(rows):
    """Direct sum of rows: each row is a list of (hub, sigma, pi) with sigma, pi bijections of [1, len]."""
    out, off = [], 0
    for r in rows:
        out += [(i, a + off, b + off) for i, a, b in r]; off += len(r)
    return out

def assign_from_rho(C, d, rho):
    t = shifts(C); pool = {}
    for i in range(len(d)): pool.setdefault(t[i], []).extend([i] * d[i])
    return [(pool[tt].pop(), x, x + tt) for x, tt in rho]

def deal(C, d=None, assign=None, solver="dfs"):
    """Hub i gets q + d[i] leaves. assign: list of (hub, sigma, pi), sigma and pi bijections of [1, D],
    pi - sigma = shift of the hub. If assign is None it is found from d by a DM solver.
    Returns m, edges, sizes (or None if no permutation was found)."""
    J, A, q = C["J"], C["A"], C["q"]
    T, B, s, beta, ht = geom(C)
    t = shifts(C)
    if assign is None:
        vals = sorted(t[i] for i in range(J) for _ in range(d[i]))
        rho = dm_solve(vals, 200000) if solver == "dfs" else "timeout"
        if rho == "timeout": rho = dm_cpsat(vals)
        if rho is None or rho == "timeout": return None
        assign = assign_from_rho(C, d, rho)
    d = [0] * J
    for i, a, b in assign: d[i] += 1
    D = len(assign)
    assert sorted(a for i, a, b in assign) == list(range(1, D + 1))
    assert sorted(b for i, a, b in assign) == list(range(1, D + 1))
    assert all(b - a == t[i] for i, a, b in assign)
    m = J * (A + q) + D
    lab = lambda top, c: m - c if top else c
    extra = {i: [] for i in range(J)}
    for i, a, b in assign: extra[i].append(beta + b)      # dealt coordinate on the hub side
    edges = []
    for i, (path, leaves, dl) in enumerate(C["core"]):
        prev = 0
        for k, c in enumerate(path, 1):
            v = lab(k % 2 == 1, c); edges.append((prev, v)); prev = v
        for same, c in leaves:
            edges.append((prev, lab(ht if same else not ht, c)))
        for c in extra[i]:
            edges.append((prev, lab(ht, c)))
    return m, edges, [q + x for x in d]

def check(J, A, sizes, m, edges):
    """Own check against the definition. sizes: multiset of hub sizes wanted. Returns True or a reason string."""
    if len(edges) != m: return "edge count"
    labs = sorted({v for e in edges for v in e})
    if labs != list(range(m + 1)): return "labels"
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)): return "lengths"
    adj = {}
    for a, b in edges: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    if len(adj[0]) != J: return "centre degree"
    got = []
    for w1 in adj[0]:
        prev, cur = 0, w1
        for step in range(2, A + 1):
            nx = [w for w in adj[cur] if w != prev]
            if len(nx) != 1: return "stem"
            prev, cur = cur, nx[0]
        lv = [w for w in adj[cur] if w != prev]
        if any(len(adj[w]) != 1 for w in lv): return "hub leaves"
        got.append(len(lv))
    if sorted(got) != sorted(sizes): return "sizes"
    if J * A + sum(sizes) != m: return "count"
    # growth: longest first, each edge exactly one endpoint already present
    order = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
    have = set(order[0])
    if 0 not in have: return "first edge"
    for a, b in order[1:]:
        if (a in have) == (b in have): return "growth"
        have.add(a); have.add(b)
    return True
