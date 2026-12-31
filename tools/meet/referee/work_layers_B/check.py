"""Reader B's check of notes/proofs/layers_B_31dec.md.  python3 check.py small|random > <name>.out; seven 0|1|2 > seven<j>.out
Written from that page's text (layers.py was read earlier, not imported).  Every numbered statement of the proof is asserted."""
import sys, random, itertools
from fractions import Fraction as F
from bisect import bisect_left

def plan(par, classes, role, parent_of, control=None):
    """par[0]=None, par[v]<v. classes: list of node lists (increasing). role[o] in 'RPQ' (regular, path, remaining). Returns dict of facts."""
    n = len(par); cl = [0]*n
    for o, m in enumerate(classes):
        for v in m: cl[v] = o
    kids = [[] for _ in par]
    for v in range(1, n): kids[par[v]].append(v)
    T = len(classes); low = [None]*T; high = [None]*T; odd = [None]*T; mus = [0]*T
    order = [o for o in range(T) if role[o] != 'R']
    done = set(order)
    while len(done) < T:
        add = [o for o in range(T) if o not in done and parent_of[o] in done]
        assert add, "circle"; order += add; done |= set(add)
    for o in order:
        vs = classes[o]; q = len(vs)
        if role[o] != 'R':
            k = q//2; low[o] = vs[0:2*k:2]; high[o] = vs[1:2*k:2]; odd[o] = vs[-1] if q % 2 else None; continue
        p = parent_of[o]; m = len(kids[classes[p][0]]) and sum(cl[c] == o for c in kids[classes[p][0]])
        Np = len(low[p]); wp = odd[p]; eps = 0 if wp is None else 1
        N = q//2; mu = m//2 if eps else 0; mus[o] = mu
        assert q == m*(2*Np+eps) and N == m*Np+mu and (q % 2 == 1) == bool(eps and m % 2)      # the numbers fit
        pool = {x: [c for c in kids[x] if cl[c] == o] for x in classes[p]}
        out = {}
        for side, parents in (('h', low[p]), ('l', high[p])):
            lst = []; r = 0
            for i in range(1, N+1):
                if mu and i*mu//N > (i-1)*mu//N: x = wp
                else: x = parents[r//m]; r += 1
                lst.append(pool[x].pop())
            assert r == m*Np
            out[side] = lst
        left = [c for x in pool for c in pool[x]]; assert len(left) == q % 2
        low[o], high[o], odd[o] = out['l'], out['h'], (left[0] if left else None)
    W = [odd[o] for o in range(T) if odd[o] is not None]; u = len(W); n1 = n-u
    C = sum(1 for o in range(T) if low[o])
    ideal = {}; side = {}; items = []
    for o in range(T):
        N = len(low[o])
        for i in range(N):
            a, b = low[o][i], high[o][i]; ideal[a] = F(i*n1, N); ideal[b] = F((i+1)*n1, N); side[a] = 'l'; side[b] = 'h'
    if control:                                   # spoil the timetable: ideal times shuffled inside each side
        for s in 'lh':
            vs = [v for v in ideal if side[v] == s]; ts = [ideal[v] for v in vs]; control.shuffle(ts); ideal.update(zip(vs, ts))
    items = sorted(ideal, key=lambda v: (ideal[v], side[v] == 'l'))   # ties: high before low
    lab = [None]*n; tag = [None]*n
    for i, w in enumerate(W): lab[w] = i; tag[w] = i
    p, q = u, 0
    for v in items:
        tag[v] = p+q
        if side[v] == 'l': lab[v] = p; p += 1
        else: lab[v] = n-1-q; q += 1
    assert sorted(lab) == list(range(n))
    return dict(n=n, u=u, n1=n1, C=C, lab=lab, tag=tag, ideal=ideal, side=side, low=low, high=high, odd=odd, mus=mus, cl=cl)

def count(sorted_list, x): return bisect_left(sorted_list, x)       # how many are < x

def check(par, classes, role, parent_of, full=True, control=None):
    f = plan(par, classes, role, parent_of, control); n, u, n1, C = f['n'], f['u'], f['n1'], f['C']
    lab, tag, ideal, side = f['lab'], f['tag'], f['ideal'], f['side']; T = len(classes)
    slot = [None]+[n-1-abs(lab[v]-lab[par[v]]) for v in range(1, n)]
    c = sorted(n-1-s for s in slot[1:]); e = max((abs(x-k) for k, x in enumerate(c, 1)), default=0)
    R = role.count('R'); P = role.count('P'); B = sum(1 for v in range(1, n) if role[f['cl'][v]] == 'Q')
    sharp = 2*u+2*C+8*R+B+2*P+2; bound = 12*T+B-4
    if control: return e, bound
    assert e <= sharp <= bound, (e, sharp, bound)
    W = {w for w in f['odd'] if w is not None}
    ws = W; up = 0                                               # edges given up
    given = set(v for v in range(1, n) if v in ws or role[f['cl'][v]] == 'Q')
    G = set()
    for o in range(T):
        if role[o] == 'P':
            vs = classes[o]
            if par[vs[0]] is not None: given.add(vs[0])
            G |= {v for v in vs[1:] if v not in ws}
    given -= G
    assert len(given) <= u+B+P
    ev = [0]*(n+2)
    for v in G:
        a, b = tag[par[v]], tag[v]; assert a < b and side[v] != side[par[v]]; ev[a+1] += 1; ev[b+1] -= 1
    openmax = max(itertools.accumulate(ev), default=0); assert openmax <= P
    rest = [v for v in range(1, n) if v not in given and v not in G]
    assert all(role[f['cl'][v]] == 'R' for v in rest)
    S = sorted(slot[v] for v in rest); Tg = sorted(tag[v] for v in rest)
    diff = max((abs(count(S, x)-count(Tg, x)) for x in range(n+1)), default=0)
    assert diff <= u+2*C+1+8*R, (diff, u, C, R)
    assert e <= 1+openmax+len(given)+diff                         # counting lemma
    # (1)
    for v, y in ideal.items():
        if side[v] == 'l': assert 0 <= lab[v]-u-y/2 <= C
        else: assert -C <= (n-1-lab[v])-y/2 <= 0
        assert -C <= tag[v]-u-y <= C
    # ideal slots and tags of the rest
    Is = {}; It = {}
    for v in rest:
        o = f['cl'][v]; x = par[v]; y = ideal[v]
        if x in ws:
            Is[v] = y/2 if side[v] == 'h' else n1-y/2
            assert -C-1 <= slot[v]-Is[v] <= u
        else:
            assert side[x] != side[v]; Is[v] = (ideal[x]+y)/2
            assert -C <= slot[v]-u-Is[v] <= C
        It[v] = y
    # (2), (3) class by class
    D = F(0)
    for o in range(T):
        if role[o] != 'R': continue
        p = f['mus'][o]; mine = [v for v in rest if f['cl'][v] == o]
        Np = len(f['low'][classes and f['cl'][par[classes[o][0]]]]); m = sum(f['cl'][k] == o for k in range(1, n) if par[k] == par[classes[o][0]])
        for group, num, lo_s, hi_s, lo_t, hi_t in ((False, m*Np, -1, 2, -2, 3), (True, f['mus'][o], -2, 1, -3, 1)):
            vs = [v for v in mine if (par[v] in ws) == group]
            assert len(vs) == 2*num
            if not num: continue
            dens = F(2*num, n1); D += dens
            if not full: continue
            a = sorted(Is[v] for v in vs); b = sorted(It[v] for v in vs)
            pts = set(a) | set(b) | {F(0), F(n1), F(n1, 2)}
            for z in pts:
                for x in (z, z+F(1, 10**9)):
                    if not 0 <= x <= n1: continue
                    assert lo_s <= count(a, x)-dens*x <= hi_s, ("slots", group, x, count(a, x)-dens*x)
                    assert lo_t <= count(b, x)-dens*x <= hi_t, ("tags", group, x, count(b, x)-dens*x)
    assert D <= 1
    return e, T

def Bof(par, classes, role): return sum(role[o] == 'Q' for o, m in enumerate(classes) for v in m if v)

def roles_of(par, classes):
    """every way to call the classes regular / path / remaining that the theorem allows"""
    n = len(par); cl = [0]*n
    for o, m in enumerate(classes):
        for v in m: cl[v] = o
    opts = []; po = []
    for o, vs in enumerate(classes):
        r = ['Q']; p = None
        if all(par[b] == a for a, b in zip(vs, vs[1:])): r.append('P')
        if 0 not in vs:
            ps = {cl[par[v]] for v in vs}
            if len(ps) == 1:
                p = ps.pop()
                if p != o and len({sum(par[v] == x for v in vs) for x in classes[p]}) == 1: r.append('R')
        opts.append(r); po.append(p)
    for role in itertools.product(*opts):
        ok = True
        for o in range(len(classes)):
            seen = set(); x = o
            while role[x] == 'R':
                if x in seen: ok = False; break
                seen.add(x); x = po[x]
            if not ok: break
        if ok: yield list(role), po

def partitions(n):
    def rec(i, blocks):
        if i == n: yield [list(b) for b in blocks]; return
        for b in blocks: b.append(i); yield from rec(i+1, blocks); b.pop()
        blocks.append([i]); yield from rec(i+1, blocks); blocks.pop()
    yield from rec(0, [])

def random_case(rng, maxm, limit):
    par = [None]; classes = [[0]]; role = [rng.choice('PQ')]; po = [None]
    for o in range(1, rng.randrange(1, 9)):
        k = rng.choice('RRRRPQ'); new = []
        def node(x): par.append(x); new.append(len(par)-1)
        if k == 'R':
            p = rng.randrange(o); m = rng.randrange(1, maxm+1)
            if len(classes[p])*m > limit: m = 1
            for x in classes[p]:
                for _ in range(m): node(x)
            po.append(p)
        else:
            x = rng.randrange(len(par))
            for _ in range(rng.choice((1, 2, 3, 4, 5, 8, 9, limit//8+1))):
                node(x if k == 'P' else rng.randrange(len(par)))
                if k == 'P': x = new[-1]
            po.append(None)
        classes.append(new); role.append(k)
    return par, classes, role, po

if __name__ == "__main__":
    what = sys.argv[1]
    for n in {'small': range(1, 7), 'seven': [7], 'random': []}[what]:
        cnt = w = 0; parts = list(partitions(n))
        tails = list(itertools.product(*[range(i) for i in range(1, n)]))
        if what == 'seven': j = int(sys.argv[2]); tails = tails[j::3]
        for tail in tails:
            par = [None, *tail]
            for cs in parts:
                for role, po in roles_of(par, cs):
                    e, _ = check(par, cs, role, po); cnt += 1; w = max(w, e)
        print(f"n={n}: {len(tails)} parent lists, every partition, every allowed naming of the classes: {cnt} cases, all hold, largest error {w}", flush=True)
    if what != 'random': sys.exit()
    rng = random.Random(11)
    for trials, maxm, limit, full in ((20000, 4, 40, True), (20000, 9, 300, True), (1500, 13, 3000, False)):
        w = 0; wd = None
        for _ in range(trials):
            case = random_case(rng, maxm, limit); e, T = check(*case, full=full); g = Bof(*case[:3])
            if (e-g)/T > w: w, wd = (e-g)/T, (e, g, T)
        print(f"{trials} random class trees (m<={maxm}, class size about <={limit}): all hold, worst (error-B)/classes {w:.2f} (error, B, classes) {wd}", flush=True)
    # T_b and the root class case
    for b in (10, 31):
        par = [None]+list(range(b-1)); classes = [list(range(b))]
        for o in (1, 2):
            new = []
            for x in classes[-1]:
                for _ in range(b): par.append(x); new.append(len(par)-1)
            classes.append(new)
        e, _ = check(par, classes, ['P', 'R', 'R'], [None, 0, 1], full=False)
        print(f"T_{b}: n={len(par)} error {e}, sharp bound 32 or less")
        e, bnd = check(par, classes, ['P', 'R', 'R'], [None, 0, 1], control=random.Random(1))
        print(f"   control, ideal times shuffled: error {e} against bound {bnd}")
