"""Reader B's check for notes/proofs/new_trees_B_26dec.md. It builds whole trees by following the text and tests each from the definition.
  sh run.sh        (about 5 minutes on 4 cores; needs g++ and python3 only)
A tree is (n, parents); node i >= 1 has parents[i-1] < i. Words over 0, 1, 2 as in section 0 of the text."""
import itertools, os, random, subprocess, sys
from collections import Counter
FIND = os.environ.get("FIND", "./find")
cnt = Counter()

# ---------- trees, and the definitions ----------
def spell(w):
    par, spine, n = [], [], 0
    for c in w:
        if spine: par.append(spine[-1])
        spine.append(n); top = n; n += 1
        for _ in range(c): par.append(top); top = n; n += 1
    return par, spine
def size(w): return len(w) + sum(w)
def edges(par): return [(p, i + 1) for i, p in enumerate(par)]
last = [None, None]
def sides(n, E):
    if last[0] != (n, E): last[:] = [(n, list(E)), sides_(n, E)]
    return last[1]
def sides_(n, E):
    g = [[] for _ in range(n)]
    for a, b in E: g[a].append(b); g[b].append(a)
    s = [None] * n; s[0] = 0; q = [0]
    for v in q:
        for u in g[v]:
            if s[u] is None: s[u] = 1 - s[v]; q.append(u)
    assert len(q) == n == len(E) + 1, "not a tree"
    return s, g
def graceful(n, E, f):
    sides(n, E)
    return sorted(f) == list(range(n)) and {abs(f[a] - f[b]) for a, b in E} == set(range(1, n))
def alpha(n, E, f):
    s, _ = sides(n, E)
    if not graceful(n, E, f): return False
    a = [f[v] for v in range(n) if s[v] == 0]; b = [f[v] for v in range(n) if s[v] == 1]
    return max(a) < min(b) or max(b) < min(a)
def words(n, letters):
    def rec(w, m):
        if m == n: yield tuple(w)
        else:
            for c in letters:
                if m + c < n and not (c == 0 and w[-2:] == [0, 0]): yield from rec(w + [c], m + c + 1)
    return rec([], 0)
def good(w):
    """section 2, U2: words over 0, 1"""
    z = [i for i in range(1, len(w) - 1) if w[i] == 0]
    if any(w[i:i + 3] == (0, 0, 0) for i in range(len(w) - 2)): return False
    def ahead(par): return max((sum(1 if i % 2 == par else -1 for i in z if a <= i <= b) for a in z for b in z if a <= b), default=0)
    return ahead(0) <= 2 or ahead(1) <= 2

