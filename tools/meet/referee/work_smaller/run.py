# Referee A's own run of src/alltrees/SMALLER.md as an algorithm (standard library only).
# Written without reading the writer's program.  usage: python3 run.py main G.. | controls | core
import random, sys, itertools
from collections import Counter

class G:
    def __init__(s, ds):
        s.ds = ds; s.el = list(itertools.product(*[range(d) for d in ds])); s.k = len(s.el); s.g = len(ds)
        s.ix = {e: i for i, e in enumerate(s.el)}
        s.add = [[s.ix[tuple((a+b) % d for a, b, d in zip(x, y, ds))] for y in s.el] for x in s.el]
        s.neg = [s.ix[tuple(-a % d for a, d in zip(x, ds))] for x in s.el]
        s.e = [s.ix[tuple(int(j == i) for j in range(s.g))] for i in range(s.g)]
    def sub(s, a, b): return s.add[a][s.neg[b]]
    def mul(s, n, a): return s.ix[tuple(n*c % d for c, d in zip(s.el[a], s.ds))]
    def sum(s, it):
        t = 0
        for a, n in Counter(it).items(): t = s.add[t][s.mul(n, a)]
        return t
    def wsum(s, cnt):
        t = 0
        for a, n in enumerate(cnt): t = s.add[t][s.mul(n, a)]
        return t

class Fail(Exception): pass

def hall(A, z):                       # y a permutation of A with y_i - z_i all different (M. Hall 1952, the chain)
    k = A.k; assert len(z) == k and A.sum(z) == 0
    c = [0]*k; y = list(range(k)); v = list(range(k)); r = k-1
    for t in range(k-1):
        cp = z[t]; cr = A.sub(A.add[c[t]][c[r]], cp); c[t] = cp; c[r] = cr
        freeY = [y[t], y[r]]; freeV = [v[t], v[r]]; y[t] = v[t] = y[r] = v[r] = None
        owner = {v[j]: j for j in range(k) if v[j] is not None}
        p = t; u, other = freeY
        for step in range(20*k*k):
            w = A.sub(u, c[p])
            if w in freeV:
                y[p], v[p] = u, w; y[r] = other; freeV.remove(w); v[r] = freeV[0]
                break
            j = owner[w]; yj = y[j]; y[p], v[p] = u, w; owner[w] = p; y[j] = v[j] = None
            p, u, other = j, other, yj
        else: raise Fail("hall chain")
        assert A.sub(y[r], v[r]) == c[r]
    assert c == list(z) and len(set(y)) == k and len(set(v)) == k and all(A.sub(y[i], v[i]) == z[i] for i in range(k))
    return y

def egz(A, items, z):                 # cut items (patterns z[item], total 0) into zero-sum blocks of k
    k = A.k; items = list(items); random.shuffle(items)
    if len(items) % k: raise Fail("not a multiple of k")
    if A.sum(z[i] for i in items): raise Fail("block sum not 0")
    out = []
    while len(items) > k:
        pool = items[-(2*k-1):]
        reach = [dict() for _ in range(k+1)]; reach[0][0] = None
        for n, it in enumerate(pool):
            for c in range(min(n, k-1), -1, -1):
                for t in list(reach[c]):
                    u = A.add[t][z[it]]
                    if u not in reach[c+1]: reach[c+1][u] = (n, t)
            if 0 in reach[k]: break
        c, t, pick = k, 0, []
        while c:
            n, t = reach[c][t]; pick.append(n); c -= 1
        out.append([pool[n] for n in pick])
        s = set(pick); items[-len(pool):] = [v for n, v in enumerate(pool) if n not in s]
    if items: out.append(items)
    return out

