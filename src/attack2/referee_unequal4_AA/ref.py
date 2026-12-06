# Referee AA: own implementation of the cores, the deals of U.5/U.6/U.7 and a tree checker.
# Written from README (Thm 22.8, skeleton Lemma) and the statements in explore/unequal4/REPORT.md.
# P(k) pairings for large even J are taken from the established tables pk/pk2/pk4 (Thms 22.13-22.15).
import sys, os, json, itertools
from collections import Counter
HERE = os.path.dirname(os.path.abspath(__file__))
EX = os.path.join(HERE, '..', 'explore')

# ---------------------------------------------------------------- cores
# a core: list of stems; stem = (c1,c2,c3,c4, [(same_side, coord), ...]); all A = 4 here.
def pairing_F1(J):          # Family 1 of Thm 20.8, J = 4s+1: hub -> list of first leaves
    k = (J - 1) // 2; s = k // 2; P = {}
    for j in range(1, s + 1): P[k + j] = [2 * s + 1 - j]                 # A
    P[k + s + 1] = [3 * k + 2 + s]                                        # B
    for j in range(1, s + 1): P[k + s + 1 + j] = [s + 1 - j]              # C
    P[2 * k + 2] = [3 * k + 2]                                            # D
    for j in range(1, s + 1): P[2 * k + 2 + j] = [4 * k + 3 - j]          # E
    for j in range(1, s): P[2 * k + s + 2 + j] = [3 * k + 2 + s - j]      # F
    return P

def pairing_R(J):           # pairing R of Thm 22.8, J = 4s+3, k = 2s+1
    k = (J - 1) // 2; s = (k - 1) // 2; P = {}
    for h in range(k + 1, k + s + 2): P[h] = [2 * k + 1 - h]
    P[k + s + 2] = [3 * k + s + 3]
    for h in range(k + s + 3, 2 * k + 1): P[h] = [2 * k + 2 - h]
    P[2 * k + 1] = [1, 3 * k + 2]
    P[2 * k + 2] = []
    for h in range(2 * k + 3, 2 * k + s + 3): P[h] = [6 * k + 5 - h]
    for h in range(2 * k + s + 3, 3 * k + 2): P[h] = [6 * k + 4 - h]
    return P

def core228(J):
    assert J % 2 == 1 and J >= 5
    k = (J - 1) // 2
    P = pairing_F1(J) if J % 4 == 1 else pairing_R(J)
    odd = {}
    for j in range(J):
        if J % 4 == 1:
            ts = [2 * j] if j <= k else [2 * j - J]
        else:
            ts = [2 * j + 1] if j < k else ([] if j == k else ([0, 2] if j == k + 1 else [2 * (j - k)]))
        odd[j] = [2 * J + 1 + 2 * t for t in ts]
    stems = []
    for j in range(J):
        u1, b2, u3, b4, d = J - 1 - j, 2 * j + 1, 2 * J - 1 - j, J + 1 + 2 * j, 3 * J - j
        h = b4 // 2
        leaves = [(True, x) for x in odd[j]] + [(True, 2 * x) for x in P[h]]
        stems.append((u1, b2, u3, b4, leaves))
    return stems

def skeleton(J, Ppairs):
    """README skeleton (J = 2k >= 8) + a P(k) solution given as halved (hub, leaf) pairs."""
    k = J // 2
    r = lambda c: J - 1 if c == 0 else (0 if c == 1 else J - c)
    def w(c):
        return {k - 2: k, k - 1: k - 1, k: k + 1}.get(c, J - 1 - c)
    hubs = {}
    stems = []
    for c in range(J):
        b4 = 2 * J + w(c) - c
        stems.append([c, J + r(c) - c, J + c, b4, []]); hubs[b4] = c
    def add(h, x): stems[hubs[h]][4].append((True, x))
    for h in range(J + 1, 2 * J - 2, 2): add(h, 2 * h + 2)
    for h in range(2 * J + 5, 3 * J, 2): add(h, 2 * h - 2 * J)
    if k % 2 == 0:
        add(2 * J, 2 * J + 3); add(2 * J, 2 * J + 6); add(2 * J + 2, 3 * J + 3); add(2 * J + 2, 4 * J); add(2 * J - 3, 2 * J - 2)
    else:
        add(2 * J, 2 * J - 2); add(2 * J, 2 * J + 3); add(2 * J + 2, 3 * J + 3); add(2 * J + 2, 4 * J); add(2 * J + 7, 2 * J + 6)
    for h, f in Ppairs: add(2 * h - 1, 2 * f - 1)
    return [tuple(s) for s in stems]

def pk_pairs(k):
    for mod in ('pk/pk.py', 'pk2/pk2.py', 'pk4/pk4.py'):
        d = os.path.dirname(os.path.join(EX, mod))
        sys.path.insert(0, d); sys.path.insert(0, os.path.join(EX, 'a4even'))
        name = os.path.basename(mod)[:-3]
        cwd = os.getcwd(); os.chdir(d)
        try:
            M = __import__(name)
        finally:
            os.chdir(cwd)
        if M.classes(k): return M.pairs(k)
    return None

def stored_even(J):
    for f in ('a4even/certs_A4even.jsonl', 'a4even/certs_k10.jsonl'):
        for l in open(os.path.join(EX, f)):
            d = json.loads(l)
            if d['J'] == J and d['q'] == 2:
                return [tuple(c[0]) + ([(bool(a), x) for a, x in c[1]],) for c in d['core']]
    return None