def ask(reqs, base=3000, tries=60):
    """[(par, {node: place})] -> places or 'NONE' / 'LIMIT'. Whatever comes back is tested here."""
    txt = "\n".join(f"{len(p) + 1} {' '.join(map(str, p))} {len(q)} " + " ".join(f"{v} {t}" for v, t in q.items()) for p, q in reqs)
    k = min(4, len(reqs)) or 1; L = txt.split("\n")
    pr = [subprocess.Popen([FIND, str(base), str(tries)], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True) for _ in range(k)]
    import threading; out = [None] * k
    def run(j): out[j] = pr[j].communicate("\n".join(L[j::k]))[0].split("\n")
    th = [threading.Thread(target=run, args=(j,)) for j in range(k)]; [t.start() for t in th]; [t.join() for t in th]
    res = []
    for i, (p, q) in enumerate(reqs):
        a = out[i % k][i // k]
        if a not in ("NONE", "LIMIT"):
            a = list(map(int, a.split())); assert all(a[v] == t for v, t in q.items()); f = numbers(p, a, 0)
            assert alpha(len(p) + 1, edges(p), f); cnt["alpha-labellings tested"] += 1
        res.append(a)
    return res
def numbers(par, place, low):
    n = len(par) + 1; s, _ = sides(n, edges(par))
    return [place[v] if s[v] == low else n - 1 - place[v] for v in range(n)]

# ---------- Lemma 1 (join), literally ----------
def join(A, x, B, y, want_alpha=None):
    """A = (n, E, f) with f an alpha-labelling, B = (b, E, f) graceful. Returns the joined tree, nodes of A first."""
    (n, EA, fA), (b, EB, fB) = A, B
    s, _ = sides(n, EA)
    S = [v for v in range(n) if s[v] == s[x]]
    if min(fA[v] for v in S) > 0: fA = [n - 1 - t for t in fA]                                   # x's side low
    size_ = len(S); d = size_ - 1 - fA[x]
    if want_alpha:                                                                               # y's side high (this matters if b - 1 - d = d)
        sB, _ = sides(b, EB)
        if min(fB[v] for v in range(b) if sB[v] == sB[y]) == 0: fB = [b - 1 - t for t in fB]
    elif fB[y] != b - 1 - d: fB = [b - 1 - t for t in fB]
    assert fB[y] == b - 1 - d, "places do not match"
    f = [t if t < size_ else t + b for t in fA] + [t + size_ for t in fB]
    E = EA + [(p + n, q + n) for p, q in EB] + [(x, y + n)]
    T = (n + b, E, f)
    if not graceful(*T): raise AssertionError("joined tree not graceful")
    for v in range(n):                                                                           # clause 2 of Lemma 1
        t = fA[v] if fA[v] < size_ else n - 1 - fA[v]
        assert f[v] in (t, n + b - 1 - t)
    if want_alpha: assert alpha(*T); cnt["  of these alpha"] += 1
    cnt["joined trees tested"] += 1
    return T
def rand_graceful(b, rng, moves=None):
    """a random graceful tree: node i has number i. Start 0 joined to all; exchange edges of equal length."""
    e = {l: (0, l) for l in range(1, b)}
    for _ in range(moves or 6 * b):
        if b < 3: break
        l = rng.randrange(1, b); rest = [e[k] for k in e if k != l]; c = list(range(b))
        def r(v):
            while c[v] != v: v = c[v]
            return v
        for p, q in rest: c[r(p)] = r(q)
        i = rng.choice([i for i in range(b - l) if r(i) != r(i + l)]); e[l] = (i, i + l)
    return b, list(e.values()), list(range(b))
def tree_of(par, place, low=0): return len(par) + 1, edges(par), numbers(par, place, low)

# ---------- the count mod 2, and the hand list of Lemma 4 ----------
def excluded(par, spine, p, q):
    """definition of 'excluded' in lobster_anyletters_26dec.md section 2; the pair (p, q) of the two spine ends"""
    n = len(par) + 1; s, g = sides(n, edges(par)); num = [s.count(0), s.count(1)]; a, b = spine[0], spine[-1]
    kn = {a: p, b: q}
    for e, t in ((a, p), (b, q)):
        if len(g[e]) == 1:
            u = g[e][0]
            for top in (0, 1):
                if t == (num[s[e]] - 1 if top else 0):
                    pu = num[s[u]] - 1 if top else 0; assert kn.get(u, pu) == pu; kn[u] = pu
                    if len(g[u]) == 2:
                        z = g[u][0] if g[u][1] == e else g[u][1]; pz = num[s[z]] - 2 if top else 1; assert kn.get(z, pz) == pz; kn[z] = pz
    tot = 0
    for c in (0, 1):
        two = [v for v in range(n) if s[v] == c and len(g[v]) == 2]; odd = [v for v in range(n) if s[v] == c and len(g[v]) != 2]
        if all(v in kn for v in two): tot += sum(kn[v] for v in two)
        elif all(v in kn for v in odd): tot += num[c] * (num[c] - 1) // 2 - sum(kn[v] for v in odd)
        else: return False
    return (tot - (num[0] - 1) * (num[1] - 1)) % 2 == 1
def pairT(P, Q, same): return (not same or P != Q) and (1 <= min(P, Q) <= 4 or (min(P, Q) == 0 and max(P, Q) >= 5))
def missed(w):
    """Lemma 4: the places the LAST spine node of w misses (hand list), as a set; G = size of its side"""
    par, sp = spell(w); s, _ = sides(size(w), edges(par)); G = s.count(s[sp[-1]]); n = size(w)
    if w[0] == 0 and all(c == 1 for c in w[1:]): return {q for q in range(G) if q % 2}
    r = w[1:] if w[0] == 1 else w[2:] if w[:2] == (0, 0) else None
    if r is None: return set()
    for end in ((1, 0, 0), (1, 0), (0, 0), (1,), (0,), ()):
        core = r[:len(r) - len(end)]
        if core + end == r and len(core) % 2 and all(c == (0 if i % 2 else 2) for i, c in enumerate(core)):
            if end == () and len(core) > 1: return {q for q in range(G) if (q % 2 == 1) == (n % 8 == 1)}              # ... 0 2
            if end == (0,): return {q for q in range(G) if (q % 2 == 1) == (n % 8 == 2)}                                # ... 2 0
            if end in ((1,), (0, 0)): return set(range(G)) if n % 8 == 7 else set()                                     # ... 2 1, ... 2 0 0
            if end == (1, 0): return {0, G - 1} if n % 8 == 0 else set()                                                # ... 2 1 0
            if end == (1, 0, 0): return {0, G - 1} if n % 8 == 1 else set()                                             # ... 2 1 0 0
    return set()
def condition_M(w):
    """two nodes of one colour, one with exactly 2 neighbours and one with 1 or 3, both free (definition in section 1)"""
    par, sp = spell(w); s, g = sides(size(w), edges(par)); tied = {sp[0], sp[-1]}
    if w[0] == 0: tied |= set(sp[1:3])
    if w[-1] == 0: tied |= set(sp[-3:-1])
    have = {(s[v], len(g[v]) == 2) for v in range(len(s)) if v not in tied}
    return any((c, True) in have and (c, False) in have for c in (0, 1))
def spine_depth(w, node): 
    par, _ = spell(w); s, _ = sides(size(w), edges(par)); return s.count(s[node])

# ---------- the tests ----------
def t_words(n, part, parts):
    """Lemmas 3 and 4 against the definition of 'excluded', every word (one word in `parts` per process)"""
    if 1:
        k = m = 0
        for w in itertools.islice(words(n, (0, 1, 2)), part, None, parts):
            k += 1; par, sp = spell(w); s, _ = sides(n, edges(par)); A, G = s.count(s[sp[0]]), s.count(s[sp[-1]]); same = s[sp[0]] == s[sp[-1]]
            M = condition_M(w); m += M; miss = missed(w)
            for q in range(G):
                P = [p for p in range(A) if not (same and p == q)]
                if M: assert not any(excluded(par, sp, p, q) for p in P if pairT(p, q, same) or pairT(A - 1 - p, G - 1 - q, same)), (w, q)
                if q in miss: assert all(excluded(par, sp, p, q) for p in P), (w, q)
                else: assert any(not excluded(par, sp, p, q) for p in P if pairT(p, q, same) or pairT(A - 1 - p, G - 1 - q, same)), (w, q)
                if q and q not in miss: assert any(not excluded(par, sp, p, q) for p in range(1, 5) if p != q or not same), (w, q, "p in 1..4")
            if w[0] and w[-1]:                                                                         # the plain-word condition
                alt = [tuple(0 if (i + t) % 2 else 2 for i in range(len(w))) for t in (0, 1)]
                bad = all(c == 1 for c in w) or any(all(x == y or (i in (0, len(w) - 1) and x == 1 and y == 0) for i, (x, y) in enumerate(zip(w, v))) for v in alt)
                assert M == (not bad), w
        print(f"  words of {n} nodes: {k}, with condition (M): {m}", flush=True)
def t_ends(rng):
    """Lemma 4 on real labellings: every exceptional word of 19 to 30 nodes and words one letter away, every place not missed"""
    W = set()
    for n in range(19, 31):
        for L in range(6, 17):
            for start in ((1,), (0, 0)):
                core = tuple(0 if i % 2 else 2 for i in range(L))
                for e in ((), (0,), (1,), (0, 0), (1, 0), (1, 0, 0)):
                    w = start + core + e
                    if size(w) == n and not any(w[i:i + 3] == (0, 0, 0) for i in range(len(w) - 2)): W.add(w)
        w = (0,) + (1,) * ((n - 1) // 2)
        if size(w) == n: W.add(w)
    near = {w[:i] + (c,) + w[i + 1:] for w in W for i in range(len(w)) for c in (0, 1, 2)}
    near = [w for w in sorted(near - W) if 19 <= size(w) <= 30 and not any(w[i:i + 3] == (0, 0, 0) for i in range(len(w) - 2))]
    ex = sorted(W); R = []
    for w in ex + near:
        par, sp = spell(w); G = spine_depth(w, sp[-1]); miss = missed(w)
        Q = range(G) if w in W else {0, 1, G - 2, G - 1, rng.randrange(G)}
        R += [(par, {sp[-1]: q}) for q in Q if q not in miss]
    a = ask(R); assert all(isinstance(x, list) for x in a), Counter(x for x in a if isinstance(x, str))
    print(f"  exceptional words {len(ex)}, words one letter away {len(near)}: {len(R)} promised places, all found", flush=True)
def goods(n): return [w for w in words(n, (0, 1)) if good(w)]
def two_nodes(par): 
    d = Counter(v for e in edges(par) for v in e); return [v for v in d if d[v] == 2]
def t_one(rng):
    """Theorem 1 at the boundary: |B| = 2s (y on the two middle numbers), |B| = 2s - 1, and the alpha form with exactly s nodes"""
    R, K = [], []
    for n, step in ((16, 1), (19, 9)):
        for w in goods(n)[::step]:
            par, _ = spell(w); s, _ = sides(n, edges(par)); t = two_nodes(par)
            for x in range(n):
                if len(t) == 1 and t[0] == x: continue
                R.append((par, {x: 0})); K.append(x)                                                     # depth s - 1 is place 0
    for (par, q), pl, x in zip(R, ask(R), K):
        assert isinstance(pl, list); A = tree_of(par, pl); s = sides(A[0], A[1])[0]; k = s.count(s[x])
        for b, y in ((2 * k, k - 1), (2 * k, k), (2 * k - 1, k - 1)): join(A, x, rand_graceful(b, rng), y)
        c = rng.randint(1, 9); zz = zigzag(k, c, rng); join(A, x, zz, k - 1, True)                      # y's colour: exactly k nodes, y the innermost
def zigzag(lo, hi, rng):
    """caterpillar with colour classes of lo and hi nodes, node i = number i, alpha"""
    i, j, E = 0, lo + hi - 1, [(0, lo + hi - 1)]
    while i < lo - 1 or j > lo:
        if j == lo or (i < lo - 1 and rng.random() < .5): i += 1
        else: j -= 1
        E.append((i, j))
    return lo + hi, E, list(range(lo + hi))
def outer(rng, need, odd=False):
    """a good caterpillar of 16 to 18 nodes and one of its nodes with at least `need` nodes of its colour (odd: the odd node)"""
    while True:
        w = rng.choice(GOOD[rng.choice((16, 17, 18))] if not odd else ODD); par, _ = spell(w); s, _ = sides(size(w), edges(par)); t = two_nodes(par)
        X = [v for v in range(size(w)) if s.count(s[v]) >= need and (len(t) != 1 or t[0] != v)] if not odd else [t[0]]
        if X and (not odd or s.count(s[t[0]]) >= need): return par, rng.choice(X)
def tightest(rng, need, odd):
    """the same, with as few nodes of that colour as the class allows (at least `need`)"""
    if not POOL:
        for w in GOOD[16] + GOOD[17] + ODD:
            par, _ = spell(w); s, _ = sides(size(w), edges(par)); t = two_nodes(par)
            for v in range(size(w)): POOL.setdefault((len(t) == 1 and t[0] == v, s.count(s[v])), []).append((par, v))
    return rng.choice(POOL[odd, min(k for o, k in POOL if o == odd and k >= need)])
POOL = {}
def randword(n, rng, letters=(0, 1, 2)):
    while True:
        w = ()
        while size(w) < n: w += (rng.choice(letters),)
        if size(w) == n and not any(w[i:i + 3] == (0, 0, 0) for i in range(len(w) - 2)): return w
def pchoice(q, odd):
    """the choice of p in the proof of Theorem 3"""
    return 0 if q >= 5 else {0: 6 if odd else 5, 1: 2, 2: 4, 3: 2, 4: 2}[q]
def t_middle(rng, m):
    """Theorem 3: q = 0..4 and q >= 5, both spine ends on one side or not, 19 nodes and more, the odd node as x'"""
    jobs = []
    for i in range(m):
        q0 = i % 6; odd = i // 6 % 3 == 0; n = 19 if i // 12 % 2 else rng.randint(20, 30)
        while True:
            w = randword(n, rng)
            if condition_M(w) and (len(w) % 2 == 1 or i // 24 % 2): break
        par, sp = spell(w); G = spine_depth(w, sp[-1]); q = q0 if q0 < 5 else rng.randint(5, G - 1); p = pchoice(q, odd)
        jobs.append((w, par, sp, G, q, p, odd))
    P = ask([(par, {sp[-1]: q, sp[0]: p}) for w, par, sp, G, q, p, odd in jobs])
    OO = []
    for w, par, sp, G, q, p, odd in jobs:
        o, x = tightest(rng, p + 1, odd) if rng.random() < .7 else outer(rng, p + 1, odd); OO.append((o, x, p))
        s = sides(len(o) + 1, edges(o))[0]
        if s.count(s[x]) == p + 1 > 1: cnt[f"  Theorem 3, p = {p}, outer side of exactly {p + 1} nodes"] += 1
    Q = ask([(o, {x: spine_side(o, x) - 1 - p}) for o, x, p in OO])
    for (w, par, sp, G, q, p, odd), pl, (o, x, _), po in zip(jobs, P, OO, Q):
        assert isinstance(pl, list) and isinstance(po, list), (w, q, p, pl if isinstance(pl, str) else po)
        d = G - 1 - q; b = rng.choice((2 * d + 1, 2 * d + 2, 2 * d + 7)); al = rng.random() < .4
        B = zigzag(d + 1 + rng.randint(0, 3), rng.randint(1, 8), rng) if al else rand_graceful(b, rng)
        T = join(tree_of(par, pl), sp[-1], B, d, al)
        join(tree_of(o, po), x, T, sp[0], al); cnt[f"  Theorem 3, q = {min(q, 5)}{'+' if q > 4 else ''}, spine ends on {'one side' if len(w) % 2 else 'two sides'}"] += 1
        if odd: cnt["  Theorem 3, joined at the odd node"] += 1
def spine_side(par, v): s = sides(len(par) + 1, edges(par))[0]; return s.count(s[v])
def t_rows(rng, m):
    """Theorem 2: rows with middle pieces hung by both spine ends, sizes going down; other steps with s' = s when possible"""
    for i in range(m):
        al = i % 2 == 0; T = None; y = None; hang = None; down = 0; prev = 99
        for j in range(rng.randint(4, 7)):
            if j % 2 == 0:                                                                                # middle piece, shrinking sizes
                n = max(19, 30 - 3 * j)
                while True:
                    w = randword(n, rng)
                    if condition_M(w): break
                par, sp = spell(w); G = spine_depth(w, sp[-1])
                if T is None: d = rng.randint(0, G - 1); T = zigzag(d + 1, rng.randint(1, 5), rng) if al else rand_graceful(2 * G, rng); y = d; dist = d
                if dist > G - 1: break
                q = G - 1 - dist; p = pchoice(q, False); pl = ask([(par, {sp[-1]: q, sp[0]: p})])[0]; assert isinstance(pl, list)
                T = join(tree_of(par, pl), sp[-1], T, y, al); y, dist = sp[0], p; down += n < prev; prev = n
            else:
                o, x = outer(rng, max(6, dist + 1)); pl = ask([(o, {x: spine_side(o, x) - 1 - dist})])[0]; assert isinstance(pl, list)
                T = join(tree_of(o, pl), x, T, y, al); A = tree_of(o, pl); s = sides(A[0], A[1])[0]
                y = rng.choice([v for v in range(A[0]) if pl[v] <= 6]); dist = pl[y]; prev = A[0]
        cnt["rows"] += 1; cnt["  steps to a smaller piece"] += down; cnt["largest row"] = max(cnt["largest row"], T[0])
    # equal colours, sizes never decreasing, any nodes: alpha
    E = {n: [w for w in GOOD[n] if spine_side(spell(w)[0], 0) * 2 == n] for n in (16, 18)}
    for i in range(m):
        T = None
        for n in (16, 16, 18, 18, 18):
            par, _ = spell(rng.choice(E[n])); x = rng.randrange(n)
            dist = 0 if T is None else [T[2][v] if T[2][v] < T[0] // 2 else T[0] - 1 - T[2][v] for v in range(T[0])][y]
            pl = ask([(par, {x: n // 2 - 1 - dist})])[0]; assert isinstance(pl, list)
            T = tree_of(par, pl) if T is None else join(tree_of(par, pl), x, T, y, True); y = rng.randrange(n)
        cnt["rows with equal colours"] += 1
def t_bridge(rng, m):
    """Theorem 6: an irregular lobster L with both spine ends on one side, at places 17 from the extremes, between an alpha tree and a graceful tree.
    L's labelling is made by one cut (joining rule), so L has 72 nodes and more."""
    done = 0
    while done < m:
        x, y = randword(rng.randint(36, 42), rng), randword(rng.randint(36, 42), rng); w = x + y; n = size(w)
        if len(w) % 2 == 0 or (0, 0, 0) in zip(w, w[1:], w[2:]) or not irregular(w): continue
        par, sp = spell(w); A = spine_side(par, sp[0]); (px, sx), (py, sy) = spell(x), spell(y)
        u = ask([(px, {sx[0]: 17})], 3000, 12)[0]                                                          # x with its first spine node on 17
        if not isinstance(u, list): continue
        d = spine_side(px, sx[-1]) - 1 - u[sx[-1]]
        if d >= spine_side(py, sy[0]): continue
        r = A - 18 - (A - spine_side(py, sy[-1]))                                                         # and b on A - 18, 17 below the top
        v = ask([(py, {sy[0]: d, sy[-1]: r})], 3000, 12)[0]
        if not isinstance(v, list): continue
        T = join(tree_of(px, u), sx[-1], tree_of(py, v), sy[0], True); a, b = sx[0], sy[-1] + len(px) + 1; f = T[2]
        assert sorted(map(sorted, T[1])) == sorted(map(sorted, edges(par)))
        s_ = sides(n, T[1])[0]
        if min(f[i] for i in range(n) if s_[i] == s_[b]): f = [n - 1 - t for t in f]
        assert (f[a], f[b]) == (17, A - 18)
        a, b, e, q = (a, b, 17, A - 18) if done % 2 else (b, a, A - 18, 17)
        B = rand_graceful(2 * (A - 1 - q) + 1 + rng.randint(0, 3), rng); T2 = join((n, T[1], f), b, B, A - 1 - q)
        P = zigzag(e + 1 + rng.randint(0, 4), rng.randint(2, 9), rng); k = [i for i in range(P[0]) if side_depth(P, i) == e]
        join(P, k[0], T2, a); done += 1; cnt["Theorem 6: a lobster of 72 to 84 nodes, both ends exactly 17 from an extreme"] += 1
def side_depth(P, v):
    s = sides(P[0], P[1])[0]; S = sorted(P[2][u] for u in range(P[0]) if s[u] == s[v]); i = S.index(P[2][v]); return len(S) - 1 - i if S[0] == 0 else i
def irregular(w):
    t = "".join(map(str, w)); return not any(r in t for r in ("111111", "202020", "020202"))
def t_double(rng):
    """Theorem 5: contrees with k/2 odd and even; every node on every place; twice doubled; joins with |B| = |A|"""
    trees = [[0]] + [list(range(k - 1)) for k in (4, 8, 10, 14)] + [spell(rng.choice([w for w in GOOD[n] if spine_side(spell(w)[0], 0) * 2 == n]))[0] for n in (16, 18, 18)]
    for par in trees:
        k = len(par) + 1; sL, _ = sides(k, edges(par)); h = {e: rng.randrange(2) for e in edges(par)}
        # T: pair y has nodes 2y, 2y+1; node 2y+j has T-colour j. An old edge (y, z) joins colour h at y to colour 1-h at z
        E = [(2 * y, 2 * y + 1) for y in range(k)] + [(2 * y + h[y, z], 2 * z + 1 - h[y, z]) for y, z in edges(par)]
        got = {}
        R = ask([(par, {x: t}) for x in range(k) for t in range(k // 2)])
        for (x, t), pl in zip(itertools.product(range(k), range(k // 2)), R):
            assert isinstance(pl, list), (par, x, t); f = numbers(par, pl, sL[x])                           # x's colour low
            for col in (0, 1):
                for c in (0, 1):
                    F = [0] * (2 * k)
                    for y in range(k): v = 2 * f[y] + c if f[y] < k // 2 else 2 * k - 1 - c - 2 * f[y]; F[2 * y + col] = v; F[2 * y + 1 - col] = 2 * k - 1 - v
                    assert alpha(2 * k, E, F); got.setdefault(2 * x + col, {})[F[2 * x + col]] = F; cnt["doubled labellings tested"] += 1
        assert all(sorted(got[v]) == list(range(k)) for v in range(2 * k)), "a place is missing"
        for v in range(0, 2 * k, 3):                                                                       # part (c): |B| = |A| = 2k, y in the middle
            join((2 * k, E, got[v][0]), v, rand_graceful(2 * k, rng), k - 1); cnt["joins with |B| = |A|"] += 1
def t_damage(rng):
    """the tests must refuse a damaged labelling"""
    n = bad = 0
    for _ in range(300):
        b, E, f = rand_graceful(rng.randint(8, 40), rng); i, j = rng.sample(range(b), 2); f[i], f[j] = f[j], f[i]; n += 1; bad += graceful(b, E, f)
    b, E, f = zigzag(6, 7, rng); assert alpha(b, E, f); assert not alpha(b, E, [t + 1 for t in f]); assert not graceful(b, E, f[:-1] + [0])
    refused = 0
    par, sp = spell((1, 1, 0, 1, 1, 0, 1, 1, 1, 1)); pl = ask([(par, {4: 0})])[0]; A = tree_of(par, pl); k = spine_side(par, 4)
    for y in range(2 * k):
        try: join(A, 4, rand_graceful(2 * k, rng), y)
        except AssertionError: refused += 1
    assert refused == 2 * k - 2; print(f"  {n} labellings with two numbers exchanged: {bad} still graceful (tested again as such), rest refused; {refused} of {2*k} mismatched joins refused")
GOOD = {n: goods(n) for n in (16, 17, 18)}
ODD = [w for n in (17, 19) for w in goods(n) if len(two_nodes(spell(w)[0])) == 1]
PARTS = {"damage": t_damage, "words": lambda r: t_words(*map(int, sys.argv[2:5])), "ends": t_ends, "one": t_one, "middle": lambda r: t_middle(r, 480),
         "rows": lambda r: t_rows(r, 40), "double": t_double, "bridge": lambda r: t_bridge(r, 12)}
if __name__ == "__main__":                                                                               # check.py PART [seed]
    PARTS[sys.argv[1]](random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1))
    for k in cnt: print(f"  {k}: {cnt[k]}")
    print(f"{sys.argv[1]}: nothing wrong, nothing missing")