def swaplemma(A, y, l):               # reorder y so no y_i-l_i occurs more than beta+beta'+2 times
    if not y: return y
    K = max(Counter(y).values()) + max(Counter(l).values()) + 2
    D = len(y); d = [A.sub(a, b) for a, b in zip(y, l)]; c = Counter(d)
    while True:
        over = [v for v in c if c[v] > K]
        if not over: return y
        z0 = over[0]; i = random.choice([i for i in range(D) if d[i] == z0])
        full = {v for v in c if c[v] >= K-1}
        for t in range(100000):
            j = random.randrange(D)
            a, b = A.sub(y[j], l[i]), A.sub(y[i], l[j])
            if a not in full and b not in full and j != i: break
        else: raise Fail("swap lemma")
        c[d[i]] -= 1; c[d[j]] -= 1; y[i], y[j] = y[j], y[i]; d[i], d[j] = a, b; c[a] += 1; c[b] += 1

def colours(adj):
    col = [None]*len(adj); col[0] = 0; st = [0]
    while st:
        v = st.pop()
        for w in adj[v]:
            if col[w] is None: col[w] = 1-col[v]; st.append(w)
    return col

def solve(A, nvar, conds, tries=10**6):
    """conds: (coef list, const): const + sum coef_r x_r = 0.  random x, resampling one at a time."""
    k = A.k
    x = [random.randrange(k) for _ in range(nvar)]
    val = [A.add[c][A.sum(A.mul(co[r], x[r]) for r in range(nvar) if co[r])] for co, c in conds]
    nz = [[r for r in range(nvar) if any(A.mul(co[r], a) for a in range(k))] for co, c in conds]
    for t in range(tries):
        if not any(val): return x
        bad = random.choice([n for n, v in enumerate(val) if v])
        r = random.choice(nz[bad]) if nz[bad] else random.randrange(nvar)
        a = random.randrange(k)
        for n, (co, c) in enumerate(conds):
            val[n] = A.add[val[n]][A.mul(co[r], A.sub(a, x[r]))]
        x[r] = a
    raise Fail("conditions not met")

