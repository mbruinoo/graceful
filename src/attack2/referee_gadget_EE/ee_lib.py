# ee_lib.py -- referee EE: own implementation, written from README §20, §22 and the tree definition.
# Nothing here is imported from src/attack2/explore/.
from collections import Counter

# ---------------------------------------------------------------- tree checker (definition only)
def check_tree(J, A, sizes, edges):
    """edges: list of (label,label).  Returns True or a reason string.
    Checks: m = number of edges; labels 0..m once; lengths 1..m once; the graph is exactly
    S(J,A,(sizes)) with the centre labelled 0; growth: edges longest first, each has exactly
    one end already present, starting from the vertex labelled 0."""
    m = len(edges)
    if m != J * A + sum(sizes): return "edge count"
    labs = [v for e in edges for v in e]
    if set(labs) != set(range(m + 1)): return "labels"
    L = sorted(abs(a - b) for a, b in edges)
    if L != list(range(1, m + 1)): return "lengths"
    adj = {v: [] for v in range(m + 1)}
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    if len(adj[0]) != J: return "centre degree"
    seen = {0}; hubsz = []
    for w in adj[0]:
        prev, cur = 0, w
        if cur in seen: return "cycle"
        seen.add(cur)
        for _ in range(A - 1):
            if len(adj[cur]) != 2: return "stem degree"
            nxt = [x for x in adj[cur] if x != prev][0]
            prev, cur = cur, nxt
            if cur in seen: return "cycle"
            seen.add(cur)
        leaves = [x for x in adj[cur] if x != prev]
        for x in leaves:
            if len(adj[x]) != 1 or x in seen: return "leaf"
            seen.add(x)
        hubsz.append(len(leaves))
    if len(seen) != m + 1: return "not connected / extra"
    if sorted(hubsz) != sorted(sizes): return "hub sizes %s vs %s" % (sorted(hubsz), sorted(sizes))
    have = {0}
    for a, b in sorted(edges, key=lambda e: -abs(e[0] - e[1])):
        if (a in have) == (b in have): return "growth"
        have.add(a); have.add(b)
    return True

# ---------------------------------------------------------------- Theorem 22.8 core (README formulas)
def family1(J):
    """Theorem 20.8 Family 1, J = 4s+1: dict hub -> first leaf."""
    s = (J - 1) // 4; k = 2 * s; f = {}
    for j in range(1, s + 1): f[k + j] = k + 1 - j                  # A
    f[k + s + 1] = 3 * k + 2 + s                                     # B
    for j in range(1, s + 1): f[k + s + 1 + j] = s + 1 - j           # C
    f[2 * k + 2] = 3 * k + 2                                         # D
    for j in range(1, s + 1): f[2 * k + 2 + j] = 4 * k + 3 - j       # E
    for j in range(1, s): f[2 * k + s + 2 + j] = 3 * k + 2 + s - j   # F
    return {h: [x] for h, x in f.items()}

def pairingR(J):
    """README table R, J = 4s+3, k = 2s+1: dict hub -> list of leaves."""
    k = (J - 1) // 2; s = (k - 1) // 2; f = {}
    for h in range(k + 1, k + s + 2): f[h] = [2 * k + 1 - h]          # A
    f[k + s + 2] = [3 * k + s + 3]                                   # B
    for h in range(k + s + 3, 2 * k + 1): f[h] = [2 * k + 2 - h]      # C
    f[2 * k + 1] = [1, 3 * k + 2]                                    # D
    for h in range(2 * k + 3, 2 * k + s + 3): f[h] = [6 * k + 5 - h]  # E
    for h in range(2 * k + s + 3, 3 * k + 2): f[h] = [6 * k + 4 - h]  # G
    return f

def core_A4(J):
    """Theorem 22.8 core: list over stems j of dict(u1,b2,u3,b4,delta,leaves=[bottom coords])."""
    assert J % 2 == 1 and J >= 5
    k = (J - 1) // 2
    pair = family1(J) if J % 4 == 1 else pairingR(J)
    stems = []
    for j in range(J):
        st = dict(u1=J - 1 - j, b2=2 * j + 1, u3=2 * J - 1 - j, b4=J + 1 + 2 * j, delta=3 * J - j)
        if J % 4 == 1:
            ts = [2 * j] if j <= k else [2 * j - J]
        else:
            ts = [2 * j + 1] if j < k else ([] if j == k else ([0, 2] if j == k + 1 else [2 * (j - k)]))
        h = k + 1 + j
        st['leaves'] = [2 * J + 1 + 2 * t for t in ts] + [2 * x for x in pair.get(h, [])]
        stems.append(st)
    return stems

