#!/usr/bin/env python3
"""Top junction with three large branches of any relative sizes (§43.10, page WHAT_STOPS §1).
  rough N SEED            exact rough labellings at the theorem's sizes, then the end places
  real N SEED [control]   whole trees (smaller sizes), pieces labelled, stacked, tested from the definition;
                          control: one free end moved by one place, every tree must be wrong
Uses reader B's rule and section-3 code (notes/proofs/check_long_arms_8_B/check.py); the top join is new here."""
import sys, os, random
from fractions import Fraction as Q
HERE = os.path.dirname(os.path.abspath(__file__))
B_DIR = os.path.join(HERE, '../../../notes/proofs/check_long_arms_8_B')
sys.path.insert(0, B_DIR)
import check as C

class Top:
    def __init__(s, kids): s.kids3 = kids
    @property
    def size(s): return sum(k.size for k in s.kids3)

def freeroot(F, x, rng):
    if F.kids:
        fo, fe, FA = C.build(F, x + Q(F.R, 2), rng)
        return fo, fe, C.E(FA, 'last', 'free', x - C.positions(fo)[id(FA)])
    FA = C.Blk(F, 'p', Q(F.size), 'all'); return [FA], [], C.E(FA, 'first', 'free', x)

def topjoin(T, rng):
    P, F2, F3 = sorted(T.kids3, key=lambda k: k.size)          # smallest is split by u
    if rng.random() < .5: F2, F3 = F3, F2
    ok = C.cap(C.cap(P.G, C.refl(F2.Fr, P.size)), C.refl(F3.Fr, F3.size))
    ok = [iv for iv in ok if iv[1] > iv[0]]
    if not ok: return None
    a, b = rng.choice(ok); t = a + (b - a) * Q(rng.randint(1, 99), 100)
    po, pe, A = C.build(P, t, rng)
    o2, e2, r2 = freeroot(F2, P.size - t, rng); o3, e3, r3 = freeroot(F3, F3.size - t, rng)
    u = C.Blk(None, 'j', Q(0)); ue = lambda: C.E(u, 'j', 'pin0', 0)
    i = po.index(A)
    order = o3 + po[:i+1] + [u] + po[i+1:] + o2
    edges = e3 + [[ue(), r3]] + pe[:i] + [[C.root_end(P, A, 'pin1', A.lam), ue()]] + pe[i:] + [[ue(), r2]] + e2
    return order, edges

def verify(T, order, edges, mu):
    """every boundary has its own crossing edge, exactly halfway; (b), (c), (d). (a) is not needed at the top."""
    pos = C.positions(order); idx = {id(b): i for i, b in enumerate(order)}
    assert len(edges) == len(order) - 1 and sum(b.lam for b in order) == T.size
    seen = {}
    for k, e in enumerate(edges):
        bd = pos[id(order[k])] + order[k].lam
        i, j = idx[id(e[0]['b'])], idx[id(e[1]['b'])]
        assert (i <= k) != (j <= k), "edge does not cross its boundary"
        pts = []
        for d in e:
            b = d['b']
            if d['type'] == 'free': assert b.kind == 'p' and mu <= d['off'] <= b.lam - mu, "(d)"
            elif b.kind == 'p': assert d['off'] == (0 if d['type'] == 'pin0' else b.lam), "rim"
            pts.append(pos[id(b)] + d['off'])
            if b.kind == 'p':
                assert d['name'] not in seen.setdefault(id(b), {}); seen[id(b)][d['name']] = d['type']
        assert pts[0] + pts[1] == 2 * bd, "not halfway"
        if all(d['type'] != 'free' for d in e):
            assert 'j' in (e[0]['b'].kind, e[1]['b'].kind) and abs(i - j) == 1, "(b)"
    for b in order:
        if b.kind == 'p':
            assert b.lam >= mu
            t = sorted(seen.get(id(b), {}).values())
            assert t.count('free') <= 1 and t not in (['pin0', 'pin0'], ['pin1', 'pin1']), "(c)"

