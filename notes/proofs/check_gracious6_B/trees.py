"""Trees, pieces by plain search (no closure), and the labelling that the proof builds."""
import itertools, random
from collections import Counter, defaultdict
from cert import parse, canon, edges, lay


def rooted(n, _m={}):
    """all rooted trees with n nodes, as canonical nested tuples"""
    if n in _m:
        return _m[n]
    out = []

    def go(left, size, i, acc):
        if left == 0:
            out.append(tuple(sorted(acc)))
            return
        for s in range(min(size, left), 0, -1):
            L = rooted(s)
            for j in range(i if s == size and i is not None else len(L) - 1, -1, -1):
                go(left - s, s, j, acc + [L[j]])
    go(n - 1, n - 1, None, [])
    _m[n] = out
    return out


def adj_of(t):
    adj = []

    def go(b, p):
        v = len(adj)
        adj.append([] if p is None else [p])
        for c in b:
            adj[v].append(go(c, v))
        return v
    go(t, None)
    return adj


def adj_par(par):
    adj = [[] for _ in par]
    for i, p in enumerate(par):
        if i:
            adj[i].append(p)
            adj[p].append(i)
    return adj


def branch(adj, v, w):
    """the branch at v through its neighbour w, as a canonical tuple"""
    return tuple(sorted(branch(adj, w, x) for x in adj[w] if x != v))


def inside(adj, v, w):
    out, stack = {w}, [(v, w)]
    while stack:
        a, b = stack.pop()
        for x in adj[b]:
            if x != a:
                out.add(x)
                stack.append((b, x))
    return out


def free_trees(n):
    """every tree with n nodes once"""
    seen = {}
    for t in rooted(n):
        adj = adj_of(t)
        key = min(branch(adj, None, v) for v in centroids(adj))
        seen.setdefault(key, adj)
    return list(seen.values())


def centroids(adj):
    n = len(adj)
    return [v for v in range(n) if all(2 * len(inside(adj, v, w)) <= n for w in adj[v])]


def colours(adj, c0=0):
    col = {0: c0}
    q = [0]
    for v in q:
        for w in adj[v]:
            if w not in col:
                col[w] = 1 - col[v]
                q.append(w)
    return [col[v] for v in range(len(adj))]


class Finder:
    def __init__(self, lines):
        self.lines = []
        for d in lines:
            self.lines.append((d, [(c, tuple(canon(b) for b in parse(f)), full) for c, f, full in d['cuts']]))
        self.maxe = max(sum(edges(b) for _, f, _ in cuts for b in f) for _, cuts in self.lines)

    def find(self, adj, down=False, rng=None):
        """a listed piece in the tree: (line, [(node, [neighbours taken, in the order of the forest])]) or None.
        down: only branches that point away from node 0."""
        n = len(adj)
        col = colours(adj)
        par = [None] * n
        q = [0]
        for v in q:
            for w in adj[v]:
                if w != par[v]:
                    par[w] = v
                    q.append(w)
        nodes = {}                       # (v,w) -> node set, or None when too big
        code = defaultdict(list)         # v -> [(shape, w)]
        for v in range(n):
            for w in adj[v]:
                if down and w == par[v]:
                    continue
                s = self._small(adj, v, w)
                if s is not None:
                    nodes[v, w] = s
                    code[v].append((branch(adj, v, w), w))
        memo = {}

        def spots(f, full):
            if (f, full) not in memo:
                need = Counter(f)
                memo[f, full] = [v for v in range(n) if (not full or len(f) == len(adj[v]) - 1)
                                 and len(code[v]) >= len(f) and not need - Counter(s for s, _ in code[v])]
            return memo[f, full]
        L = self.lines if rng is None else rng.sample(self.lines, len(self.lines))
        for d, cuts in L:
            cand = [spots(f, u) for _, f, u in cuts]
            if not all(cand):
                continue
            if rng is not None:                  # random use: a few nodes per cut are enough (a piece found is a piece)
                cand = [rng.sample(c, min(8, len(c))) for c in cand]
            for vs in itertools.product(*cand):
                if len(set(vs)) < len(vs):
                    continue
                flip = cuts[0][0] ^ col[vs[0]]
                if any(c ^ flip != col[v] for (c, _, _), v in zip(cuts, vs)):
                    continue
                got = []
                for (c, f, _), v in zip(cuts, vs):
                    free = [(s, w) for s, w in code[v] if not nodes[v, w] & set(vs)]
                    take = []
                    for b in f:
                        i = next((i for i, (s, _) in enumerate(free) if s == b), None)
                        if i is None:
                            break
                        take.append(free.pop(i)[1])
                    else:
                        got.append((v, take))
                        continue
                    break
                if len(got) == len(vs):
                    return d, got
        return None

    def _small(self, adj, v, w):
        out, stack = {w}, [(v, w)]
        while stack:
            a, b = stack.pop()
            for x in adj[b]:
                if x != a:
                    out.add(x)
                    stack.append((b, x))
                    if len(out) > self.maxe:
                        return None
        return out