STATS = Counter()
def build(A, core, h, diff, brk=None):
    """core: adjacency of inner nodes; h[v]: leaves at v.  returns case; raises Fail."""
    k = A.k; g = A.g; i = len(core); n = i + sum(h); m = n-1
    col = colours(core); parent = [v for v in range(i) for _ in range(h[v])]
    assert all(len(core[v]) + h[v] >= 2 for v in range(i))
    L = len(parent); leaves = range(i, n)
    par = lambda u: parent[u-i]
    color = col + [1-col[par(u)] for u in leaves]
    if diff:
        Ns = [len(range(a, m+1, k)) for a in range(k)]
        Ms = [Ns[a] - (a == 0) for a in range(k)]
    else:
        Ns = [n//k + (a < n % k) for a in range(k)]
        Ms = [Ns[a] - (a == 0) for a in range(k)]
    assert A.wsum(Ns) == A.wsum(Ms) and sum(Ms) == m
    bearers = [v for v in range(i) if h[v]]; b = len(bearers)
    sign = 1 if diff else -1
    zs = (lambda a: a) if diff else (lambda a: A.neg[a])
    x = [None]*n; z = {}
    edges = [(v, w) for v in range(i) for w in core[v] if v < w] + [(par(u), u) for u in leaves]
    first = [None]*i; s = i
    for v in range(i): first[v] = s; s += h[v]
    case_a = b > i/20
    top = 0
    def ends(p, c):                      # (top end, bottom end)
        return (p, c) if color[p] == top else (c, p)
    if case_a:
        if diff:
            common = max((0, 1), key=lambda c: sum(col[v] == c for v in bearers)); top = 1-common
        J = [first[v] for v in bearers if not diff or col[v] != top]
        assert 2*len(J) >= b
        bottom = [u for u in leaves if diff and color[u] != top]
        E = random.sample(bottom, len(bottom) % k); E2 = []
        Es = set(E)
        freeb = [u for u in bottom if u not in Es]
        topl = [u for u in leaves if not diff or color[u] == top]
        var = list(range(i)) + E
    else:
        deg = [len(core[v]) for v in range(i)]
        X = {v for v in range(i) if h[v] or deg[v] >= 3}
        assert all(h[v] for v in range(i) if deg[v] <= 1)
        good = [v for v in range(i) if deg[v] == 2 and not h[v] and all(deg[w] == 2 and not h[w] for w in core[v])]
        assert len(X) <= 2*b and sum(deg[v] for v in X) <= 5*b and i-len(good) <= 7*b
        STATS["B-trees"] += 1
        w0 = random.choice(list(leaves)); top = color[w0]
        cand = [v for v in good if not diff or col[v] == top]; random.shuffle(cand)
        need = -(-i//11); used = set(); I = []
        for v in cand:
            nb = {v, *core[v]}
            if not nb & used:
                used |= nb; I.append(v)
                if len(I) == need: break
        if len(I) < need: raise Fail("greedy short")
        q = len(I)
        nj = -(-q//(4*g*k))*k
        cls = [j for j in range(1, g+1) for _ in range(nj)]; cls = [0]*(q-len(cls)) + cls
        assert 2*(q - g*nj) >= q and A.sum(A.e[j-1] for j in cls if j) == 0
        random.shuffle(cls); cls = dict(zip(I, cls))
        side = (lambda u: color[u]) if diff else (lambda u: top)
        tl = [u for u in leaves if side(u) == top]; bl = [u for u in leaves if side(u) != top]
        ne = len(tl) % (2*k) or 2*k
        E = [w0] + random.sample([u for u in tl if u != w0], ne-1)
        E2 = random.sample(bl, len(bl) % (2*k))
        Es = set(E) | set(E2)
        topl = [u for u in tl if u not in Es]; freeb = [u for u in bl if u not in Es]
        assert len(topl) % (2*k) == 0 and len(freeb) % (2*k) == 0
        second = {core[u][1]: (core[u][0], cls[u]) for u in I}
        Is = set(I)
        var = [v for v in range(i) if v not in Is and v not in second] + E + E2
    pos = {r: t for t, r in enumerate(var)}; nvar = len(var)
    base = {r: (pos[r], 0) for r in var}
    if not case_a:
        for v2, (v1, j) in second.items():
            base[v2] = (pos[v1], zs(A.e[j-1]) if j else 0)     # z(v2) = z(v1) + e_j
    nblocks = (len(freeb) + len(topl) if not case_a else len(freeb))//k
    core_edges = [(p, c) for p, c in edges if p in base and c in base]
    def number(xv):
        for r, (t, off) in base.items(): x[r] = A.add[xv[t]][off]
        N = [a - nblocks for a in Ns]; M = [a - nblocks for a in Ms]
        for r in base: N[x[r]] -= 1
        for p, c in core_edges:
            if diff:
                t_, b_ = ends(p, c); M[A.sub(x[t_], x[b_])] -= 1
            else: M[A.add[x[p]][x[c]]] -= 1
        return N, M
    def pat(lst):
        co = [0]*nvar
        for u in lst: co[base[par(u)][0]] += sign
        return co, A.sum(zs(base[par(u)][1]) for u in lst)
    # coefficients of the sum condition, computed from the structure and checked against direct evaluation
    co = [0]*nvar
    for r, (t, off) in base.items(): co[t] += 1 if case_a else 2      # -sigma(N) resp. -2 sigma(N)
    for p, c in core_edges:                                          # +sigma(M)
        if diff:
            t_, b_ = ends(p, c); co[base[t_][0]] -= 1; co[base[b_][0]] += 1
        else: co[base[p][0]] -= 1; co[base[c][0]] -= 1
    if case_a:
        def F(xv):                        # sum z(top leaves) - sigma N + sigma M
            N, M = number(xv)
            return A.add[A.sub(A.sum(zs(x[par(u)]) for u in topl), A.wsum(N))][A.wsum(M)]
        for u in topl: co[base[par(u)][0]] += sign
    else:
        def F(xv):
            N, M = number(xv)
            Sz = A.sum(zs(x[core[u][0]]) for u in I)
            return A.add[A.sub(A.mul(2, Sz), A.mul(2, A.wsum(N)))][A.wsum(M)]
        for u in I: co[base[core[u][0]][0]] += 2*sign
    c0 = F([0]*nvar)
    for trial in range(3):
        t = [random.randrange(k) for _ in range(nvar)]
        assert F(t) == A.add[c0][A.sum(A.mul(co[r], t[r]) for r in range(nvar))]
    c_top, c_bot = (pat(topl) if not case_a else None), pat(freeb)
    if not case_a:
        for yv in range(k):                    # the claimed solution: zero everywhere but w0
            t = [0]*nvar; t[pos[w0]] = yv
            assert F(t) == A.add[c0][yv], "w0: coefficient in 2 sigma N - sigma M is not -1"
        t = [0]*nvar; t[pos[w0]] = A.neg[c0]
        number(t)
        assert F(t) == 0 and A.sum(zs(x[par(u)]) for u in topl) == 0 and A.sum(zs(x[par(u)]) for u in freeb) == 0
        conds = [c_top, c_bot, (co, c0)]
    else:
        conds = [c_bot, (co, c0)]
    if brk in ("noC1", "noC2"):
        xv = solve(A, nvar, conds[:-1] if brk == "noC2" else conds[-1:])
    else: xv = solve(A, nvar, conds)
    N, M = number(xv)
    if brk != "noC2": assert F(xv) == 0
    for u in list(topl) + list(freeb): z[u] = zs(x[par(u)])
    def place(u, y): assert x[u] is None; x[u] = y
    cache = {}
    def hallblocks(lst):
        for blk in egz(A, lst, z):
            blk = sorted(blk, key=lambda u: z[u]); key = tuple(z[u] for u in blk)
            if key not in cache: cache[key] = hall(A, list(key))
            for u, y in zip(blk, cache[key]): place(u, y)
    hallblocks(freeb)
    if case_a:
        ss = min(min(N), min(M))
        if ss < 0: raise Fail("negative count")
        a = [y for y in range(k) for _ in range(N[y]-ss)]
        bb = [l for l in range(k) for _ in range(M[l]-ss)]
        assert len(a) == len(bb) == len(topl)-k*ss
        random.shuffle(a); random.shuffle(bb)
        a = swaplemma(A, a, bb)
        pool = [[] for _ in range(k)]
        for u in J: pool[z[u]].append(u)
        for y, l in zip(a, bb):
            zz = A.sub(y, l)
            if not pool[zz]: raise Fail("supply")
            place(pool[zz].pop(), y)
        hallblocks([u for u in topl if x[u] is None])
    else:
        ss = min(min(N), min(c//2 for c in M)) - 6*g
        if ss < 0: raise Fail("negative s")
        a = [N[y]-ss for y in range(k)]; bc = [M[l]-2*ss for l in range(k)]
        D = sum(a); assert sum(a) == q-k*ss and sum(bc) == 2*D and D >= 6*g*k and min(bc) >= 12*g
        pairs = []
        def take(t, typ):
            for v in (t, A.sub(t, A.e[typ-1])): bc[v] -= 1
            pairs.append((typ, t))
        first_nz = lambda v: next(j for j, c in enumerate(A.el[v]) if c)
        for v in sorted(range(1, k), key=lambda v: (first_nz(v), -A.el[v][first_nz(v)])):   # leaves of the tree first
            if bc[v] % 2: take(v, first_nz(v)+1)
        assert all(c % 2 == 0 for c in bc), "J step"
        tcount = lambda j: sum(p[0] == j for p in pairs)
        nc = Counter(cls.values()); full = {}
        for j in range(1, g+1):
            d = A.ds[j-1]; ej = A.e[j-1]
            if k % 2 == 0 and d % 2 and (tcount(j)-nc[j]) % 2 and brk != "noparity":
                for t in range(d): take(A.mul(t, ej), j)
            if d % 2 == 0:
                full[j] = len(pairs)
                for t in range(d): take(A.mul(t, ej), j)
        for j in range(1, g+1):
            ej = A.e[j-1]
            r = next((r for r in range(1, k+1) if (tcount(j)+2*r-nc[j]) % k == 0), None)
            if r is None:
                if brk: raise Fail("parity: no r")
                raise AssertionError("no r")
            for av in random.sample(range(k), r):
                take(A.add[av][ej], j); take(A.add[av][ej], j)
            assert 2 <= tcount(j) <= 5*k and tcount(j) <= nc[j]
        assert min(bc) >= 0
        for l in range(k):
            for _ in range(bc[l]//2): pairs.append((0, l))
        Zof = lambda: A.sub(A.wsum(a), A.sum(t for _, t in pairs))
        Sz = A.sum(zs(x[core[u][0]]) for u in I)
        for j in full:
            d = A.ds[j-1]; coord = A.el[A.sub(Zof(), Sz)][j-1]
            if coord and brk != "notrade":
                if coord != d//2:
                    if brk: raise Fail("Z-sum coordinate")
                    raise AssertionError("coordinate not d/2")
                new = [t for t in range(1, d, 2) for _ in range(2)]
                for n_, t in enumerate(new): pairs[full[j]+n_] = (j, A.mul(t, A.e[j-1]))
                STATS["trade"] += 1
        if not brk: assert Zof() == Sz
        assert len(pairs) == D
        cnt = Counter()
        for typ, t in pairs:
            cnt[t] += 1; cnt[A.sub(t, A.e[typ-1]) if typ else t] += 1
        assert [cnt[l] for l in range(k)] == [M[l]-2*ss for l in range(k)], "values used"
        zI = {u: zs(x[core[u][0]]) for u in I}
        pool = {(j, zz): [] for j in range(g+1) for zz in range(k)}
        for u in I: pool[cls[u], zI[u]].append(u)
        rest = a[:]; num = [None]*D
        byt = {j: [n_ for n_, p in enumerate(pairs) if p[0] == j] for j in range(g+1)}
        for j in range(1, g+1):
            use = Counter(); ys = []
            for _ in byt[j][:-1]:
                y = random.choice([y for y in range(k) if use[y] < 5 and rest[y] > 0]); use[y] += 1; rest[y] -= 1; ys.append(y)
            tops = [pairs[n_][1] for n_ in byt[j]]
            y = A.sub(A.add[A.sum(zI[u] for u in I if cls[u] == j)][A.sum(tops)], A.sum(ys))
            if rest[y] <= 0: raise Fail("last y")
            rest[y] -= 1; ys.append(y)
            ys = swaplemma(A, ys, tops)
            for n_, y in zip(byt[j], ys): num[n_] = y
        ys = [y for y in range(k) for _ in range(rest[y])]; random.shuffle(ys)
        ys = swaplemma(A, ys, [pairs[n_][1] for n_ in byt[0]])
        for n_, y in zip(byt[0], ys): num[n_] = y
        for (typ, t), y in zip(pairs, num):
            zz = A.sub(y, t)
            if not pool[typ, zz]: raise Fail("supply")
            u = pool[typ, zz].pop(); place(u, y); z[u] = zz
        for u in I: z[u] = zI[u]
        for c_ in range(g+1): hallblocks([u for u in I if cls[u] == c_ and x[u] is None])
        hallblocks(topl)
    assert all(v is not None for v in x)
    NC = Counter(x); MC = Counter()
    for p, c in edges:
        if diff:
            t_, b_ = ends(p, c); MC[A.sub(x[t_], x[b_])] += 1
        else: MC[A.add[x[p]][x[c]]] += 1
    if [NC[a] for a in range(k)] != Ns or [MC[a] for a in range(k)] != Ms: raise Fail("recount wrong")
    return "A" if case_a else "B"

# ---------- trees ----------
def path(i): return [[w for w in (v-1, v+1) if 0 <= w < i] for v in range(i)]
def fromparents(P):
    adj = [[] for _ in range(len(P)+1)]
    for c, p in enumerate(P, 1): adj[c].append(p); adj[p].append(c)
    return adj
def star(i): return fromparents([0]*(i-1))
def spider(i, legs): return fromparents([0 if c <= legs else c-legs for c in range(1, i)])
def rnd(i): return fromparents([random.randrange(c) for c in range(1, i)])
def comb(i):
    s = i//2
    return fromparents([c-1 if c < s else c-s for c in range(1, i)])
def bunch(core, k, pick, style):
    i = len(core); h = [0]*i
    bs = sorted(set(pick) | {v for v in range(i) if len(core[v]) <= 1})
    for n_, v in enumerate(bs):
        h[v] = {"one": 1, "k-1": max(1, k-1), "mixed": 1 + n_ % max(1, k-1), "2k": 2*k}.get(style, 1)
    if style == "giant": h[bs[-1]] += 7*i + 3
    return h
def families(k, i):
    every = range(i)
    for nm, core, pick in (("path", path(i), every), ("star", star(i), []), ("random", rnd(i), random.sample(every, i//3)),
                           ("comb", comb(i), []), ("spider", spider(i, i//8), [])):
        yield "A-"+nm, core, pick
    b = i//20
    yield "A-just", path(i), [round(t*(i-1)/b) for t in range(b+1)]
    yield "B-ends", path(i), []
    yield "B-edge", path(i), [round(t*(i-1)/(b-1)) for t in range(b)]
    yield "B-cluster", path(i), list(range(b-2))
    yield "B-spider", spider(i, b-1), [0]
    yield "B-random", path(i), random.sample(range(i), b//2)

GROUPS = [(2,), (3,), (4,), (2,2), (5,), (6,), (2,3), (8,), (2,4), (2,2,2), (3,3), (4,4), (7,)]
def run(groups, per_k, brk=None, only=None, verbose=False, styles=("one", "k-1", "mixed", "giant", "2k")):
    tot = Counter(); fails = Counter()
    for ds in groups:
        A = G(ds); i = per_k*A.k
        for diff in ([False, True] if len(ds) == 1 else [False]):
            for n_, (nm, core, pick) in enumerate(families(A.k, i)):
                if only and nm[0] != only: continue
                style = styles[(n_ + A.k + diff) % len(styles)]
                h = bunch(core, A.k, pick, style)
                err = None
                for attempt in range(1 if brk else 3):
                    try: tag = build(A, core, h, diff, brk); err = None; break
                    except Fail as e: err = str(e); STATS["retry " + err] += 1
                tot[nm[0]] += 1
                if err:
                    fails[nm[0], err] += 1
                    if verbose: print("  fail", ds, "diff" if diff else "sum", nm, style, err, flush=True)
                else: assert tag == nm[0], (tag, nm)
    return tot, fails

if __name__ == "__main__":
    random.seed(1); mode = sys.argv[1]
    if mode == "main":
        per = int(sys.argv[2]); groups = [GROUPS[int(a)] for a in sys.argv[3:]]
        tot, fails = run(groups, per, verbose=True)
        print(groups, "trees", dict(tot), "fails", dict(fails), dict(STATS))
    if mode == "controls":
        for brk, groups, only in (("noC1", [(3,), (5,)], None), ("noC2", [(3,), (4,), (2,2)], None),
                                  ("noparity", [(2,3)], "B"), ("notrade", [(2,2), (4,), (2,4)], "B")):
            tot, fails = run(groups, 1500, brk=brk, only=only)
            print(brk, "trees", sum(tot.values()), "failed", sum(fails.values()), dict(fails), flush=True)
