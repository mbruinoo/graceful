"""Own check of paper/cordial/section4_gadget.md.  python3 s4.py finish | trees | controls
finish: steps 3-4 alone, at the section's thresholds (12 gadgets per pattern, K = 3.5D+196 singles per pattern,
        counts as far off flat as allowed).  trees: the whole section on whole trees, recounted from the tree.
Nothing is imported from paper/cordial/check."""
import random, sys, itertools
from collections import Counter

class G:
    def __init__(s, mods):
        s.els = list(itertools.product(*[range(m) for m in mods])); s.k = k = len(s.els)
        ix = {e: i for i, e in enumerate(s.els)}
        s.add = [[ix[tuple((a+b) % m for a, b, m in zip(x, y, mods))] for y in s.els] for x in s.els]
        s.neg = [ix[tuple(-a % m for a, m in zip(x, mods))] for x in s.els]
        s.sub = [[s.add[x][s.neg[y]] for y in range(k)] for x in range(k)]
    def mul(s, c, x):
        r = 0
        for _ in range(c % (s.k)): r = s.add[r][x]      # order of x divides k
        return r
    def total(s, counts):                               # sum of counts[x] * x
        r = 0
        for x, c in enumerate(counts): r = s.add[r][s.mul(c, x)]
        return r
    def sum(s, xs):
        r = 0
        for x in xs: r = s.add[r][x]
        return r
    def hall(s, z):
        """y, a permutation of the group with y[i]-z[i] a permutation too (the chain of the appendix)."""
        k, add, sub = s.k, s.add, s.sub
        assert len(z) == k and s.sum(z) == 0
        y = list(range(k)); w = list(range(k)); cur = [0]*k
        r = k-1
        for p in range(k-1):
            c = z[p]; zr = sub[add[cur[p]][cur[r]]][c]
            U0, U1 = y[p], y[r]; V = {w[p], w[r]}
            y[p] = y[r] = w[p] = w[r] = None
            holder = {w[i]: i for i in range(k) if w[i] is not None}
            i, u, nxt, t = p, U0, U1, c
            for _ in range(k+1):
                b = sub[u][t]
                if b in V:
                    y[i], w[i] = u, b; V.remove(b); y[r], w[r] = nxt, V.pop(); break
                j = holder[b]; assert j != r
                released = y[j]; y[j] = w[j] = None
                y[i], w[i] = u, b; holder[b] = i
                i, u, nxt, t = j, nxt, released, cur[j]
            else: raise AssertionError("chain")
            cur[p] = c; cur[r] = zr
        assert cur == list(z) and sorted(y) == sorted(w) == list(range(k))
        assert all(sub[y[i]][w[i]] == z[i] for i in range(k))
        return y
    def blocks(s, pats):
        """cut a list (multiplicity divisible by k, sum 0) into blocks of k with sum 0, as index lists."""
        k = s.k
        pool = [[] for _ in range(k)]
        for i, z in enumerate(pats): pool[z].append(i)
        assert len(pats) % k == 0 and s.sum(pats) == 0
        out = []; left = len(pats)
        while left:
            full = next((z for z in range(k) if len(pool[z]) >= k), None)
            if full is not None: take = {full: k}
            elif left == k: take = {z: len(pool[z]) for z in range(k) if pool[z]}
            else:
                best = {(0, 0): ()}
                for z in range(k):
                    for (n, t), got in list(best.items()):
                        u = t
                        for m in range(1, min(len(pool[z]), k-n)+1):
                            u = s.add[u][z]
                            best.setdefault((n+m, u), got + ((z, m),))
                take = dict(best[(k, 0)])
            out.append([pool[z].pop() for z, m in take.items() for _ in range(m)]); left -= k
        return out

class Short(Exception): pass