def caterpillar(adj):
    """gracious numbers 0..m of a caterpillar (Rosa's order: along the spine, low side up, high side down), or None"""
    n = len(adj)
    if n == 1:
        return [0]
    inner = [v for v in range(n) if len(adj[v]) > 1]
    if any(sum(len(adj[w]) > 1 for w in adj[v]) > 2 for v in inner):
        return None
    spine = []
    if inner:
        v = next(v for v in inner if sum(len(adj[w]) > 1 for w in adj[v]) < 2)
    else:
        v = 0
    prev = None
    lo, hi = 0, n - 1
    f = [None] * n
    f[v] = 0
    lo = 1
    low = True
    while v is not None:
        nxt = next((w for w in adj[v] if w != prev and len(adj[w]) > 1), None)
        for w in [w for w in adj[v] if w != prev and w != nxt] + ([nxt] if nxt is not None else []):
            if low:
                f[w] = hi
                hi -= 1
            else:
                f[w] = lo
                lo += 1
        prev, v, low = v, nxt, not low
    return f


def base(adj):
    """gracious numbers for the trees with at most 6 edges: caterpillars, and the node with three legs of 2 edges"""
    f = caterpillar(adj)
    if f is None and len(adj) == 7:
        c = next(v for v in range(7) if len(adj[v]) == 3)
        f = [0] * 7
        for v, p, q in zip(adj[c], (3, 5, 6), (1, 4, 2)):
            f[v], f[next(w for w in adj[v] if w != c)] = p, q
    return f


def is_kgracious(adj, col, f, k):
    m = len(adj) - 1
    ln = [(f[w] - f[v]) % k for v in range(m + 1) for w in adj[v] if col[v] == 0]
    return Counter(x % k for x in f) == Counter(i % k for i in range(m + 1)) and \
        Counter(ln) == Counter(i % k for i in range(1, m + 1))


def label(adj, col, k, finder, rng=None, stats=None, log=None):
    """the induction of the proof, run: numbers mod k for the coloured tree"""
    n = len(adj)
    f = base(adj)
    if f is not None and (n <= k or finder is None or stats is None or rng.random() < .5):
        # adjacent numbers: node 0 of the order is low; use m - f when it must be up
        v = f.index(0)
        return [(x if col[v] == 0 else n - 1 - x) % k for x in f]
    got = finder.find(adj, rng=rng) or finder.find(adj)
    if got is None:
        raise LookupError('no listed piece')
    d, spots = got
    if d['cuts'][0][0] != col[spots[0][0]]:                    # use the other colouring, then turn back
        g = _solve(adj, [1 - c for c in col], k, finder, rng, stats, d, spots, log)
        return [(n - 1 - x) % k for x in g]
    return _solve(adj, col, k, finder, rng, stats, d, spots, log)


def _solve(adj, col, k, finder, rng, stats, d, spots, log):
    n = len(adj)
    order, gone = [], set()

    def walk(p, v, b, out):                                    # preorder of the written forest
        out.append(v)
        kids = [w for w in adj[v] if w != p]
        for c in b:
            i = next(i for i, w in enumerate(kids) if branch(adj, v, w) == canon(c))
            walk(v, kids.pop(i), c, out)
    for (v, take), (_, fs, _) in zip(spots, d['cuts']):
        out = []
        for w, b in zip(take, parse(fs)):
            walk(v, w, b, out)
        order.append(out)
        gone.update(out)
    keep = [v for v in range(n) if v not in gone]
    pos = {v: i for i, v in enumerate(keep)}
    rest = [[pos[w] for w in adj[v] if w in pos] for v in keep]
    g = label(rest, [col[v] for v in keep], k, finder, rng, stats, log)
    f = [None] * n
    for v in keep:
        f[v] = g[pos[v]]
    cut = [v for v, _ in spots]
    r = [f[v] for v in cut]
    key = ','.join(str((x - r[0]) % k) for x in r[1:])
    if key in d['lab']:
        for v, x in zip(itertools.chain(*order), d['lab'][key]):
            f[v] = (x + r[0]) % k
        kind = 'plain'
    else:
        j, L = d['repair'][key]
        v = cut[j]
        x, = [w for w in adj[v] if w not in gone]
        assert col[v] == d['cuts'][j][0]
        b = (f[v] - f[x]) % k if col[v] else (f[x] - f[v]) % k
        new = [v] + order[j] + [w for i, o in enumerate(order) if i != j for w in o]
        assert len(new) == len(L[b])
        for w, y in zip(new, L[b]):
            f[w] = (y + f[x]) % k
        kind = 'repair, neighbour is a cut node' if x in cut else 'repair'
    if stats is not None:
        stats[kind] += 1
    if log is not None:
        log.append((d, spots, kind, key))
    return f
