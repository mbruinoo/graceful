"""Referee M: independent implementation of the stems3 Core Lemma, written
from REPORT.md section 1 only.

core: list over stems of (path, leaves, delta)
  path   = [c_1..c_A]       (w_k on top iff k odd; c_0 = 0 is the centre)
  leaves = [(same_side_bool, c_f), ...]  (q per stem)
  delta  = int
"""

def side_top(k):          # path index k >= 1
    return k % 2 == 1

def hypotheses(J, A, q, tau, beta, core):
    """Return list of failed hypothesis names (empty = all hold)."""
    fails = []
    if len(core) != J: fails.append("J")
    if tau + beta != A + q: fails.append("tau+beta")
    hub_top = side_top(A)
    top, bot, same_len, colen, deltas, slots = [], [], [], [], [], []
    O_ok = True
    for path, leaves, delta in core:
        if len(path) != A or len(leaves) != q: fails.append("shape"); continue
        c = [0] + list(path)
        for k in range(1, A + 1):
            (top if side_top(k) else bot).append(c[k])
            colen.append(c[k - 1] + c[k])
            if k >= 2 and not c[k] > c[k - 2]: O_ok = False
        for same, cf in leaves:
            leaf_top = hub_top if same else (not hub_top)
            (top if leaf_top else bot).append(cf)
            if same:
                same_len.append(abs(c[A] - cf))
            else:
                colen.append(c[A] + cf)
                if not cf > c[A - 1]: O_ok = False
        deltas.append(delta); slots.append(c[A] + delta)
    sJ = len(same_len)                      # sigma*J
    kJ = J * (A + q) - sJ                   # kappa*J
    tJ, bJ = tau * J, beta * J
    assert tJ == int(tJ) and bJ == int(bJ)  # tau, beta may be fractions
    tJ, bJ = int(tJ), int(bJ)
    if sorted(top) != list(range(0, tJ)): fails.append("T")
    if sorted(bot) != list(range(1, bJ + 1)): fails.append("B")
    if sorted(same_len) != list(range(1, sJ + 1)): fails.append("S")
    if sorted(colen) != list(range(0, kJ)): fails.append("K")
    row = range(tJ, tJ + J) if hub_top else range(bJ + 1, bJ + J + 1)
    if sorted(deltas) != list(range(sJ + 1, sJ + J + 1)) or sorted(slots) != list(row):
        fails.append("P")
    if not O_ok: fails.append("O")
    return fails

def construct(J, A, q, tau, beta, core, M):
    """Return (m, edges as list of (label_parent, label_child), stem structure)."""
    m = J * (A + M); R = M - q
    assert R >= 0
    hub_top = side_top(A)
    lab = lambda coord, is_top: m - coord if is_top else coord
    edges = []
    stems = []
    for path, leaves, delta in core:
        labs = [0] + [lab(path[k - 1], side_top(k)) for k in range(1, A + 1)]
        for k in range(1, A + 1):
            edges.append((labs[k - 1], labs[k]))
        hubL = labs[A]
        leafL = []
        for same, cf in leaves:
            leafL.append(lab(cf, hub_top if same else not hub_top))
        for t in range(R):
            leafL.append(lab(path[A - 1] + delta + J * t, hub_top))
        for x in leafL: edges.append((hubL, x))
        stems.append((labs, leafL))
    return m, edges, stems

def direct_check(J, A, M, m, edges):
    """Check from the definitions only: tree is S(J,A,M) with label 0 at the
    centre, labels 0..m once, lengths 1..m once, and the longest-first build
    adds exactly one fresh vertex per edge starting from {0,m} (growth),
    plus the heap form (decrease away from 0). Returns error string or None."""
    if m != J * (A + M) or len(edges) != m: return "edge count"
    verts = set()
    adj = {}
    for a, b in edges:
        verts.add(a); verts.add(b)
        adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    if verts != set(range(m + 1)): return "labels"
    lens = sorted(abs(a - b) for a, b in edges)
    if lens != list(range(1, m + 1)): return "lengths"
    # shape: centre 0 has degree J; each neighbour starts a path of A vertices
    # (internal degree 2), last one has exactly M further neighbours, all leaves.
    if len(adj[0]) != J: return "centre degree"
    seen = {0}
    for w in adj[0]:
        prev, cur = 0, w; seen.add(cur)
        for k in range(1, A):
            nb = [x for x in adj[cur] if x != prev]
            if len(nb) != 1: return "path degree"
            prev, cur = cur, nb[0]
            if cur in seen: return "cycle"
            seen.add(cur)
        leaves = [x for x in adj[cur] if x != prev]
        if len(leaves) != M: return "hub degree"
        for x in leaves:
            if len(adj[x]) != 1 or x in seen: return "leaf"
            seen.add(x)
    if len(seen) != m + 1: return "connectivity"
    # growth: longest first
    order = sorted(edges, key=lambda e: -abs(e[0] - e[1]))
    a, b = order[0]
    if {a, b} != {0, m}: return "first bracket"
    have = {0, m}
    for a, b in order[1:]:
        if (a in have) == (b in have): return "growth"
        have.add(a); have.add(b)
    # heap form: decrease away from 0
    stack = [(0, None, m + 1)]
    while stack:
        v, p, L = stack.pop()
        for x in adj[v]:
            if x == p: continue
            l = abs(x - v)
            if not l < L: return "decrease"
            stack.append((x, v, l))
    return None