def finish(g, diff, A, B, singles, gadgets, label, rng, ctl=""):
    """singles: [(node, z)], gadgets: [(u1, c, u2, z)].  Writes labels of the free nodes (and of c) into label."""
    k, add, sub, neg = g.k, g.add, g.sub, g.neg
    by = [[] for _ in range(k)]
    for gd in gadgets: by[gd[3]].append(gd)
    role = [Counter() for _ in range(4)]
    used = set(); A0, B0 = A[:], B[:]
    def use(h, l1, l2, careful):
        for z in rng.sample(range(k), k):
            new = add[z][h]; y1, y2 = add[z][l1], add[z][l2]
            if by[z] and (not careful or all(role[j][a] < 9 for j, a in enumerate((y1, y2, z, new)))): break
        else: raise Short("gadget")
        if careful:
            for j, a in enumerate((y1, y2, z, new)): role[j][a] += 1
        u1, c, u2, _ = by[z].pop()
        old = z if diff else neg[z]; nx = new if diff else neg[new]
        A[old] += 1; A[nx] -= 1
        label[c] = nx; label[u1] = y1; label[u2] = y2; A[y1] -= 1; A[y2] -= 1; used.update((u1, u2))
        for l in (l1, sub[l1][h], l2, sub[l2][h]): B[l] -= 1
    O = [l for l in range(k) if B[l] & 1]
    assert len(O) % 2 == 0
    rng.shuffle(O)
    F = [l for l in range(k) if l not in O] + O[:len(O)//2]*2
    rng.shuffle(F)
    s0 = sub[g.sum(F)][g.sum(range(k))]
    d = [sub[F[i]][i] for i in range(k)]; d[0] = sub[d[0]][s0]
    p = g.hall(d)
    e = next(e for e in range(k) if add[e][e] == s0)
    for i in range(k): use(neg[d[i]], sub[p[i]][d[i]], i, True)
    use(e, F[0], sub[F[0]][e], False)
    if ctl != "no-minus-e": use(neg[e], 0, 0, False)
    assert all(b % 2 == 0 for b in B), "odd length left"
    assert max(abs(a-b) for a, b in zip(A0, A)) <= 60 and max(abs(a-b) for a, b in zip(B0, B)) <= 20
    Bh = [b//2 for b in B]
    rest = [(u, z) for u, z in singles] + [(u, gd[3]) for gd in gadgets for u in (gd[0], gd[2]) if u not in used]
    tau = sub[sub[g.total(A)][g.sum(z for _, z in rest)]][g.total(Bh)]
    assert add[tau][tau] == 0
    if ctl != "no-last":
        use(tau, 0, neg[tau], False)
        Bh = [b//2 for b in B]
    rest = [(u, z) for u, z in singles] + [(u, gd[3]) for gd in gadgets for u in (gd[0], gd[2]) if u not in used]
    assert g.sub[g.sub[g.total(A)][g.sum(z for _, z in rest)]][g.total(Bh)] == 0, "tau"
    assert sum(A) == len(rest) == sum(Bh)
    s = min(min(A), min(Bh))
    if s < 0: raise Short("negative")
    ys = [y for y in range(k) for _ in range(A[y]-s)]; ls = [l for l in range(k) for _ in range(Bh[l]-s)]
    rng.shuffle(ys); rng.shuffle(ls); n = len(ys)
    if n:
        K = max(Counter(ys).values()) + max(Counter(ls).values()) + 2
        uses = Counter(sub[y][l] for y, l in zip(ys, ls))
        for i in range(n):                              # swap lemma
            z0 = sub[ys[i]][ls[i]]
            if uses[z0] <= K: continue
            for j in rng.sample(range(n), n):
                a, b = sub[ys[j]][ls[i]], sub[ys[i]][ls[j]]
                if uses[a] <= K-2 and uses[b] <= K-2: break
            else: raise AssertionError("swap")
            uses[z0] -= 1; uses[sub[ys[j]][ls[j]]] -= 1; uses[a] += 1; uses[b] += 1
            ys[i], ys[j] = ys[j], ys[i]
        assert max(uses.values()) <= K
    pool = [[] for _ in range(k)]
    for u, z in singles: pool[z].append(u)
    taken = set()
    for y, l in zip(ys, ls):
        z = sub[y][l]
        if not pool[z]: raise Short("supply")
        u = pool[z].pop(); label[u] = y; taken.add(u)
    rest = [(u, z) for u, z in rest if u not in taken]
    for bl in g.blocks([z for _, z in rest]):
        for i, y in zip(bl, g.hall([rest[i][1] for i in bl])): label[rest[i][0]] = y

# ---------- steps 3-4 alone, at the thresholds ----------
def test_finish(g, diff, D, trials, rng, ctl=""):
    k, add, sub, neg = g.k, g.add, g.sub, g.neg
    K = (7*D + 392 + 1)//2
    per = K; NG = 12
    singles = [(("s", z, i), z) for z in range(k) for i in range(per)]
    gadgets = [((("g", z, i, 1)), ("g", z, i, 0), ("g", z, i, 2), z) for z in range(k) for i in range(NG)]
    q = len(singles) + 2*len(gadgets)
    fails = Counter()
    for t in range(trials):
        def counts(total):
            base = total//k
            dev = [rng.choice((-D, D)) if t % 2 == 0 else rng.randint(-D, D) for _ in range(k)]
            v = [base+d for d in dev]; excess = sum(v) - total
            while excess:
                i = rng.randrange(k); st = 1 if excess > 0 else -1
                st *= min(abs(excess), abs(v[i] - (base - st*D)))
                v[i] -= st; excess -= st
            return v
        A = counts(q)
        while True:                                     # B with total 2q, then repair (Phi)
            B = counts(2*q)
            want = g.mul(2, sub[g.total(A)][g.sum([z for _, z in singles] + [gd[3] for gd in gadgets for _ in (0, 1)])])
            diffv = sub[want][g.total(B)]
            if diffv:
                a = rng.randrange(k); b = add[a][diffv]; B[a] -= 1; B[b] += 1
            if g.total(B) == want and max(abs(x - 2*q//k) for x in B) <= D+1: break
        A0, B0 = A[:], B[:]; label = {}
        try: finish(g, diff, A, B, singles, gadgets, label, rng, ctl)
        except (Short, AssertionError) as e:
            fails[str(e) or "assert"] += 1; continue
        nodes, vals = Counter(), Counter()
        def pat_node(z): return z if diff else neg[z]
        for u, z in singles:
            nodes[label[u]] += 1; vals[sub[label[u]][z]] += 2
        for u1, c, u2, z in gadgets:
            x = label.get(c, pat_node(z)); zc = x if diff else neg[x]
            if c in label: nodes[x] += 1; nodes[pat_node(z)] -= 1
            for u in (u1, u2):
                nodes[label[u]] += 1; vals[sub[label[u]][z]] += 1; vals[sub[label[u]][zc]] += 1
        assert all(nodes[y] == A0[y] for y in range(k)), "nodes"
        assert all(vals[l] == B0[l] for l in range(k)), "values"
    return fails

# ---------- the whole section on whole trees ----------
def make_core(shape, i, rng):
    adj = [[] for _ in range(i)]
    def link(a, b): adj[a].append(b); adj[b].append(a)
    if shape == "path":
        for v in range(1, i): link(v, v-1)
    elif shape == "spider":
        legs = 60; L = (i-1)//legs
        for v in range(1, i): link(v, 0 if (v-1) % L == 0 else v-1)
    else:                                    # a random tree on 80 nodes, each edge made into a long path
        hubs = 80; step = (i-hubs)//(hubs-1); nxt = hubs
        for h in range(1, hubs):
            a = rng.randrange(h) if shape == "random" else (h-1)//2
            ln = step if h < hubs-1 else i-nxt
            for _ in range(ln): link(a, nxt); a = nxt; nxt += 1
            link(a, h)
    return adj

def tree_case(g, diff, shape, w, rng, ctl=""):
    k, add, sub, neg = g.k, g.add, g.sub, g.neg
    i = w*k; adj = make_core(shape, i, rng)
    par = [None]*i                           # bearers: all leaves of R and a few more
    bearers = {v for v in range(i) if len(adj[v]) == 1} | set(rng.sample(range(i), 40))
    leaves = {v: rng.choice((1, k-1, k, 2*k+1, 3*k+2, 40)) for v in bearers}
    n = i + sum(leaves.values())
    edges = [(a, b) for a in range(i) for b in adj[a] if a < b]
    nb = [list(a) for a in adj]; nxt = i; leaf_of = {}
    for v, c in leaves.items():
        for _ in range(c): nb.append([v]); nb[v].append(nxt); edges.append((v, nxt)); leaf_of[nxt] = v; nxt += 1
    col = [None]*n; col[0] = 0; st = [0]
    while st:
        v = st.pop()
        for u in nb[v]:
            if col[u] is None: col[u] = 1-col[v]; st.append(u)
    w0 = next(iter(leaf_of)); top = col[w0]
    X = {v for v in range(i) if v in bearers or len(adj[v]) >= 3}
    assert 20*len(bearers) <= i
    near = set(X); front = X
    for _ in range(2):
        front = {u for v in front for u in adj[v]} - near; near |= front
    centres = []; blocked = set()
    for v in range(i):
        if v not in near and col[v] != top and v not in blocked:
            centres.append(v); ball = {v}; fr = [v]
            for _ in range(4):
                fr = [u for a in fr for u in adj[a] if u not in ball]; ball.update(fr)
            blocked |= ball
    NJ, NGd = -(-i//40), -(-i//250)
    assert len(centres) >= NJ+NGd, "too few centres"
    rng.shuffle(centres)
    rep = list(range(n)); singles = centres[:NJ]; S1 = [adj[c][0] for c in singles]; gads = []
    for u in S1:
        a, b = adj[u]; rep[b] = a
    for c in centres[NJ:NJ+NGd]:
        u1, u2 = adj[c]
        v = next(x for x in adj[u1] if x != c); ww = next(x for x in adj[u2] if x != c)
        rep[c] = v; rep[ww] = v; gads.append((u1, c, u2))
    I = set(S1) | {u for gd in gads for u in (gd[0], gd[2])}
    assert all(col[u] == top and len(nb[u]) == 2 for u in I)
    assert all(u not in I and rep[u] not in I for u in range(n) if u not in I)
    tl = [u for u in leaf_of if col[u] == top]; bl = [u for u in leaf_of if col[u] != top]
    et = (len(tl)-1) % k + 1; assert tl[0] == w0
    E = tl[:et] + bl[:len(bl) % k]; P = [tl[et:], bl[len(bl) % k:]]
    beta = (len(P[0])+len(P[1]))//k
    out = I | set(P[0]) | set(P[1])
    Ns = [n//k + (a < n % k) for a in range(k)]
    if diff and len(g.els[0]) == 1: assert Ns == [len(range(a, n, k)) for a in range(k)]
    Ms = Ns[:]; Ms[0] -= 1
    keys = [v for v in range(n) if v not in out and rep[v] == v]
    x = {v: rng.randrange(k) for v in keys}
    pat = (lambda a: a) if diff else (lambda a: neg[a])
    coef = [Counter(rep[leaf_of[u]] for u in Pc) for Pc in P]
    bs = sorted(set(coef[0]) | set(coef[1]))
    def c1(): return [g.sum(g.mul(c, x[r]) for r, c in co.items()) for co in coef]
    cur = c1()
    for _ in range(200000):
        if cur == [0, 0]: break
        r = rng.choice(bs); new = rng.randrange(k); dl = sub[new][x[r]]
        for j in range(2): cur[j] = add[cur[j]][g.mul(coef[j][r], dl)]
        x[r] = new
    assert c1() == [0, 0], "C1"
    def value(a, b):
        if not diff: return add[lab[a]][lab[b]]
        t, o = (a, b) if col[a] == top else (b, a)
        return sub[lab[t]][lab[o]]
    def state():
        lab = {v: x[rep[v]] for v in range(n) if v not in out}
        A = Ns[:]; B = Ms[:]
        for v, y in lab.items(): A[y] -= 1
        for a, b in edges:
            if a not in out and b not in out:
                if not diff: B[add[lab[a]][lab[b]]] -= 1
                else:
                    t, o = (a, b) if col[a] == top else (b, a); B[sub[lab[t]][lab[o]]] -= 1
        A = [a-beta for a in A]; B = [b-beta for b in B]
        return lab, A, B
    zof = {u: pat(x[rep[nb[u][0]]]) for u in I}
    sz = g.sum(zof.values())
    lab, A, B = state()
    d = sub[g.total(B)][g.mul(2, sub[g.total(A)][sz])]     # (C2) defect; w0 has coefficient 1 in it
    x[w0] = sub[x[w0]][d]
    lab, A, B = state()
    assert g.total(B) == g.mul(2, sub[g.total(A)][sz]), "C2"
    assert sum(A) == len(I) and sum(B) == 2*len(I)
    if min(A) < 0 or min(B) < 0: raise Short("negative")
    finish(g, diff, A, B, [(u, zof[u]) for u in S1], [(a, c, b, zof[a]) for a, c, b in gads], lab, rng, ctl)
    for Pc in P:
        pats = [pat(lab[leaf_of[u]]) for u in Pc]
        for bk in g.blocks(pats):
            for j, y in zip(bk, g.hall([pats[j] for j in bk])): lab[Pc[j]] = y
    assert len(lab) == n
    nc = Counter(lab.values()); ec = Counter(value(a, b) for a, b in edges)
    assert len(edges) == n-1
    assert all(nc[a] == Ns[a] for a in range(k)), "node counts"
    assert all(ec[a] == Ms[a] for a in range(k)), "edge counts"
    return n

GROUPS = [(4,), (6,), (2, 2), (2, 4), (3, 3), (12,)]
if __name__ == "__main__":
    mode = sys.argv[1]; rng = random.Random(30126)
    if mode in ("finish", "controls"):
        for mods in GROUPS:
            g = G(mods)
            for diff in (False, True):
                if mode == "finish":
                    for D in (1, 60, 300):
                        print(mods, "diff" if diff else "sum", "D", D, "trials 40 failures", dict(test_finish(g, diff, D, 40, rng)), flush=True)
                else:
                    for ctl in ("no-minus-e", "no-last"):
                        print(mods, "diff" if diff else "sum", ctl, "trials 40 failures", dict(test_finish(g, diff, 60, 40, rng, ctl)), flush=True)
    else:
        tot = bad = 0
        for mods in GROUPS:
            g = G(mods); w = 24000 if g.k <= 6 else 16000
            for diff in (False, True):
                for shape in ("path", "spider", "random", "binary"):
                    tot += 1; msg = ""
                    for att in range(5):
                        try: n = tree_case(g, diff, shape, w, rng); msg = "ok n=%d retries %d" % (n, att); break
                        except Short as e: msg = "FAIL short " + str(e)
                        except AssertionError as e: msg = "FAIL " + str(e); break
                    bad += msg.startswith("FAIL")
                    print(mods, "diff" if diff else "sum", shape, msg, flush=True)
        print("trees", tot, "failed", bad)
