"""Theorem 4's construction on whole trees at SCALED-DOWN constants (the theorem's own sizes, >10^13 nodes,
are out of reach). Every node and edge is recounted from the definition. Also the matching lemma alone and
controls that must fail. Standard library only."""
import itertools, random, sys, cmath
from math import ceil, log

class G:
    def __init__(s, d):
        s.d = d; els = list(itertools.product(*[range(x) for x in d])); ix = {e:i for i,e in enumerate(els)}; s.k = k = len(els)
        s.add = [[ix[tuple((a+b)%m for a,b,m in zip(x,y,d))] for y in els] for x in els]
        s.neg = [ix[tuple((-a)%m for a,m in zip(x,d))] for x in els]
    def sub(s, a, b): return s.add[a][s.neg[b]]
    def sum(s, it):
        t = 0
        for a in it: t = s.add[t][a]
        return t

def lam_of(M, k): return 2*ceil(log(M*k, 5)) + 4

def match(g, a, b, c, open_w, lam, rng):
    """pairs (y,l), y used a[y] times, l b[l] times, y-l=z at most c[z]; joins only through open patterns."""
    k = g.k; use = [0]*k; pair = [[] for _ in range(k)]   # pair[l] = list of y paired with a copy of l
    ra = a[:]; rb = b[:]; longest = 0
    for _ in range(sum(a)):
        y0 = rng.choice([y for y in range(k) if ra[y]])
        par_y = {y0: None}; par_l = {}; fr = [y0]; end = None
        while fr and end is None:
            nx = []
            for y in fr:
                for l in range(k):
                    z = g.sub(y, l)
                    if l in par_l or not (open_w[z] and use[z] <= c[z]-lam): continue
                    par_l[l] = y
                    if rb[l]: end = l; break
                    for y2 in pair[l]:
                        if y2 not in par_y: par_y[y2] = l; nx.append(y2)
                if end is not None: break
            fr = nx
        if end is None: return None, longest
        l = end; joins = 0; rb[l] -= 1
        while True:
            y = par_l[l]; pair[l].append(y); use[g.sub(y, l)] += 1; joins += 1
            pl = par_y[y]
            if pl is None: break
            pair[pl].remove(y); use[g.sub(y, pl)] -= 1; l = pl
        ra[y0] -= 1; longest = max(longest, joins)
        assert joins <= lam and all(use[z] <= c[z] for z in range(k))
    return [(y, l) for l in range(k) for y in pair[l]], longest

def zero_block(g, pats, pool):
    """k indices from pool (2k-1 of them) whose patterns add to 0 (Erdos-Ginzburg-Ziv), by dynamic programme."""
    k = g.k; reach = [dict() for _ in range(k+1)]; reach[0][0] = ()
    for i in pool:
        z = pats[i]
        for j in range(k-1, -1, -1):
            for s, t in list(reach[j].items()):
                u = g.add[s][z]
                if u not in reach[j+1]: reach[j+1][u] = t + (i,)
        if 0 in reach[k]: return list(reach[k][0])
    return None

def hall(g, zs, rng, identity=False):
    """order y of the group with y_i - zs[i] all different (M. Hall's chain). zs must add to 0.
    Start from differences all 0; set one row's difference at a time, the last row taking the compensation."""
    k = g.k
    if identity: return list(range(k)) if len({g.sub(i, z) for i, z in enumerate(zs)}) == k else None
    assert g.sum(zs) == 0
    u = list(range(k)); v = list(range(k)); diff = [0]*k; holder = {x: x for x in range(k)}   # holder[v] = row
    q = k-1
    for p in range(k-1):
        al = zs[p]
        if diff[p] == al: continue
        be = g.sub(g.add[diff[p]][diff[q]], al)
        fu = [u[p], u[q]]; fv = {v[p], v[q]}
        del holder[v[p]]; del holder[v[q]]
        row = p; need = al; other = be; take = 0
        for step in range(4*k*k + 10):
            want = g.sub(fu[take], need)
            if want in fv:
                u[row], v[row] = fu[take], want; diff[row] = need; holder[want] = row; fv.remove(want)
                rest = fv.pop(); u[q], v[q] = fu[1-take], rest; diff[q] = other; holder[rest] = q
                assert g.sub(u[q], v[q]) == other
                break
            r = holder.pop(want)                       # evict: row takes fu[take], want
            freed = u[r]; u[row], v[row] = fu[take], want; diff[row] = need; holder[want] = row
            need_r = diff[r]
            fu[take] = freed
            row, need = r, need_r
            take = 1 - take                            # the pending difference goes on the u not just freed
        else:
            raise AssertionError("Hall chain did not end")
    assert sorted(u) == list(range(k)) == sorted(v) and all(g.sub(u[i], v[i]) == zs[i] for i in range(k))
    return u

