"""Reader B's program, written from the text of sevenths_B_31dec.md and from Rosa-Siran's Propositions 3 and 5.
A tree is a list of adjacency lists. A labelling is (f, low): f node->number, low = the colour that holds 0..|low|-1."""
import subprocess, itertools, random, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))

def need(n): return (3*n + 3)//4
def T(s): return (5*s + 1)//3
def alpha(q, r):
    th = 1 if r > 0 and r % 2 == 0 else 0
    return (-(-7*(q+r)//3) if r <= 2*q+1 else -(-(4*q+5*r)//2)) - th

# ---------- independent checker ----------
def check(adj, lab, nodes=None):
    """bipartite numbering of the subtree on `nodes`; returns its size"""
    f, low = lab
    nodes = set(f) if nodes is None else set(nodes)
    assert set(f) == nodes
    assert sorted(f.values()) == list(range(len(nodes))), "not 0..n-1 once each"
    assert sorted(f[v] for v in low) == list(range(len(low))), "low block"
    L = set()
    for u in nodes:
        for v in adj[u]:
            if v in nodes:
                assert (u in low) != (v in low), "colours"
                L.add(abs(f[u]-f[v]))
    return len(L)

# ---------- the three moves ----------
def comp(lab):
    f, low = lab; n = len(f)
    return ({v: n-1-x for v, x in f.items()}, set(f)-low)
def rev(lab):
    f, low = lab; a = len(low); n = len(f)
    return ({v: (a-1-x if v in low else a+n-1-x) for v, x in f.items()}, set(low))
def join(l1, l2, u1, u2):
    f1, A1 = l1; f2, A2 = l2
    if (u1 in A1) == (u2 in A2): f2, A2 = comp(l2)
    a1, n2 = len(A1), len(f2)
    f = {v: (x if v in A1 else x+n2) for v, x in f1.items()}
    f.update({v: x+a1 for v, x in f2.items()})
    return (f, A1 | A2)
def share(l1, l2, z):
    f1, A1 = l1; f2, A2 = l2
    assert f1[z] == 0 and f2[z] == 0 and z in A1 and z in A2
    a1, n2 = len(A1), len(f2)
    h, _ = rev(l1)
    f = {v: (x if v in A1 else x+n2-1) for v, x in h.items()}
    for v, x in f2.items():
        y = x+a1-1
        assert v != z or f[z] == y
        f[v] = y
    return (f, A1 | A2)

# ---------- end pieces ----------
def star(z, leaves):
    f = {z: 0}; f.update({v: i+1 for i, v in enumerate(leaves)})
    return (f, {z})
def comet(z, paths):
    """Prop 3: paths = [(v, w)], z-v-w.  Returned with z numbered 0."""
    m = len(paths); t = m//3
    f = {z: m}; low = {z}
    for i, (v, w) in enumerate(paths, 1):
        f[v] = 2*m+1-i
        f[w] = i+t if i <= t else (i-t-1 if i <= 2*t+1 else i-1)
        low.add(w)
    return rev((f, low))
def tqr(z, mids, ends):
    """Prop 5: mids = [(x, u, u')] hung by the middle x; ends = [(y, v, y2)] path z-y-v-y2.  z numbered 0."""
    q, r = len(mids), len(ends)
    U = lambda i: 2*q+r-i
    f = {z: U(0)}; low = {z}
    for i, (x, a, b) in enumerate(mids, 1):
        f[x] = 2*q+r+i; f[a] = U(2*i-1); f[b] = U(2*i); low |= {a, b}
    ys = {}
    for i, (y, v, y2) in enumerate(ends, 1):
        f[v] = r-i; low.add(v); ys[i] = y
    partner = {}
    for i in range(1, r+1):
        partner[i] = r+i
    if r >= 2 and r % 2 == 0:
        partner = {i: r+i+1 for i in range(1, r)}; partner[r] = r+1
    # the far leaf of v_i is y_{partner[i]}
    for i, (y, v, y2) in enumerate(ends, 1):
        f[y] = 3*q+r+i; f[y2] = 3*q+r+partner[i]
    return rev((f, low))
def copies(z, cps, paths):
    """section 3: cps = [(c, [(v, leaf)]*3)], paths = [(first, leaf)].  z numbered 0."""
    k, s = len(cps), len(paths); a = s+3*k+1; K = s+k
    x = {z: 0}; y = {}
    for i, (p, v) in enumerate(paths, 1): y[p] = i-1; x[v] = i
    for j, (c, legs) in enumerate(cps, 1):
        y[c] = s+j-1
        for h, (v, lf) in enumerate(legs, 1):
            m = 3*(j-1)+h-1
            x[v] = s+m+1
            y[lf] = K + (m if k % 2 else (m+1) % (3*k))
    f = {v: a-1-t for v, t in x.items()}; f.update({v: a+t for v, t in y.items()})
    return rev((f, set(x)))

# ---------- search (finite cases) ----------
class Searcher:
    def __init__(self):
        self.p = None; self.memo = {}
    def run(self, adj, root, nodes, target, pin, tries=3000):
        order, par = [root], {root: None}
        for u in order:
            for v in adj[u]:
                if v in nodes and v != par[u]: par[v] = u; order.append(v)
        assert len(order) == len(nodes)
        idx = {v: i for i, v in enumerate(order)}
        key = (len(order), target, int(pin)) + tuple(idx[par[v]] for v in order[1:])
        if key not in self.memo:
            if self.p is None:
                self.p = subprocess.Popen([os.path.join(HERE, 'search'), str(tries)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
            self.p.stdin.write(' '.join(map(str, key))+'\n'); self.p.stdin.flush()
            out = self.p.stdout.readline().split()
            self.memo[key] = [int(t) for t in out[1:]] if out[0] == 'OK' else None
        r = self.memo[key]
        if r is None: return None
        f = {v: r[idx[v]] for v in order}
        a = 0
        col = {root: 0}
        for v in order[1:]: col[v] = 1-col[par[v]]
        low = {v for v in order if col[v] == 0}
        lab = (f, low)
        assert check(adj, lab, nodes) >= target and (not pin or f[root] == 0)
        return lab
S = Searcher()

# ---------- the whole argument as an algorithm ----------
def side(adj, u, p, nodes):
    out, st = [u], [(u, p)]
    while st:
        a, b = st.pop()
        for c in adj[a]:
            if c != b and c in nodes: out.append(c); st.append((c, a))
    return out
def is_Y(adj, part):
    ps = set(part)
    if len(ps) != 7: return None
    for c in ps:
        nb = [v for v in adj[c] if v in ps]
        if len(nb) == 3 and all(len([w for w in adj[v] if w in ps]) == 2 for v in nb): return c
    return None
USED = {}
def used(k): USED[k] = USED.get(k, 0)+1

def classify(adj, z, nodes):
    cps, mids, ends, paths, leaves = [], [], [], [], []
    for u in [u for u in adj[z] if u in nodes]:
        br = side(adj, u, z, nodes); b = set(br)
        kids = [v for v in adj[u] if v != z and v in nodes]
        far = lambda v: [w for w in adj[v] if w != u and w in b]
        if len(br) == 1: leaves.append(u)
        elif len(br) == 2: paths.append((u, kids[0]))
        elif len(br) == 3:
            if len(kids) == 2: mids.append((u, kids[0], kids[1]))
            else: ends.append((u, kids[0], far(kids[0])[0]))
        else:
            assert is_Y(adj, br) == u, "a big branch that is not a copy"
            cps.append((u, [(v, far(v)[0]) for v in kids]))
    return cps, mids, ends, paths, leaves

def endtree(adj, z, mids, ends, paths, leaves):
    l = star(z, leaves)
    l = share(l, tqr(z, mids, ends), z)           # z stays 0: the star is the first part
    assert l[0][z] == 0
    return share(l, comet(z, paths), z)

def build(adj, nodes=None):
    nodes = set(range(len(adj))) if nodes is None else set(nodes)
    n = len(nodes)
    assert n >= 4 and is_Y(adj, nodes) is None
    lab = build_(adj, nodes, n)
    assert check(adj, lab, nodes) >= need(n), "short"
    return lab

def build_(adj, nodes, n):
    if n <= 14:
        used('base')
        lab = S.run(adj, min(nodes), nodes, need(n), False)
        assert lab, "base search failed"
        return lab
    order = [min(nodes)]; par = {order[0]: None}
    for u in order:
        for v in adj[u]:
            if v in nodes and v != par[u]: par[v] = u; order.append(v)
    sz = {v: 1 for v in order}
    for v in reversed(order[1:]): sz[par[v]] += sz[v]
    big = []
    for v in order[1:]:
        u = par[v]
        if sz[v] >= 4 and n-sz[v] >= 4:
            A = side(adj, v, u, nodes); B = side(adj, u, v, nodes)
            if is_Y(adj, A) is None and is_Y(adj, B) is None:
                used('join good edge')
                return join(build(adj, B), build(adj, A), u, v)
            big.append((u, v, A, B))
    if not big:
        z = next(z for z in order if all(len(side(adj, u, z, nodes)) <= 3 for u in adj[z] if u in nodes))
        _, mids, ends, paths, leaves = classify(adj, z, nodes)
        if alpha(len(mids), len(ends))+T(len(paths))+len(leaves) >= need(n):
            used('a formula'); return endtree(adj, z, mids, ends, paths, leaves)
        used('a list')
        lab = S.run(adj, z, nodes, need(n), False); assert lab
        return lab
    # case 3
    u, v, A, B = big[0]
    z, c, side_c = (u, v, A) if is_Y(adj, A) is not None else (v, u, B)
    assert is_Y(adj, side_c) == c, "a Y that does not hang by its middle"
    cps, mids, ends, paths, leaves = classify(adj, z, nodes)
    k, q, r, s, t = len(cps), len(mids), len(ends), len(paths), len(leaves)
    assert k >= 1 and n == 1+7*k+3*q+3*r+2*s+t
    cnodes = lambda cs: {w for c, legs in cs for w in [c]+[x for e in legs for x in e]}
    if q+r == 0:
        if k in (2, 4):
            used('b list')
            l1 = S.run(adj, z, {z} | cnodes(cps), need(7*k+1), True, 20000); assert l1
        else:
            used('b formula'); l1 = copies(z, cps, [])
        return share(l1, share(star(z, leaves), comet(z, paths), z), z)
    qrt = lambda: share(star(z, leaves), tqr(z, mids, ends), z)
    C = copies(z, cps, paths)
    if k >= 10 or check(adj, C)+alpha(q, r)+t >= need(n):
        used('c' if k >= 10 else 'd share')
        return share(C, qrt(), z)
    if 5*k+alpha(q, r)+T(s)+t >= need(n):
        used('d join')
        l = endtree(adj, z, mids, ends, paths, leaves)
        for c, legs in cps:
            cn = cnodes([(c, legs)])
            y = share(star(c, []), comet(c, legs), c)          # Y itself: size T(3) = 5
            assert check(adj, y, cn) == 5
            l = join(l, y, z, c)
        return l
    used('d list')
    core = nodes - set(leaves)
    l1 = S.run(adj, z, core, need(len(core)), True, 20000); assert l1, "d list search failed"
    return share(l1, star(z, leaves), z)

# ---------- making trees ----------
def tree(k=0, q=0, r=0, s=0, t=0):
    adj = [[]]
    def add(p):
        adj.append([p]); adj[p].append(len(adj)-1); return len(adj)-1
    for _ in range(k):
        c = add(0)
        for _ in range(3): add(add(c))
    for _ in range(q): x = add(0); add(x); add(x)
    for _ in range(r): add(add(add(0)))
    for _ in range(s): add(add(0))
    for _ in range(t): add(0)
    return adj
def canon(adj):
    n = len(adj); deg = [len(a) for a in adj]; layer = [v for v in range(n) if deg[v] <= 1]; left = n
    while left > 2:
        left -= len(layer); nxt = []
        for v in layer:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1: nxt.append(w)
        layer = nxt
    def code(u, p): return '(' + ''.join(sorted(code(v, u) for v in adj[u] if v != p)) + ')'
    return min(code(c, None) for c in layer)
def all_trees(N):
    cur = [[[]]]
    yield 1, cur
    for n in range(2, N+1):
        seen = {}
        for a in cur:
            for p in range(len(a)):
                b = [list(x) for x in a] + [[p]]; b[p].append(n-1)
                seen.setdefault(canon(b), b)
        cur = list(seen.values())
        yield n, cur
