# Referee BB: my own code, written from README definitions and the REPORT statements.
import json, random, itertools, math

def check_placement(J, sizes, edges, m, A=4):
    """edges: list of (a,b) labels. sizes: list of hub sizes (any order).
    Checks: labels 0..m once, lengths 1..m once, tree shape S(J,4,sizes) with
    the centre at label 0, growth (longest first, one new vertex each)."""
    if len(edges) != m: return "edge count %d != %d" % (len(edges), m)
    verts = set()
    for a, b in edges: verts.add(a); verts.add(b)
    if verts != set(range(m + 1)): return "labels not 0..m"
    lens = sorted(abs(a - b) for a, b in edges)
    if lens != list(range(1, m + 1)): return "lengths not 1..m once"
    adj = {v: [] for v in verts}
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    # shape from label 0
    if len(adj[0]) != J: return "deg(0)=%d != J" % len(adj[0])
    seen = {0}; hubsz = []
    for s in adj[0]:
        path = [0, s]; cur = s; prev = 0
        for depth in range(1, A):
            if len(adj[cur]) != 2: return "stem vertex depth %d deg %d" % (depth, len(adj[cur]))
            nxt = [x for x in adj[cur] if x != prev][0]
            prev, cur = cur, nxt; path.append(cur)
        hub = cur
        leaves = [x for x in adj[hub] if x != prev]
        for l in leaves:
            if len(adj[l]) != 1: return "leaf not leaf"
        for v in path[1:]+leaves:
            if v in seen: return "revisit"
            seen.add(v)
        hubsz.append(len(leaves))
    if len(seen) != m + 1: return "not spanning/tree"
    if sorted(hubsz) != sorted(sizes): return "hub sizes %s != %s" % (sorted(hubsz), sorted(sizes))
    # growth
    have = set(); 
    for a, b in sorted(edges, key=lambda e: -abs(e[0] - e[1])):
        if not have: have |= {a, b}; continue
        ina, inb = a in have, b in have
        if ina == inb: return "growth fails at length %d" % abs(a - b)
        have.add(a); have.add(b)
    return None

def build_edges(J, core, dealt):
    """core: list of stems (u1,b2,u3,b4,[bottom leaf coords]); dealt: list of (stem idx, bottom coord)."""
    m = 4 * J + sum(len(s[4]) for s in core) + len(dealt)
    T = lambda u: m - u
    edges = []
    for (u1, b2, u3, b4, lv) in core:
        edges += [(0, T(u1)), (T(u1), b2), (b2, T(u3)), (T(u3), b4)]
        edges += [(b4, l) for l in lv]
    edges += [(core[i][3], c) for (i, c) in dealt]
    return edges, m

def odd_core(J):
    """Theorem 22.8 core, built from the README text. J odd >= 5."""
    assert J % 2 == 1 and J >= 5
    k = (J - 1) // 2
    hubleaf = {}  # h -> list of x (leaf paired with hub h); even-leaf coordinate is 2x
    if J % 4 == 1:
        s = k // 2
        for j in range(1, s + 1): hubleaf.setdefault(k + j, []).append(k + 1 - j)            # A
        hubleaf.setdefault(k + s + 1, []).append(4 * k + 2 - s)                              # B
        for j in range(1, s + 1): hubleaf.setdefault(k + s + 1 + j, []).append(s + 1 - j)   # C
        hubleaf.setdefault(2 * k + 2, []).append(3 * k + 2)                                  # D
        for j in range(1, s + 1): hubleaf.setdefault(2 * k + 2 + j, []).append(4 * k + 3 - j) # E
        for j in range(1, s): hubleaf.setdefault(2 * k + s + 2 + j, []).append(3 * k + s + 2 - j) # F
    else:
        s = (k - 1) // 2
        for h in range(k + 1, k + s + 2): hubleaf.setdefault(h, []).append(2 * k + 1 - h)    # A
        hubleaf.setdefault(k + s + 2, []).append(3 * k + s + 3)                              # B
        for h in range(k + s + 3, 2 * k + 1): hubleaf.setdefault(h, []).append(2 * k + 2 - h) # C
        hubleaf.setdefault(2 * k + 1, []).extend([1, 3 * k + 2])                             # D
        for h in range(2 * k + 3, 2 * k + s + 3): hubleaf.setdefault(h, []).append(6 * k + 5 - h) # E
        for h in range(2 * k + s + 3, 3 * k + 2): hubleaf.setdefault(h, []).append(6 * k + 4 - h) # G
    core = []
    for j in range(J):
        u1 = J - 1 - j; b2 = 2 * j + 1; u3 = 2 * J - 1 - j; b4 = J + 1 + 2 * j
        h = k + 1 + j; assert b4 == 2 * h
        lv = []
        if J % 4 == 1:
            t = 2 * j if j <= k else 2 * j - J
            lv.append(2 * J + 1 + 2 * t)
        else:
            if j < k: lv.append(2 * J + 1 + 2 * (2 * j + 1))
            elif j == k: pass
            elif j == k + 1: lv += [2 * J + 1, 2 * J + 5]
            else: lv.append(2 * J + 1 + 2 * 2 * (j - k))
        lv += [2 * x for x in hubleaf.get(h, [])]
        core.append((u1, b2, u3, b4, lv))
    return core