def tree(g, shape, i, H, rng, light):
    par = [None] + [ (j-1 if shape == 'path' else 0 if shape == 'star' else rng.randrange(j)) for j in range(1, i)]
    kids = [0]*i
    for p in par[1:]: kids[p] += 1
    t = [rng.randrange(H, 3*H) for _ in range(i)]
    for r in range(1, i, 3):                       # every third node is light
        if light and (kids[r] or True): t[r] = 1
    if shape != 'star': t[0] = max(t[0], 1)
    t = [x if (kids[r] or x) else 1 for r, x in enumerate(t)]
    return par, t

def run(g, par, t, rng, H, cap, C1=10, adjust=True, identity=False, tries=30):
    k = g.k; i = len(par); q = sum(t); n = i + q; kap = ceil(C1*i/k) + 1
    heavy = [r for r in range(i) if t[r] >= H]
    for attempt in range(tries):
        x = [None]*i; nu = [0]*k; mu = [0]*k
        for r in range(i):                        # parents come first
            p = par[r]
            al = [v for v in range(k) if nu[v] < kap and (p is None or mu[g.add[v][x[p]]] < kap)]
            assert k - len(al) <= 2*i/kap
            v = rng.choice(al); x[r] = v; nu[v] += 1
            if p is not None: mu[g.add[v][x[p]]] += 1
        deg = [t[r] + (par[r] is not None) for r in range(i)]
        for p in par[1:]: deg[p] += 1
        phi = 0
        for r in range(i):
            for _ in range((deg[r]-1) % _order(g)): phi = g.add[phi][x[r]]
        base = lambda m: [m//k]*k
        def counts(m, extra):
            v = base(m)
            for e in extra: v[e] += 1
            return v
        jn, jm = n % k, (n-1) % k
        sig = lambda v: g.sum(e for e in range(k) for _ in range(v[e]))
        def subset(j, want):
            for _ in range(20000):
                S = rng.sample(range(k), j)
                if g.sum(S) == want: return S
        Sn, Sm = list(range(jn)), list(range(jm))
        if adjust:
            d0 = g.sub(sig(counts(n-1, [])), sig(counts(n, [])))
            if jn not in (0, 2, k-2):
                Sn = subset(jn, g.sub(g.add[d0][g.sum(Sm)], phi))
            else:
                assert jm not in (0, 2, k-2)
                Sm = subset(jm, g.sub(g.add[phi][g.sum(Sn)], d0))
            assert Sn is not None and Sm is not None
        Ns, Ms = counts(n, Sn), counts(n-1, Sm)
        if adjust: assert g.sub(sig(Ms), sig(Ns)) == phi
        N = [Ns[e]-nu[e] for e in range(k)]; M = [Ms[e]-mu[e] for e in range(k)]
        assert sum(N) == q == sum(M)
        M0 = 2*kap + 4; s = min(N+M) - M0; assert s >= 0, (s, kap)
        a = [v-s for v in N]; b = [v-s for v in M]
        assert all(M0 <= v <= 2*M0 for v in a+b); d = sum(a); assert d == q - k*s and d >= M0*k
        pats = [g.neg[x[r]] for r in range(i) for _ in range(t[r])]
        leafpar = [r for r in range(i) for _ in range(t[r])]
        c = [0]*k
        for z in pats: c[z] += 1
        w = [0]*k
        for r in heavy: w[g.neg[x[r]]] += min(t[r], cap)
        lam = lam_of(M0, k)
        pr, longest = match(g, a, b, c, [w[z] > 0 and c[z] >= H for z in range(k)], lam, rng)
        if pr is None: continue
        byz = [[] for _ in range(k)]
        for j, z in enumerate(pats): byz[z].append(j)
        y = [None]*q
        for yv, l in pr: y[byz[g.sub(yv, l)].pop()] = yv
        left = [j for z in range(k) for j in byz[z]]; rng.shuffle(left)
        assert len(left) == k*s
        if g.sum(pats[j] for j in left) != 0:
            return "leftover patterns do not add to 0"
        cache = {}
        while left:
            if len(left) == k: block = left
            else:
                pool = left[-(2*k-1):]; block = zero_block(g, pats, pool); assert block
            assert g.sum(pats[j] for j in block) == 0
            zs = [pats[j] for j in block]
            key = tuple(sorted(zs))
            if key not in cache:
                ys = hall(g, list(key), rng, identity)
                if ys is None: return "Hall ordering failed"
                cache[key] = ys
            for j, yv in zip(sorted(block, key=lambda j: pats[j]), cache[key]): y[j] = yv
            bs = set(block); left = [j for j in left if j not in bs]
        # recount from the definition
        nc = [0]*k; ec = [0]*k
        for r in range(i):
            nc[x[r]] += 1
            if par[r] is not None: ec[g.add[x[r]][x[par[r]]]] += 1
        for j in range(q):
            nc[y[j]] += 1; ec[g.add[y[j]][x[leafpar[j]]]] += 1
        assert sum(nc) == n and sum(ec) == n-1
        if max(nc)-min(nc) <= 1 and max(ec)-min(ec) <= 1:
            return ("ok", n, longest, attempt)
        return "counts not flat"
    return "no augmenting path"

def _order(g):
    o = 1
    for d in g.d:
        o = max(o, d)          # invariant factors: the last divides all
    return o

def lemma_alone(g, rng, c_each=None, M=6, sub=None, lamfix=None):
    k = g.k; lam = lam_of(M, k)
    supp = list(range(k)) if sub is None else sub
    a = [rng.randrange(M, 2*M+1) for _ in range(k)]; b = [rng.randrange(M, 2*M+1) for _ in range(k)]
    while sum(a) != sum(b):
        big, small = (a, b) if sum(a) > sum(b) else (b, a)
        j = rng.randrange(k)
        if big[j] > M: big[j] -= 1
        elif small[rng.randrange(k)] < 2*M:
            jj = rng.choice([e for e in range(k) if small[e] < 2*M]); small[jj] += 1
    d = sum(a); ce = c_each if c_each is not None else max(100*lam, ceil(100*d/len(supp)))
    c = [ce if z in set(supp) else 0 for z in range(k)]
    pr, longest = match(g, a, b, c, [v > 0 for v in c], lam, rng)
    return pr is not None, longest, d, lam, ce

def main():
    rng = random.Random(7); bad = 0; ok = 0; longest = 0; biggest = 0
    groups = [[11], [13], [2, 6], [2, 2, 2, 2], [17], [5, 5], [3, 3, 3], [31]]
    for d in groups:
        g = G(d); k = g.k
        for shape in ('path', 'star', 'random'):
            for light in (False, True):
                i = rng.randrange(2*k, 3*k)
                H = 5*lam_of(2*(ceil(10*i/k)+1)+4, k)
                par, t = tree(g, shape, i, H, rng, light)
                r = run(g, par, t, rng, H, cap=max(1, k*H))
                if isinstance(r, tuple): ok += 1; longest = max(longest, r[2]); biggest = max(biggest, r[1])
                else: bad += 1; print("FAIL", d, shape, light, r)
    print("whole trees: %d cordial, %d failed; largest %d nodes; longest path %d joins" % (ok, bad, biggest, longest))
    for d in ([101], [2]*7, [5, 5, 5], [401]):
        g = G(d); r = lemma_alone(g, rng)
        print("lemma alone, k=%d: done=%s longest=%d d=%d lambda=%d capacity=%d" % ((g.k,)+r))
        bad += not r[0]
    # controls: each must fail
    ctl = []
    g = G([11]); par, t = tree(g, 'random', 25, 150, rng, False)
    res = [run(g, par, t, rng, 150, 10**6, adjust=False) for _ in range(12)]
    ctl.append(("no choice of targets", sum(not isinstance(r, tuple) for r in res), 12, 8))
    res = [run(g, par, t, rng, 150, 10**6, identity=True) for _ in range(12)]
    ctl.append(("identity order for Hall", sum(not isinstance(r, tuple) for r in res), 12, 8))
    g = G([2]*6); even = [z for z in range(g.k) if bin(z).count('1') % 2 == 0]
    # patterns y-l in a subgroup of index 2: number-coset demand and value-coset demand differ
    def coset():
        k = g.k; a = [12 if e in even else 6 for e in range(k)]; b = [6 if e in even else 12 for e in range(k)]
        c = [10**6 if z in even else 0 for z in range(k)]
        return match(g, a, b, c, [v > 0 for v in c], 14, rng)[0] is None
    ctl.append(("patterns in a subgroup of index 2", int(coset()), 1, 1))
    r = lemma_alone(G([101]), rng, c_each=lam_of(6, 101)+1)
    ctl.append(("capacity one above the margin", int(not r[0]), 1, 1))
    for name, f, tot, need in ctl:
        print("control %-36s failed %d of %d" % (name, f, tot)); bad += f < need
    print("RUNS", "PASSED" if not bad else "FAILED %d" % bad)
    return bad > 0
if __name__ == "__main__": sys.exit(main())
