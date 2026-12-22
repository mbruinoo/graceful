"""Carry out the doublings the certificates promise and test the line of T' from the definition."""
import random, sys, collections
from cover_b import *
random.seed(20261222)

class Line:
    """slots as an ordered list of node names; node = ('i',w) inner, ('l',w,nr) leaf, 'y'"""
    def __init__(z, c):
        z.c = c; n = len(edges(c)) + 1; z.o = [None] * n; z.pa = {}; z.nr = 0
        for w, x in enumerate(c['pos']): z.o[x] = ('i', w)
        for w, q in enumerate(c['par']):
            if q >= 0: z.pa[('i', w)] = ('i', q)
        for w, Lw in enumerate(c['lv']):
            for l in Lw: a = z.new(w); z.o[l] = a
        z.o[c['y']] = 'y'; z.pa['y'] = ('i', c['p'])
    def new(z, w): z.nr += 1; a = ('l', w, z.nr); z.pa[a] = ('i', w); return a
    def twin(z, S):
        """copy beside each leaf of S, immediately, away from its node, all at once"""
        at = {a: i for i, a in enumerate(z.o)}; o = []
        for a in z.o:
            if a in S:
                b = z.new(a[1]) if a != 'y' else z.new(z.c['p'])
                o += [b, a] if at[a] < at[z.pa[a]] else [a, b]
            else: o.append(a)
        z.o = o
    def leaf_on_v(z): z.o.append(z.new(0))

def graceful(o, pa):
    at = {a: i for i, a in enumerate(o)}
    return len(at) == len(o) and sorted(abs(at[a] - at[b]) for a, b in pa.items()) == list(range(1, len(o)))

def ready(o, pa, p):
    """some slot can be opened so that the tree with a new leaf on p is graceful: tried slot by slot"""
    N = len(o); at = {a: i for i, a in enumerate(o)}; E = [(min(at[a], at[b]), max(at[a], at[b])) for a, b in pa.items()]
    q = at[p]
    for g in range(1, N + 1):                       # new slot g; v stays on 0
        f = lambda x: x + (x >= g)
        L = [f(b) - f(a) for a, b in E] + [abs(f(q) - g)]
        if len(set(L)) == N and max(L) == N: return g
    return None

AWK = len(sys.argv) > 2
def target(s, n):
    if AWK: return awkward(s, n)
    key = random.choice(list(skeletons(s))); par, p = skeletons(s)[key]; lo = least(par, p); big = n - s
    kind = random.choice(('small', 'one', 'two', 'all', 'near')); x = lo[:]
    pool = [i for i in range(1, s) if i != p]
    for i in range(s): x[i] += random.choice((0, 0, 0, 1, 1, 2))
    if kind == 'near' and pool:
        a = (big - sum(x)) // len(pool)
        for i in pool: x[i] += max(0, a - random.randrange(4))
    elif kind != 'small':
        t = {'one': 1, 'two': 2, 'all': s, 'near': 2}[kind]; W = random.sample(range(s), min(t, s)); rest = big - sum(x)
        cut = sorted(random.randrange(rest + 1) for _ in W[1:]) if rest > 0 else [0] * (len(W) - 1)
        for i, a, b in zip(W, [0] + cut, cut + [max(rest, 0)]): x[i] += b - a
    return key, par, p, lo, x, kind

def awkward(s, n):
    """v and p at their least numbers (v of degree 3 where possible, p without leaf where possible); the others 0, 1 or 2
    except one or two that take all the rest"""
    keys = [k for k, (par, p) in skeletons(s).items() if (sum(q == 0 for q in par) >= 3 or p in par)]
    key = random.choice(keys); par, p = skeletons(s)[key]; x = least(par, p); pool = [i for i in range(1, s) if i != p]; lo = x[:]
    for i in pool: x[i] += random.choice((0, 0, 1))
    if pool:
        W = random.sample(pool, min(len(pool), random.choice((1, 2)))); rest = n - s - sum(x)
        a = random.choice((0, 1, rest // 2, rest // 3, random.randrange(rest + 1))) if len(W) == 2 else 0
        x[W[0]] += rest - a
        if len(W) == 2: x[W[1]] += a
    return key, par, p, lo, x, 'awkward'

if __name__ == '__main__':
    R = int(sys.argv[1]); LL = {s: load(s) for s in (2, 3, 4, 5)}; memo = {}; bad = nocone = 0; big = 0; st = collections.Counter(); d3 = pn = 0; tot = 0
    for t in range(R):
        s = random.choice((3, 4, 5, 5, 5, 5) if AWK else (2, 3, 4, 5, 5, 5, 5, 5)); n = random.choice((20, 60, 150, 300, 300))
        key, par, p, lo, x, kind = target(s, n); st[s, kind] += 1
        if key not in memo: memo[key] = cones(s, key, LL[s])
        _, _, free, C = memo[key]; want = tuple(x[f] for f in free)
        hit = [(c, m) for c in C for m in [coef(c, want)] if m is not None]
        if not hit: nocone += 1; print('NO CONE', par, p, x); continue
        c, mult = random.choice(hit); cert = LL[s][c['cert']][1]; z = Line(cert); m = c['m']; bm = {m[i]: i for i in range(s)}
        steps = [i for i, k in enumerate(mult) for _ in range(k)]
        for S in range(x[0] - cert['cnt'][0]): steps.append('v')
        for S in range(x[p] - cert['cnt'][cert['p']]): steps.append('p')
        random.shuffle(steps)
        first = {a: z.o[a] for a in range(len(z.o))}
        for i in steps:
            if i == 'v': z.leaf_on_v()
            elif i == 'p': z.twin({'y'})
            else: z.twin({first[l] for l in c['sets'][i]})
        # T from the definition, then T' = T - y
        o1 = [a for a in z.o if a != 'y']; pa1 = {a: b for a, b in z.pa.items() if a != 'y'}
        cnt = [0] * s
        for a in o1:
            if a[0] == 'l': cnt[m[a[1]]] += 1
        ok = graceful(z.o, z.pa) and graceful(o1, pa1) and o1[0] == ('i', 0) and cnt == list(x) and ready(o1, pa1, ('i', cert['p'])) is not None
        deg = x[0] + sum(q == 0 for q in par); d3 += deg == 3 and x[0] == 0; pn += x[p] == 0
        bad += not ok; big = max(big, len(o1)); tot += 1
        if not ok: print('BAD', par, p, x, cert)
    print('built', tot, 'wrong', bad, 'no cone', nocone, 'largest tree T prime', big, '; v of degree 3 with no leaf', d3, '; p with no leaf', pn); print(dict(st))