def core_hyp_A4(J, stems):
    """Check hypotheses (T),(B),(S),(K),(P),(O) of Lemma 22.1 for an A=4 core with bottom leaves."""
    q = 2; T = 2 * J; B = 4 * J; s = 2 * J; K = 4 * J
    tops = sorted([st['u1'] for st in stems] + [st['u3'] for st in stems])
    bots = sorted([st['b2'] for st in stems] + [st['b4'] for st in stems] + [x for st in stems for x in st['leaves']])
    if any(len(st['leaves']) != q for st in stems): return "q"
    if tops != list(range(T)): return "T"
    if bots != list(range(1, B + 1)): return "B"
    if sorted(abs(st['b4'] - x) for st in stems for x in st['leaves']) != list(range(1, s + 1)): return "S"
    co = sorted(v for st in stems for v in (st['u1'], st['u1'] + st['b2'], st['b2'] + st['u3'], st['u3'] + st['b4']))
    if co != list(range(K)): return "K"
    if sorted(st['delta'] for st in stems) != list(range(s + 1, s + J + 1)): return "P1"
    if sorted(st['b4'] + st['delta'] for st in stems) != list(range(B + 1, B + J + 1)): return "P2"
    if any(not (st['u3'] > st['u1'] and st['b4'] > st['b2']) for st in stems): return "O"
    return True

def deal_A4(J, stems, rho, hub_of_jump):
    """Lemma 22.17 for the A=4 core (hubs at bottom, beta = B = 4J).
    rho: dict y -> rho(y) on [1,D]; hub_of_jump: function(jump, y) -> stem index whose shift
    b4 - 2J equals that jump (caller manages multiplicities).  Returns (edges, sizes)."""
    D = len(rho); m = 4 * J + 2 * J + D
    lab_top = lambda u: m - u
    edges = []; sizes = []
    extra = {i: [] for i in range(J)}
    for y in sorted(rho):
        i = hub_of_jump(rho[y] - y, y)
        assert stems[i]['b4'] - 2 * J == rho[y] - y
        extra[i].append(4 * J + rho[y])
    for i, st in enumerate(stems):
        a, b, c, d = lab_top(st['u1']), st['b2'], lab_top(st['u3']), st['b4']
        edges += [(0, a), (a, b), (b, c), (c, d)]
        for x in st['leaves'] + extra[i]: edges.append((d, x))
        sizes.append(len(st['leaves']) + len(extra[i]))
    return edges, sizes

# ---------------------------------------------------------------- jump multisets
def jumps(rho):
    return Counter(rho[y] - y for y in rho)

def is_perm(rho):
    D = len(rho)
    return sorted(rho) == list(range(1, D + 1)) and sorted(rho.values()) == list(range(1, D + 1))

def P(b): return Counter({**{x: 1 for x in range(1, b + 1)}, **{-x: 1 for x in range(1, b + 1)}})

def Q(O):
    c = Counter()
    for b in O: c += P(b)
    return c

def dbl(C): return Counter({2 * v: n for v, n in C.items()})

def concat(perms):
    out = {}; off = 0
    for p in perms:
        for y, v in p.items(): out[y + off] = v + off
        off += len(p)
    return out

def shuffle(b):          # own: jumps P_b
    return {x: (2 * x if x <= b else 2 * x - 2 * b - 1) for x in range(1, 2 * b + 1)}

def reversal(n): return {x: n + 1 - x for x in range(1, n + 1)}

def interleave(a, b):     # a on odd positions, b on even; |a| - |b| in {0,1}; jumps doubled
    out = {}
    for y, v in a.items(): out[2 * y - 1] = 2 * v - 1
    for y, v in b.items(): out[2 * y] = 2 * v
    return out
