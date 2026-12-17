# bm.py : graceful placements, the L / D / B moves and checkers, written from the definitions only.
# A placement is given by pos: tuple with pos[d-1] = lower end of the bracket of length d (d = 1..m), on labels 0..m.
import itertools, sys, json, time
from collections import Counter

def edges_of(pos):
    return [(p, p + i + 1) for i, p in enumerate(pos)]

def is_tree_pos(pos):
    m = len(pos); par = list(range(m + 1))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in edges_of(pos):
        ra, rb = f(a), f(b)
        if ra == rb: return False
        par[ra] = rb
    return True

def from_edges(E, nv):
    """labelled edge list on labels 0..nv-1 -> pos if graceful tree placement, else None"""
    m = nv - 1
    if len(E) != m: return None
    pos = [None] * m
    for a, b in E:
        if a > b: a, b = b, a
        d = b - a
        if d < 1 or d > m or pos[d - 1] is not None: return None
        pos[d - 1] = a
    pos = tuple(pos)
    return pos if is_tree_pos(pos) else None

def all_graceful(m):
    if m == 0: return [()]
    return [pos for pos in itertools.product(*[range(m + 1 - k) for k in range(1, m + 1)]) if is_tree_pos(pos)]

def crossing(pos, g):
    """lengths of brackets crossing gap g (one end <= g-1, other >= g)"""
    return [i + 1 for i, p in enumerate(pos) if p <= g - 1 < p + i + 1]

def apply_B(pos, g, Q, x_old, y_blk):
    """Move B written as a raw operation: shift labels >= g of pos up by b = len(Q)+1, put Q on g..g+b-1,
    join old label x_old (pre-shift) to block label y_blk (0..b-1). Returns labelled edge list and vertex count."""
    m = len(pos); b = len(Q) + 1
    sh = lambda z: z + b if z >= g else z
    E = [(sh(a), sh(c)) for a, c in edges_of(pos)]
    E += [(g + a, g + c) for a, c in edges_of(Q)]
    E.append((sh(x_old), g + y_blk))
    return E, m + 1 + b

def remove_leaves(pos, S):
    """delete leaf labels S and compress; placement or None (from levels.py)"""
    m = len(pos); Ss = sorted(S)
    if m - len(S) < 1: return None
    c = lambda x: x - sum(1 for s in Ss if s < x)
    new = [None] * (m - len(S))
    for i, p in enumerate(pos):
        a, b = p, p + i + 1
        if a in S or b in S: continue
        d = c(b) - c(a)
        if new[d - 1] is not None: return None
        new[d - 1] = c(a)
    if any(x is None for x in new): return None
    return tuple(new)

def leaves(pos):
    deg = Counter()
    for a, b in edges_of(pos): deg[a] += 1; deg[b] += 1
    return [v for v in range(len(pos) + 1) if deg[v] == 1]

def B_decompositions(pos, general=False):
    """all ways pos arises by one B move with block of b >= 2 vertices and old part of >= 1 edge.
    yields (old_pos, g, block_pos, b). general=True also allows B* (E5 rule: brackets may miss the block entirely,
    and then the connector is the unique bracket with exactly one end in the block, of any length)."""
    m = len(pos)
    for b in range(2, m):
        # brackets 1..b-1 must lie in an interval of b labels
        lo = min(pos[:b - 1]); hi = max(p + i + 1 for i, p in enumerate(pos[:b - 1]))
        if hi - lo != b - 1: continue
        g = lo
        blk = tuple(p - g for p in pos[:b - 1])
        if not is_tree_pos(blk): continue
        inside = lambda z: g <= z <= g + b - 1
        conn = [i for i in range(b - 1, m) if inside(pos[i]) != inside(pos[i] + i + 1)]
        if any(inside(pos[i]) and inside(pos[i] + i + 1) for i in range(b - 1, m)): continue
        if len(conn) != 1: continue
        if not general and conn[0] != b - 1: continue
        ok = True
        for i in range(b - 1, m):
            if i == conn[0]: continue
            p, q = pos[i], pos[i] + i + 1
            if p < g and q > g + b - 1: continue
            if general and (q < g or p > g + b - 1): continue
            ok = False; break
        if not ok: continue
        old = remove_interval(pos, g, b)
        if old is None: continue
        yield old, g, blk, b

def remove_interval(pos, g, b):
    E = []
    for i, p in enumerate(pos):
        a, c = p, p + i + 1
        ina, inc = g <= a < g + b, g <= c < g + b
        if ina or inc: continue
        f = lambda z: z - b if z >= g + b else z
        E.append((f(a), f(c)))
    return from_edges(E, len(pos) + 1 - b)

# ---------- canonical form of the underlying tree (AHU at the centre) ----------
def canon(pos):
    n = len(pos) + 1; adj = [[] for _ in range(n)]
    for a, b in edges_of(pos): adj[a].append(b); adj[b].append(a)
    return canon_adj(adj)

def canon_adj(adj):
    n = len(adj)
    if n == 1: return "()"
    deg = [len(a) for a in adj]; layer = [v for v in range(n) if deg[v] <= 1]; rem = n
    while rem > 2:
        rem -= len(layer); nxt = []
        for v in layer:
            for y in adj[v]:
                deg[y] -= 1
                if deg[y] == 1: nxt.append(y)
        layer = nxt
    def enc(v, p):
        return "(" + "".join(sorted(enc(y, v) for y in adj[v] if y != p)) + ")"
    return min(enc(c, -1) for c in layer)

def progress(msg, done, total, pos=None, hl=()):
    d = {"msg": msg, "done": done, "total": total}
    if pos is not None: d["edges"] = [[a, b, 1 if (b - a) in hl else 0] for a, b in edges_of(pos)]
    print(json.dumps(d), flush=True)