def branch(h, rng, above, wsize, leaf):
    if h == 0: return C.Br(size=leaf())
    R = wsize(above)
    k = [branch(h-1, rng, R, wsize, leaf), branch(rng.randrange(h), rng, R, wsize, leaf)]; rng.shuffle(k)
    return C.Br(R=R, kids=k)

def blocks_counts(order, rng, e, cut):
    count, col = {}, {}
    for b in order:
        if b.kind == 'j':
            c = rng.randrange(2); count[id(b)] = (1-c, c); col[(id(b), 'j')] = c; continue
        if b.part in ('A', 'B'):
            s = b.br.size; t = b.lam if b.part == 'A' else s - b.lam
            if b.br not in cut: cut[b.br] = round(t) + rng.randint(-1, 1)
            n = cut[b.br] if b.part == 'A' else s - cut[b.br]
        else: n = int(b.lam)
        d = rng.choice([-2*e, 2*e, rng.randint(-2*e, 2*e)])
        if (n - d) % 2: d += -1 if d > 0 else 1
        count[id(b)] = ((n+d)//2, (n-d)//2); col[(id(b), 'first')] = rng.randrange(2); col[(id(b), 'last')] = rng.randrange(2)
    return count, col

def rough(ntree, seed):
    rng = random.Random(seed); done = none = fail = ends = 0; minq = 10**30; ratio = 0
    for it in range(ntree):
        H = 1 + it % 3; e = rng.choice([1, 5, 50])
        base = 2**(H+1) * (320*e + 1200)
        wsize = lambda above: base + rng.randrange(base) if above is None else above*8 + rng.randrange(above)
        hs = [rng.randrange(H+1) for _ in range(3)]; hs[rng.randrange(3)] = H
        ks = [branch(h, rng, None, wsize, lambda: 1) for h in hs]
        W = max([N.R for k in ks for N in C.walk(k) if N.kids]); wmin = min([N.R for k in ks for N in C.walk(k) if N.kids])
        ell = 100 * 8**H * W
        scale = [rng.choice([1, 1, 3, 30, 1000]) for _ in ks]       # lopsided on purpose
        for k, f in zip(ks, scale):
            for N in C.walk(k):
                if not N.kids: N.s = f * (ell + rng.randrange(ell))
            C.balance(k, rng, 2.9)
        T = Top(ks); mu = Q(wmin, 20)
        for k in ks: C.prepare(k, mu)
        r = topjoin(T, rng)
        if r is None: none += 1; continue
        order, edges = r; verify(T, order, edges, mu); done += 1
        sizes = sorted(k.size for k in ks); ratio = max(ratio, sizes[2]/sizes[0])
        count, col = blocks_counts(order, rng, e, {})
        pl, idx, below = C.places(order, edges, count, col)
        C.unused(order, edges, pl, count, col, C.ends_of(order, edges))
        for ed in edges:
            for d in ed:
                if d['type'] == 'free':
                    q = pl[(id(d['b']), d['name'])]; c = count[id(d['b'])][col[(id(d['b']), d['name'])]]
                    ends += 1; minq = min(minq, q, c-1-q)
                    if q < 8 or c-1-q < 7: fail += 1
        fail += sum(1 for b in order if b.kind == 'p' and not C.meets_D(b, pl, count, col))
    print(f"rough seed={seed}: {done} triples joined and re-checked, {none} with no place, {ends} free ends "
          f"(smallest place or depth {minq}), {fail} failures; largest branch / smallest up to {ratio:.0f}")

def real(ntree, seed, control):
    rng = random.Random(seed); good = bad = none = nolab = 0; big = 0; ratios = []
    for it in range(ntree):
        e = 1; K = 10; mu = 8*K + 2*K*(2*e+1) + 20
        w0 = 20*mu
        hs = [1, 0, 0] if it % 3 else [1, 1, 0]
        wsize = lambda above: w0 + rng.randrange(50) if above is None else above*8 + rng.randrange(50)
        ks = [branch(h, rng, None, wsize, lambda: 1) for h in hs]
        W = max(N.R for k in ks for N in C.walk(k) if N.kids)
        for k in ks:
            f = rng.choice([1, 1, 2, 4])
            for N in C.walk(k):
                if not N.kids: N.s = f * (6*W + rng.randrange(3*W))
            C.balance(k, rng, 2.2)
            for N in C.walk(k):
                N.word = C.word(N.s if not N.kids else N.R, e, rng)
                if N.kids: N.R = C.nodes(N.word)
                else: N.s = C.nodes(N.word)
        wmin = min(N.R for k in ks for N in C.walk(k) if N.kids); muq = Q(wmin, 20)
        for k in ks: C.prepare(k, muq)
        T = Top(ks); r = topjoin(T, rng)
        if r is None: none += 1; continue
        order, edges = r; verify(T, order, edges, muq)
        info = {}
        for b in order:
            if b.kind == 'j': continue
            if b.part in ('A', 'B'):
                wd = b.br.word; t = b.lam if b.part == 'A' else b.br.size - b.lam
                pref = [0]
                for c in wd: pref.append(pref[-1] + c + 1)
                k = min(range(len(pref)), key=lambda i: abs(pref[i]-t))
                info[id(b)] = wd[:k] if b.part == 'A' else wd[k:]
            else: info[id(b)] = b.br.word
        n = 0; te = []; bn = {}; en = {}
        for b in order:
            if b.kind == 'j': bn[id(b)] = range(n, n+1); en[(id(b), 'j')] = n; n += 1; continue
            g = C.piece_graph(info[id(b)]); bn[id(b)] = range(n, n+g[0]); te += [(n+x, n+y) for x, y in g[1]]
            en[(id(b), 'first')] = n+g[3]; en[(id(b), 'last')] = n+g[4]; n += g[0]
        te += [(en[(id(x['b']), x['name'])], en[(id(y['b']), y['name'])]) for x, y in edges]
        adj = [[] for _ in range(n)]
        for x, y in te: adj[x].append(y); adj[y].append(x)
        colour = [-1]*n; colour[0] = 0; st = [0]; got = 1
        while st:
            v = st.pop()
            for y in adj[v]:
                if colour[y] < 0: colour[y] = 1-colour[v]; st.append(y); got += 1
        assert got == n and max(map(len, adj)) <= 3
        count = {k: (sum(1 for v in r_ if colour[v] == 0), sum(1 for v in r_ if colour[v] == 1)) for k, r_ in bn.items()}
        col = {k: colour[v] for k, v in en.items()}
        pl, idx, below = C.places(order, edges, count, col, noD=False)
        C.unused(order, edges, pl, count, col, C.ends_of(order, edges))
        if control == 'control':                    # move one free end by one place: must give a wrong labelling
            fr = next((id(d['b']), d['name']) for ed in edges for d in ed if d['type'] == 'free'); pl[fr] += 1
        final = [0]*n; ok = True
        for i, b in enumerate(order):
            r_ = bn[id(b)]
            if b.kind == 'j': local = [0]
            else:
                if not C.meets_D(b, pl, count, col): ok = False; break
                local = C.oracle(info[id(b)], pl[(id(b), 'first')], pl[(id(b), 'last')])
                if local is None: nolab += 1; ok = None; break
            for v, p in zip(r_, local): final[v] = below[i][colour[v]] + p
        if ok is None: continue
        if ok and C.is_alpha(n, te, colour, final):
            good += 1; big = max(big, n); s = sorted(k.size for k in ks); ratios.append(s[2]/s[0])
        else: bad += 1
        print('  tree', it, 'ok' if ok else 'WRONG', n, 'nodes, branches', sorted(k.size for k in ks), flush=True)
    print(f"real seed={seed} control={control}: {good} whole trees right (largest {big} nodes; largest/smallest branch up to "
          f"{max(ratios, default=0):.1f}), {bad} wrong, {none} with no place, {nolab} piece search failed")

if __name__ == '__main__':
    sys.setrecursionlimit(10000)
    a = sys.argv[1:]
    if a[0] == 'rough': rough(int(a[1]), int(a[2]))
    else: real(int(a[1]), int(a[2]), a[3] if len(a) > 3 else None)
