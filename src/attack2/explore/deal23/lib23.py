# Banana trees B(M_1..M_J) (stems of length 2), centre at 0.
# A placement is a list of stems (mid, hub, [leaves]).  Own checker + bases + deal.
import sys, os, io, contextlib
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'allJ'))
from coord_allj import fam as fam_rows          # Theorem 20.8 families (repo code)
with contextlib.redirect_stdout(io.StringIO()):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'm1hook'))
    from coord_m1 import fam as fam_m1          # Theorem 20.11 families (repo code)

def check(stems, sizes=None):
    """Tree definition, from scratch: labels 0..m once, lengths 1..m once, shape
    (centre 0 - J mids - J hubs - leaves), hub sizes, growth (longest first,
    each edge brings exactly one new vertex)."""
    J = len(stems)
    edges = []
    for mid, hub, lv in stems:
        edges.append((0, mid)); edges.append((mid, hub))
        edges += [(hub, x) for x in lv]
    m = len(edges)
    labs = [0] + [v for s in stems for v in [s[0], s[1]] + list(s[2])]
    if sorted(labs) != list(range(m + 1)): return "labels"
    L = sorted(abs(a - b) for a, b in edges)
    if L != list(range(1, m + 1)): return "lengths"
    adj = {}
    for a, b in edges:
        adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
    if len(adj[0]) != J: return "centre degree"
    for mid, hub, lv in stems:
        if adj[mid] != {0, hub}: return "mid"
        if adj[hub] != {mid} | set(lv): return "hub"
        for x in lv:
            if adj[x] != {hub}: return "leaf"
    if sizes is not None and sorted(len(s[2]) for s in stems) != sorted(sizes): return "sizes"
    es = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
    seen = set(es[0])
    if 0 not in seen: return "growth start"
    for a, b in es[1:]:
        if (a in seen) == (b in seen): return "growth"
        seen.add(a); seen.add(b)
    return None

def theorem203(J, M):
    m = J * (M + 2)
    if J == 3:
        return [(m, 2, [7 + 3*t for t in range(M)]), (m-1, 4, [5 + 3*t for t in range(M)]),
                (m-3, 3, [1] + [6 + 3*t for t in range(M-1)])]
    if J == 6:
        return [(m, 5, [1] + [9 + 6*t for t in range(1, M)]), (m-1, 7, [7 + 6*t for t in range(1, M+1)]),
                (m-2, 8, [4 + 6*t for t in range(1, M+1)]), (m-3, 4, [5 + 6*t for t in range(1, M+1)]),
                (m-4, 9, [6] + [8 + 6*t for t in range(1, M)]), (m-6, 3, [2] + [6 + 6*t for t in range(1, M)])]

def rows_base(J, M):
    e, f, hk = fam_rows(J); out = []
    for h in sorted(e):
        if not hk: out.append((J*M + e[h], h, f[h] + [e[h] + J*t for t in range(1, M)]))
        elif h == J: out.append((J*M + J + 2, h, [J + 1 + J*t for t in range(1, M + 1)]))
        elif h == J + 1: out.append((J*M + J, h, f[h] + [2*J + J*t for t in range(1, M - 1)]))
        else: out.append((J*M + e[h] + 1, h, f[h] + [e[h] + J*t for t in range(1, M)]))
    return out

def m1_base(J):
    e, f = fam_m1(J)
    return [(J + e[h], h, [f[h]]) for h in sorted(e)]

def base(J):
    """(stems, M0, p, tau): the smallest §20 base and its offset-J seam."""
    if J == 3: return theorem203(3, 1), 1, 5, 2
    if J == 6: return theorem203(6, 1), 1, 10, 4
    if J % 4 in (0, 1): return rows_base(J, 1), 1, 2*J, J
    return rows_base(J, 2), 2, 2*J, J

def seams(stems):
    """All seams (p,tau) in the §21 sense, with the hubs eligible there (mid > p)."""
    edges = []
    for mid, hub, lv in stems:
        edges += [(0, mid), (mid, hub)] + [(hub, x) for x in lv]
    m = len(edges); hmax = max(s[1] for s in stems); out = []
    for p in range(hmax, m):
        up = sorted(abs(a-b) for a, b in edges if max(a, b) > p)
        lo = sorted(abs(a-b) for a, b in edges if max(a, b) <= p)
        tau = len(lo)
        if lo == list(range(1, tau+1)):
            out.append((p, tau, [s[1] for s in stems if s[0] > p]))
    return out

def deal(stems, p, tau, d, rho):
    """Insert D = sum d leaves at seam (p,tau): d[i] leaves on stem i; rho = permutation
    of [1,D] (list, rho[x-1]) whose jump at x equals shift of the hub of leaf x, where
    leaves are matched to positions x greedily by required jump."""
    c = p - tau; D = sum(d)
    need = {}
    for i, (mid, hub, lv) in enumerate(stems):
        need.setdefault(hub - c, []).extend([i] * d[i])
    owner = [None] * D
    for x in range(1, D + 1):
        owner[x-1] = need[rho[x-1] - x].pop()
    assert all(not v for v in need.values())
    sh = lambda v: v + D if v > p else v
    new = [[sh(mid), hub, [sh(x) for x in lv]] for mid, hub, lv in stems]
    for x in range(1, D + 1):
        new[owner[x-1]][2].append(p + rho[x-1])
    return [tuple(s) for s in new]
