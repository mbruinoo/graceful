"""Reader B, Lemma 2 on whole trees: sites at 0, leaf or path windows left independent, exchange nodes of many degrees.
No table is used: every node gets its list (old number, new number, weight), and every edge's length is computed from
the two numbers at its ends. Sums over ALL regular edges and ALL mobile nodes are compared with the even use.
Averages only; no tree is labelled."""
import random, sys
import numpy as np
from moves import recipe, total
m = int(sys.argv[1]) if len(sys.argv) > 1 else 48000; cells = 24
t = (np.arange(m)+.5)/m; wt = 2*(1-t)/m
MV = {'U': (t, t/2), 'Ub': (1-t, 1-t/2), 'V': (3*t/4, t/4)}
def hist(v, w): return np.histogram(v, bins=cells, range=(0, 1), weights=w)[0]
def build(ty, path, rng):
    """adj, sites, windows, C, L.  Hubs x of spread degrees; leaves of other parents (I, III) or of sites (II)"""
    adj = []
    def new(*nb):
        adj.append([]); v = len(adj)-1
        for w in nb: adj[v].append(w); adj[w].append(v)
        return v
    s0 = new(); sites = [s0]; spine = new(s0); C = []; L = []; W = []
    degs = [1, 2, 3, 5, 9, 10, 11, 40, 150, 300]
    for d in [d for d in degs if d >= {'I': 3, 'II': 2, 'III': 1}[ty]]*2:
        a = new(spine) if ty != 'III' else None            # a keeps x away from windows and from the spine
        x = new(a) if a is not None else new(s0)
        for _ in range(d-(a is not None)): new(new(x))     # each neighbour of x has one leaf of its own
        C.append(x)
    for _ in range(60):
        if ty == 'II':
            L += [new(s0) for _ in range(20)]
        else:
            p = new(spine); L += [new(p) for _ in range(20)]
    for _ in range(3):
        o = new(spine)
        if path:
            w = [new(o)]
            for _ in range(3): w.append(new(w[-1]))
            new(new(w[-1])); W.append(w)
        else:
            p = new(s0) if rng.random() < .5 else new(o)
            for _ in range(3): new(new(p))
            W.append([p, new(p)])
    return adj, set(sites), W, C, L
def run(ty, path, rng, exchange=True):
    adj, sites, W, C, L = build(ty, path, rng); n = len(adj)
    win = {v for w in W for v in w}; mob = [v for v in range(n) if v not in sites]
    d = {v: sum(w not in sites for w in adj[v]) for v in mob}; con = {v: len(adj[v])-d[v] for v in mob}
    near = win | {u for v in win for u in adj[v]}
    for x in C: assert x not in near and not set(adj[x]) & (set(C) | set(L)) and con[x] == (ty == 'III')
    for l in L: assert l not in near and len(adj[l]) == 1 and con[l] == (ty == 'II')
    edges = [(u, v) for u in mob for v in adj[u] if v in sites or u < v]
    s0 = sum(1 for u, v in edges if v not in sites and (u in win or v in win))
    assert s0 == sum((5 if path else d[w[0]]) for w in W)
    kind = lambda x: ty if ty != 'II' else ('IIs' if d[x] <= 9 else 'IIb')
    tot = {x: total(kind(x), d[x]) for x in C}
    mu = s0/sum(f/mx for f, _, mx, _ in tot.values()); assert mu <= 12*s0/sum(d[x] for x in C)
    role = {v: [] for v in mob}; leaf = {}
    for x in C:
        for mv, w, *who in recipe(kind(x), d[x]):
            for r, y in enumerate(who):
                w1 = w*mu/tot[x][2]
                if y == 'x': role[x].append((mv, r, w1))
                else: leaf[mv, r] = leaf.get((mv, r), 0)+w1/len(L)
    assert sum(leaf.values())*len(L) <= 16*s0
    for l in L: role[l] = [(mv, r, w) for (mv, r), w in leaf.items()]
    if not exchange: role = {v: [] for v in mob}
    u0 = (np.arange(m)+.5)/m; one = np.full(m, 1/m)
    fold = lambda a: np.abs(a)
    num = np.zeros(cells); length = np.zeros(cells); cache = {}
    def change(v, other):                 # law of |new - other(old)| minus law of |old - other(old)|
        out = np.zeros(cells)
        for mv, r, w in role[v]:
            old, new = MV[mv] if r == 0 else MV[mv][::-1]
            out += w*(hist(fold(new-other(old)), wt)-hist(fold(old-other(old)), wt))
        return out
    def get(v, k, other):
        key = (tuple(role[v]), k)
        if key not in cache: cache[key] = change(v, other)
        return cache[key]
    same = hist(fold(2*u0-1), one); flat = hist(u0, one)
    k = np.arange(cells)/cells; ind = (2*(k+1/cells)-(k+1/cells)**2)-(2*k-k*k)        # |a-b|, a and b independent
    for v in mob: num += flat+get(v, 'num', lambda o: 0*o)
    for a, b in edges:
        if b in sites: length += flat+get(a, 'num', lambda o: 0*o)
        elif a in win or b in win: length += ind; assert not role[a] and not role[b]
        else:
            assert not (role[a] and role[b])
            length += same+get(a, 'e', lambda o: 1-o)+get(b, 'e', lambda o: 1-o)
    return s0, mu, np.abs(length*cells-len(edges)).max(), np.abs(num*cells-len(mob)).max()
if __name__ == '__main__':
    rng = random.Random(11)
    for ty in ('I', 'III', 'II'):
        for path in (False, True):
            s0, mu, a, b = run(ty, path, rng); *_, c, _ = run(ty, path, rng, False)
            print('type %-3s %-4s windows: %2d edges at windows, mass %.3f per exchange node; worst error over %d cells: lengths %.3f, '
                  'numbers %.3f (without the exchange: %.2f)' % (ty, 'path' if path else 'leaf', s0, mu, cells, a, b, c))
            assert a < .05 and b < .05 and c > 10*a