def even_core(J):
    c = stored_even(J)
    if c is not None: return c, 'stored'
    p = pk_pairs(J // 2)
    if p is None: return None, None
    return skeleton(J, p), 'skeleton+pk'

def core_params(stems):
    """T, B, s for an A = 4 core (hub at the bottom)."""
    J = len(stems); q = len(stems[0][4]); A = 4
    T = 2 * J + sum(1 for st in stems for same, x in st[4] if not same)   # top: w1, w3, opposite leaves
    B = J * (A + q) - T
    s = sum(1 for st in stems for same, x in st[4] if same)
    return T, B, s

def shifts(stems):
    T, B, s = core_params(stems)
    return [st[3] - (B - s) for st in stems]

# ---------------------------------------------------------------- placement + checker
def place(stems, deal):
    """deal: list of (hub index, pi); pi over [1, D]. Returns (labels of tree as edge list over vertex ids), m."""
    J = len(stems); q = len(stems[0][4]); T, B, s = core_params(stems)
    D = len(deal); m = J * (4 + q) + D
    lab = {}; edges = []; vid = [0]
    def new(x):
        vid[0] += 1; lab[vid[0]] = x; return vid[0]
    centre = 0; lab[0] = 0
    hubs = []
    for st in stems:
        c1, c2, c3, c4, lv = st
        v1, v2, v3, v4 = new(m - c1), new(c2), new(m - c3), new(c4)
        edges += [(centre, v1), (v1, v2), (v2, v3), (v3, v4)]
        for same, x in lv:
            edges.append((v4, new(x if same else m - x)))
        hubs.append(v4)
    for i, pi in deal:
        edges.append((hubs[i], new(B + pi)))
    return lab, edges, m

def check(lab, edges, m, target_sizes, J):
    n = m + 1
    if len(lab) != n or len(edges) != m: return 'count'
    if sorted(lab.values()) != list(range(n)): return 'labels'
    L = [abs(lab[a] - lab[b]) for a, b in edges]
    if sorted(L) != list(range(1, m + 1)): return 'lengths'
    adj = {v: [] for v in lab}
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    root = [v for v in lab if lab[v] == 0][0]
    # shape: root degree J, each branch a path of 4 then a star
    if len(adj[root]) != J: return 'centre degree'
    sizes = []
    seen = {root}
    for v1 in adj[root]:
        prev, cur = root, v1
        for step in range(3):
            nb = [x for x in adj[cur] if x != prev]
            if len(nb) != 1: return 'stem shape'
            prev, cur = cur, nb[0]
        hub = cur
        lv = [x for x in adj[hub] if x != prev]
        if any(len(adj[x]) != 1 for x in lv): return 'hub leaves'
        sizes.append(len(lv))
    # connectivity / tree: m edges, n vertices, all reached
    st = [root]; vis = {root}
    while st:
        v = st.pop()
        for x in adj[v]:
            if x not in vis: vis.add(x); st.append(x)
    if len(vis) != n: return 'not connected'
    if sorted(sizes) != sorted(target_sizes): return 'sizes %s vs %s' % (sorted(sizes), sorted(target_sizes))
    # growth: longest first, exactly one end already present
    order = sorted(range(m), key=lambda e: -L[e])
    a, b = edges[order[0]]; have = {a, b}
    if {lab[a], lab[b]} != {0, m}: return 'top bracket'
    for e in order[1:]:
        a, b = edges[e]
        if (a in have) == (b in have): return 'growth'
        have.add(a); have.add(b)
    return 'ok'

# ---------------------------------------------------------------- DM pieces (lists of (value, sigma, pi), local)
def rev(n):            # reversal of [1,n]: sigma = x, pi = n+1-x
    return [(n + 1 - 2 * x, x, n + 1 - x) for x in range(1, n + 1)]
def punct(a):          # Lemma 21.4 punctured interval [-a,a]\{0}, size 2a
    out = []
    for t in range(1, a + 1): out.append((t, t, 2 * t))
    for t in range(-a, 0): out.append((t, t + 2 * a + 1, 2 * t + 2 * a + 1))
    return out
def Zp(): return [(0, 1, 1)]
def Qrow(a):           # Prop U.7a row on [1,2a]
    img = {x: 2 * a + 1 - x for x in range(1, 2 * a + 1)}
    img[a - 1], img[a], img[a + 1], img[a + 2] = a + 1, a, a + 2, a - 1
    return [(img[x] - x, x, img[x]) for x in range(1, 2 * a + 1)]

def concat(pieces):
    out = []; off = 0
    for p in pieces:
        for v, sg, pi in p: out.append((v, sg + off, pi + off))
        off += len(p)
    return out

def is_perm_piece(p):
    n = len(p)
    return sorted(x[1] for x in p) == list(range(1, n + 1)) and sorted(x[2] for x in p) == list(range(1, n + 1)) \
        and all(pi - sg == v for v, sg, pi in p)

def interleave(Y1, Y2):  # Prop U.4: Y1 on odd positions, Y2 on even, values doubled
    assert len(Y1) - len(Y2) in (0, 1)
    return [(2 * v, 2 * sg - 1, 2 * pi - 1) for v, sg, pi in Y1] + [(2 * v, 2 * sg, 2 * pi) for v, sg, pi in Y2]

def assign(row, shift_of_hub, used=None):
    """Turn a DM (value, sigma, pi) into a deal: give each element to a hub of that shift.
    Distinct hubs with equal shift do not occur (shifts are distinct in all cores here)."""
    inv = {}
    for i, t in enumerate(shift_of_hub): inv.setdefault(t, []).append(i)
    for t, l in inv.items(): assert len(l) == 1
    return [(inv[v][0], pi) for v, sg, pi in row]