def load_even_certs(path):
    out = {}
    for line in open(path):
        d = json.loads(line)
        core = []
        for (path4, leaves, delta) in d["core"]:
            assert all(sd for sd, c in leaves)
            core.append((*path4, [c for sd, c in leaves]))
        out[d["J"]] = core
    return out

def shifts_of(J, core):
    return [c[3] - 2 * J for c in core]

def row_reversal(hs):
    """window row: hs list of half-shifts h (distinct, = -a..a). returns list of (h, sigma, pi) with pi-sigma=2h"""
    a = (len(hs) - 1) // 2
    return [(h, a + 1 - h, a + 1 + h) for h in hs]

def even_skeleton_familyI(k):
    """Skeleton of Thm 22.13 with the Family I pairing, k = 0 mod 4, k >= 8. J = 2k."""
    assert k % 4 == 0 and k >= 8
    J = 2 * k
    r = lambda c: J - 1 if c == 0 else (0 if c == 1 else J - c)
    w = lambda c: {k - 2: k, k - 1: k - 1, k: k + 1}.get(c, J - 1 - c)
    # halved pairing P(k): list of (halved hub, halved leaf)
    pairs = []
    def rng(a, b): return range(a, b + 1)
    for h in rng(k + 1, 3 * k // 2): pairs.append((h, 2 * k - h))
    for h in rng(3 * k // 2 + 1, 2 * k - 2): pairs.append((h, 2 * k - 1 - h))
    pairs.append((5 * k // 2 - 1, 3 * k - 2 - (5 * k // 2 - 1)))
    for h in rng(5 * k // 2 + 1, 3 * k - 1): pairs.append((h, 6 * k + 3 - h))
    pairs.append((3 * k, 6 * k + 1 - 3 * k))
    pairs.append((2 * k + 1, 5 * k + 4 - (2 * k + 1)))
    for h in rng(2 * k + 4, 5 * k // 2):
        if h % 2 == 0: pairs.append((h, 6 * k + 4 - h))
    for h in rng(2 * k + 1, 5 * k // 2 - 3):
        if h % 2 == 1: pairs.append((h, 6 * k - h))
    leaves = {}
    for (h, l) in pairs: leaves.setdefault(2 * h - 1, []).append(2 * l - 1)
    for h in range(J + 1, 2 * J - 2, 2): leaves.setdefault(h, []).append(2 * h + 2)
    for h in range(2 * J + 5, 3 * J, 2): leaves.setdefault(h, []).append(2 * h - 2 * J)
    # k even specials
    leaves.setdefault(2 * J, []).extend([2 * J + 3, 2 * J + 6])
    leaves.setdefault(2 * J + 2, []).extend([3 * J + 3, 4 * J])
    leaves.setdefault(2 * J - 3, []).append(2 * J - 2)
    core = []
    for c in range(J):
        b4 = 2 * J + w(c) - c
        core.append((c, J + r(c) - c, J + c, b4, leaves.get(b4, [])))
    return J, core
