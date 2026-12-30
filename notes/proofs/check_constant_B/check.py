#!/usr/bin/env python3
"""Reader B's own check of notes/proofs/constant_B_30dec.md.
Runs the construction of the proof on whole trees and recounts the result from the definition.
Written without reading src/gracious/check_constant.py or the referee's programs.
The sizes are far below the constant C of the theorem; s is chosen small by hand.
usage: check.py main | controls | lemmas"""
import sys, random, itertools
from collections import Counter, defaultdict

class Abort(Exception):
    pass

class Group:
    def __init__(s, mods):
        s.mods = mods
        s.el = list(itertools.product(*[range(m) for m in mods]))
        s.k = len(s.el)
        ix = {e: i for i, e in enumerate(s.el)}
        s.add = [[ix[tuple((a + b) % m for a, b, m in zip(x, y, mods))] for y in s.el] for x in s.el]
        s.neg = [ix[tuple(-a % m for a, m in zip(x, mods))] for x in s.el]
    def sub(s, a, b): return s.add[a][s.neg[b]]
    def mul(s, n, a):
        if n < 0: n, a = -n, s.neg[a]
        r = 0
        while n:
            if n & 1: r = s.add[r][a]
            a = s.add[a][a]; n >>= 1
        return r
    def sum(s, it):
        r = 0
        for a in it: r = s.add[r][a]
        return r

def hall(G, c):
    """M. Hall 1952: permutations y, l of G with y[i]-l[i]=c[i], given sum(c)=0."""
    k = G.k
    assert len(c) == k and G.sum(c) == 0
    cur = [0] * k
    y = list(range(k)); l = list(range(k))
    buf = k - 1
    for p in range(k - 1):
        if cur[p] == c[p]: continue
        newbuf = G.sub(G.add[cur[buf]][cur[p]], c[p])
        cur[p] = c[p]; cur[buf] = newbuf
        fy = [y[p], y[buf]]; fl = [l[p], l[buf]]
        owner = {l[i]: i for i in range(k) if i not in (p, buf)}
        broken, other = p, buf
        use, keep = fy[0], fy[1]
        for step in range(20 * k * k + 20):
            need = G.sub(use, cur[broken])
            if need in fl:
                y[broken], l[broken] = use, need
                rest_l = fl[1] if need == fl[0] else fl[0]
                y[other], l[other] = keep, rest_l
                assert G.sub(keep, rest_l) == cur[other]
                break
            r = owner.pop(need)
            y[broken], l[broken] = use, need
            owner[need] = broken
            freed = y[r]
            broken, use, keep = r, keep, freed
        else:
            raise Abort("hall chain did not end")
    assert sorted(y) == list(range(k)) and sorted(l) == list(range(k))
    assert all(G.sub(a, b) == d for a, b, d in zip(y, l, c))
    return y, l

def lemmaA(G):
    """t, b on 2k names with t, b, t-b each taking every element twice: Hall on G x Z_2."""
    H = Group(G.mods + [2])
    ix = {e: i for i, e in enumerate(H.el)}
    c = [ix[e[:-1] + (0,)] for e in H.el]
    y, l = hall(H, c)
    gx = {e: i for i, e in enumerate(G.el)}
    t = [gx[H.el[a][:-1]] for a in y]; b = [gx[H.el[a][:-1]] for a in l]
    for f in (t, b, [G.sub(a, d) for a, d in zip(t, b)]):
        assert sorted(f) == sorted(list(range(G.k)) * 2)
    return t, b

# ---------------- trees ----------------
def tree(kind, n, seed):
    R = random.Random(seed)
    E = []
    def path(a, length, cnt):
        for _ in range(length):
            E.append((a, cnt[0])); a = cnt[0]; cnt[0] += 1
        return a
    cnt = [1]
    if kind == "path":
        path(0, n - 1, cnt)
    elif kind.startswith("subdiv"):          # binary tree, every edge replaced by a path
        L = int(kind[6:]); fr = [0]; i = 0
        while cnt[0] < n:
            a = fr[i]; i += 1
            for _ in range(2): fr.append(path(a, L, cnt))
    elif kind == "binary":
        for v in range(1, n): E.append(((v - 1) // 2, v)); cnt[0] += 1
    elif kind == "random3":
        deg = [0] * n; open_ = [0]
        for v in range(1, n):
            j = R.randrange(len(open_)); a = open_[j]
            E.append((a, v)); deg[a] += 1; deg[v] += 1; cnt[0] += 1
            if deg[a] == 3: open_[j] = open_[-1]; open_.pop()
            open_.append(v)
    elif kind.startswith("cat"):             # caterpillar with j leaves on each spine node
        j = int(kind[3:]); a = 0
        while cnt[0] < n:
            for _ in range(j): path(a, 1, cnt)
            a = path(a, 1, cnt)
    elif kind == "spider8":
        for _ in range(8): path(0, n // 8, cnt)
    n = cnt[0]
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    return adj

# ---------------- the construction ----------------
def run(G, adj, sums, targets, seed, s, broken=()):
    R = random.Random(seed)
    k = G.k; n = len(adj)
    col = [-1] * n; col[0] = 0; order = [0]
    for v in order:
        for u in adj[v]:
            if col[u] < 0: col[u] = 1 - col[v]; order.append(u)
    deg = [len(a) for a in adj]
    leaves = [v for v in range(n) if deg[v] == 1]
    case = "A" if len(leaves) >= n / 20 else "B"
    gadgets = []; singles = []
    if case == "A":
        topc = 0 if sum(col[v] == 0 for v in leaves) * 2 >= len(leaves) else 1
        I = [v for v in leaves if col[v] == topc]
        delta = 1
    else:
        near = set(v for v in range(n) if deg[v] != 2)
        fr = set(near)
        for _ in range(2):
            fr = {u for v in fr for u in adj[v]} - near; near |= fr
        blocked = set(); centres = []
        for m in order:
            if m in near or m in blocked: continue
            centres.append(m); ball = {m}
            for _ in range(4): ball |= {u for v in ball for u in adj[v]}
            blocked |= ball
        bot = 0 if sum(col[v] == 0 for v in centres) * 2 >= len(centres) else 1
        centres = [m for m in centres if col[m] == bot]
        R.shuffle(centres); topc = 1 - bot
        for i, m in enumerate(centres):
            u1, u2 = adj[m]
            if i % 2 == 0: gadgets.append((m, u1, u2))
            else: singles.append(u1)
        I = [u for _, u1, u2 in gadgets for u in (u1, u2)] + singles
        delta = 2
    top = [col[v] == topc for v in range(n)]
    inI = [False] * n
    for u in I: inI[u] = True
    assert not any(inI[a] for u in I for a in adj[u])
    # targets are given for the colouring 0 = top; turn them to the colouring used here
    N, M = targets
    if not sums and topc == 1: M = [M[G.neg[l]] for l in range(k)]
    # H
    par = list(range(n))
    def find(v):
        while par[v] != v: par[v] = par[par[v]]; v = par[v]
        return v
    if case == "B":
        for u in I:
            a, b = adj[u]; par[find(a)] = find(b)
    reps = sorted({find(v) for v in range(n) if not inI[v]})
    hid = {r: i for i, r in enumerate(reps)}
    h_of = [None if inI[v] else hid[find(v)] for v in range(n)]
    nh = len(reps)
    members = [[] for _ in range(nh)]
    for v in range(n):
        if not inI[v]: members[h_of[v]].append(v)
    hadj = [[] for _ in range(nh)]
    for v in range(n):
        if inI[v]: continue
        for u in adj[v]:
            if u > v and not inI[u]:
                hadj[h_of[v]].append(h_of[u]); hadj[h_of[u]].append(h_of[v])
    assert sum(map(len, hadj)) == 2 * (nh - 1)
    htop = [top[m[0]] for m in members]
    assert all(top[v] == htop[a] for a in range(nh) for v in members[a])
    w = lambda v: deg[v] if (sums or top[v]) else -deg[v]
    c = [sum(w(v) - delta for v in members[a]) for a in range(nh)]
    nI = [sum(inI[u] for u in adj[members[a][0]]) if case == "A" else 0 for a in range(nh)]
    Kc = G.sub(G.sum(G.mul(M[l], l) for l in range(k)), G.mul(delta, G.sum(G.mul(N[y], y) for y in range(k))))
    # reserve
    byval = defaultdict(list)
    for a in range(nh):
        if c[a]: byval[c[a]].append(a)
    F = []; Ers = []
    for val, l in byval.items():
        if len(l) >= 2: F += R.sample(l, 2)
        else: Ers += l
    from math import gcd
    g = 0
    for a in F: g = gcd(g, c[a])
    gG = {G.mul(g, x) for x in range(k)}
    # cut
    root = 0
    hpar = [-1] * nh; horder = [root]
    for a in horder:
        for b in hadj[a]:
            if b != hpar[a]: hpar[b] = a; horder.append(b)
    Z = set(F) | set(Ers); size = [0] * nh
    for a in reversed(horder):
        sz = 1 + sum(size[b] for b in hadj[a] if b != hpar[a] and b not in Z)
        if a in Z: size[a] = 0
        elif sz > s: Z.add(a); size[a] = 0
        else: size[a] = sz
    codes = {}; code = [None] * nh; kids = [None] * nh
    for a in reversed(horder):
        if a in Z: continue
        ks = sorted((b for b in hadj[a] if b != hpar[a] and b not in Z), key=lambda b: code[b])
        kids[a] = ks
        key = (htop[a], c[a], len(members[a]), nI[a], tuple(code[b] for b in ks))
        code[a] = codes.setdefault(key, len(codes))
    shapes = defaultdict(list)
    for a in range(nh):
        if a not in Z and (hpar[a] < 0 or hpar[a] in Z): shapes[code[a]].append(a)
    t, b = lemmaA(G)
    z = [None] * nh; grouped = [False] * nh
    for cd, roots in shapes.items():
        R.shuffle(roots)
        for j in range(len(roots) // (2 * k)):
            for name in range(2 * k):
                stack = [roots[j * 2 * k + name]]
                nm = 0 if "alike" in broken else name
                while stack:
                    a = stack.pop(); grouped[a] = True
                    z[a] = t[nm] if htop[a] else (G.neg[b[nm]] if sums else b[nm])
                    stack += kids[a]
    # the rest, one node at a time
    W = [a for a in range(nh) if not grouped[a]]
    loadN = [0] * k; loadL = [0] * k
    def length(a, za, bb, zb):      # length of the H edge a--bb
        if sums: return G.add[za][zb]
        return G.sub(za, zb) if htop[a] else G.sub(zb, za)
    def put(a, val):
        z[a] = val; loadN[val] += len(members[a])
        for bb in hadj[a]:
            if z[bb] is not None and not grouped[bb]: loadL[length(a, val, bb, z[bb])] += 1
            elif z[bb] is not None: loadL[length(a, val, bb, z[bb])] += 1
    for attempt in range(100000):   # E: any values with the right class mod gG
        ez = {a: R.randrange(k) for a in Ers}
        if G.sub(Kc, G.sum(G.mul(c[a], ez[a]) for a in Ers)) in gG: break
    else: raise Abort("sum condition cannot be met")
    for a in Ers: put(a, ez[a])
    reserved = set(F) | set(Ers)
    for a in W:
        if a in reserved: continue
        best = None; bv = None
        for val in R.sample(range(k), k):
            sc = loadN[val]
            for bb in hadj[a]:
                if z[bb] is not None: sc = max(sc, loadL[length(a, val, bb, z[bb])])
            if bv is None or sc < bv: bv, best = sc, val
        put(a, best)
    if F:
        have = G.sum(G.mul(c[a], z[a]) for a in range(nh) if z[a] is not None)
        need = G.sub(Kc, have)
        assert need in gG
        best = None
        hits = 0
        for attempt in range(20000):
            fz = [R.randrange(k) for a in F]
            if G.sum(G.mul(c[a], v) for a, v in zip(F, fz)) != need: continue
            sc = max(max([loadN[v]] + [loadL[length(a, v, bb, z[bb])] for bb in hadj[a] if z[bb] is not None]) for a, v in zip(F, fz))
            if best is None or sc < best[0]: best = (sc, fz)
            hits += 1
            if hits >= 60: break
        for a, v in zip(F, best[1]): put(a, v)
    assert G.sum(G.mul(c[a], z[a]) for a in range(nh)) == Kc, "Phi"
    # residual counts
    x = [None] * n
    for v in range(n):
        if not inI[v]: x[v] = z[h_of[v]]
    def elen(u, v):
        if sums: return G.add[x[u]][x[v]]
        return G.sub(x[u], x[v]) if top[u] else G.sub(x[v], x[u])
    A = list(N); B = list(M)
    for v in range(n):
        if inI[v]: continue
        A[x[v]] -= 1
        for u in adj[v]:
            if u > v and not inI[u]: B[elen(u, v)] -= 1
    used = [False] * n
    def pattern(u): return x[adj[u][0]]
    stats = dict(case=case, ng=0)
    if case == "B":
        pool = defaultdict(list)
        for gd in gadgets:
            if grouped[h_of[gd[0]]]: pool[x[gd[0]]].append(gd)
        def use(zz, l1, l2, h):
            """gadget at value zz: u1 gets lengths {l1,l1-h}, u2 gets {l2,l2-h}."""
            if not pool[zz]: raise Abort("no gadget left")
            m, u1, u2 = pool[zz].pop()
            newm = G.sub(zz, h) if sums else G.add[zz][h]
            for u, l in ((u1, l1), (u2, l2)):
                # the length on the edge to v or w is y-zz (differences) or y+zz (sums)
                x[u] = G.sub(l, zz) if sums else G.add[zz][l]
                A[x[u]] -= 1; used[u] = True
            A[x[m]] += 1; x[m] = newm; A[newm] -= 1
            got = [elen(u1, v) for v in adj[u1]] + [elen(u2, v) for v in adj[u2]]
            assert Counter(got) == Counter([l1, G.sub(l1, h), l2, G.sub(l2, h)])
            for l in got: B[l] -= 1
            stats["ng"] += 1
        O = [l for l in range(k) if B[l] % 2]
        assert len(O) % 2 == 0
        stats["odd"] = len(O)
        if "noparity" not in broken:
            R.shuffle(O)
            D, D2 = O[:len(O) // 2], O[len(O) // 2:]
            Fm = [l for l in range(k) if l not in set(O)] + D + D
            assert len(Fm) == k
            R.shuffle(Fm)
            pi3 = list(range(k))
            d = [G.sub(Fm[i], pi3[i]) for i in range(k)]
            sv = G.sub(G.sum(D), G.sum(D2))
            assert G.sum(d) == sv
            d[0] = G.sub(d[0], sv)
            pi2, pi1 = hall(G, d)
            cnt = [Counter() for _ in range(4)]
            for i in range(k):
                h = G.sub(pi1[i], pi2[i])
                for zz in R.sample(range(k), k):
                    four = (zz, G.sub(pi1[i], zz) if sums else G.add[zz][pi1[i]],
                            G.sub(pi3[i], zz) if sums else G.add[zz][pi3[i]],
                            G.sub(zz, h) if sums else G.add[zz][h])
                    if all(cnt[j][four[j]] < 9 for j in range(4)): break
                else: raise Abort("no value below the cap")
                for j in range(4): cnt[j][four[j]] += 1
                use(zz, pi1[i], pi3[i], h)
            F0 = Fm[0]
            e = next((e for e in range(k) if G.add[e][e] == sv), None)
            assert e is not None, "sum of odd lengths not in 2G"
            use(R.randrange(k), F0, G.sub(F0, e), e)
            l = R.randrange(k)
            if "nobalance" not in broken:
                use(R.randrange(k), l, l, G.neg[e])
            stats["e4"] = G.mul(4, e) != 0
            assert all(B[l] % 2 == 0 for l in range(k)) or "nobalance" in broken, "odd length count left"
    rest = [u for u in I if not used[u]]
    if any(B[l] % delta for l in range(k)): raise Abort("odd length count left")
    Bh = [B[l] // delta for l in range(k)]
    def tau():
        sy = G.sum(G.mul(A[y], y) for y in range(k)); sl = G.sum(G.mul(Bh[l], l) for l in range(k))
        sz = G.sum(pattern(u) for u in I if not used[u])
        return G.sub(G.sub(sl, sy), sz) if sums else G.sub(G.sub(sy, sl), sz)
    tv = tau()
    if case == "B":
        stats["tau"] = tv != 0
        if tv != 0 and "notau" not in broken and G.add[tv][tv] == 0:
            zz = R.randrange(k); l = R.randrange(k)
            # second node takes l-h, so the two lengths come in the other order
            use(zz, l, G.sub(l, tv), tv)
            Bh = [B[l] // 2 for l in range(k)]
            tv = tau()
        rest = [u for u in I if not used[u]]
    if tv != 0: raise Abort("tau is not 0")
    assert sum(A) == len(rest) and sum(Bh) == len(rest)
    sfl = min(min(A), min(Bh))
    if sfl < 0: raise Abort("a wanted count is negative")
    ay = [y for y in range(k) for _ in range(A[y] - sfl)]
    bl = [l for l in range(k) for _ in range(Bh[l] - sfl)]
    R.shuffle(ay); R.shuffle(bl)
    d = len(ay)
    avail = defaultdict(list)
    for u in rest: avail[pattern(u)].append(u)
    K = min(len(avail[v]) for v in range(k))
    pat = (lambda y, l: G.sub(l, y)) if sums else (lambda y, l: G.sub(y, l))
    swaps = swapping(ay, bl, pat, K, R)
    def give(u, y):
        x[u] = y
    for y, l in zip(ay, bl):
        give(avail[pat(y, l)].pop(), y)
    left = [u for v in range(k) for u in avail[v]]
    assert len(left) == k * sfl
    R.shuffle(left)
    while left:
        if len(left) == k: block = left; left = []
        else:
            cand = left[-(2 * k - 1):]
            # choose k of the 2k-1 patterns with sum 0
            reach = [dict() for _ in range(k + 1)]; reach[0][0] = ()
            for i, u in enumerate(cand):
                v = pattern(u)
                for j in range(min(i, k - 1), -1, -1):
                    for tot, idx in list(reach[j].items()):
                        nt = G.add[tot][v]
                        if nt not in reach[j + 1]: reach[j + 1][nt] = idx + (i,)
            chosen = set(reach[k][0])
            block = [cand[i] for i in chosen]
            left = left[:-(2 * k - 1)] + [cand[i] for i in range(len(cand)) if i not in chosen]
        zs = [pattern(u) for u in block]
        yy, ll = hall(G, [G.neg[v] for v in zs] if sums else zs)
        for u, y in zip(block, yy): give(u, y)
    # recount from the definition, in the colouring the targets were given in
    cn = Counter(x); ce = Counter()
    for v in range(n):
        for u in adj[v]:
            if u > v:
                if sums: ce[G.add[x[u]][x[v]]] += 1
                else:
                    a, bb = (u, v) if col[u] == 0 else (v, u)
                    ce[G.sub(x[a], x[bb])] += 1
    assert [cn[y] for y in range(k)] == list(targets[0]), "node counts"
    assert [ce[l] for l in range(k)] == list(targets[1]), "length counts"
    stats["swaps"] = swaps
    return stats

def swapping(ay, bl, pat, K, R):
    """Lemma B: reorder the numbers ay among the tops bl until no pattern is used more than K times."""
    d = len(ay)
    num = Counter(pat(y, l) for y, l in zip(ay, bl))
    swaps = 0
    while True:
        over = [v for v in num if num[v] > K]
        if not over: return swaps
        z0 = over[0]
        p = next(i for i in range(d) if pat(ay[i], bl[i]) == z0)
        for q in R.sample(range(d), d):
            n1, n2 = pat(ay[q], bl[p]), pat(ay[p], bl[q])
            if num[n1] < K - 1 and num[n2] < K - 1: break
        else: raise Abort("swapping lemma has no partner")
        num[pat(ay[p], bl[p])] -= 1; num[pat(ay[q], bl[q])] -= 1; num[n1] += 1; num[n2] += 1
        ay[p], ay[q] = ay[q], ay[p]
        swaps += 1

def flat_targets(G, adj, sums, mode, R):
    """Flat counts (differing by at most 1) meeting condition (C)."""
    n = len(adj); k = G.k
    if mode == "gracious":
        assert len(G.mods) == 1
        return [sum(1 for i in range(n) if i % k == y) for y in range(k)], [sum(1 for i in range(1, n) if i % k == l) for l in range(k)]
    from math import gcd
    col = [-1] * n; col[0] = 0; o = [0]
    for v in o:
        for u in adj[v]:
            if col[u] < 0: col[u] = 1 - col[v]; o.append(u)
    eps = [1] if sums else [1, -1]
    gs = {}
    for e in eps:
        g = 0
        for v in range(n):
            wv = len(adj[v]) if sums or col[v] == 0 else -len(adj[v])
            g = gcd(g, e * wv - 1)
        gs[e] = g
    for _ in range(100000):
        q, r = divmod(n, k); N = [q] * k
        for y in R.sample(range(k), r): N[y] += 1
        q, r = divmod(n - 1, k); M = [q] * k
        for y in R.sample(range(k), r): M[y] += 1
        sm = G.sum(G.mul(M[l], l) for l in range(k)); sn = G.sum(G.mul(N[y], y) for y in range(k))
        if all(G.sub(G.mul(e, sm), sn) in {G.mul(gs[e], x) for x in range(k)} for e in eps):
            return N, M
    raise Abort("no targets")

KINDS_B = ["path", "subdiv7", "subdiv12", "spider8"]
KINDS_A = ["cat1", "cat3", "binary", "random3", "subdiv1"]
GROUPS = [[2], [3], [4], [5], [8], [16], [31], [2, 2], [2, 2, 2], [2, 2, 2, 2], [2, 2, 2, 2, 2], [4, 2], [3, 3], [6], [9], [8, 4]]

def size_for(G):
    return max(20000, 1500 * G.k)

def main():
    R = random.Random(1); ok = 0; tot = 0; agg = Counter()
    for gi, mods in enumerate(GROUPS):
        G = Group(mods)
        for i, kind in enumerate(KINDS_A + KINDS_B):
            sums = (i + gi) % 2 == 1
            for sm in (sums,) if kind not in ("path", "subdiv7") else (False, True):
                mode = "gracious" if len(mods) == 1 and not sm and (i + gi) % 3 == 0 else "flat"
                adj = tree(kind, size_for(G), 100 + gi * 20 + i)
                tg = flat_targets(G, adj, sm, mode, R)
                s = 12 if kind in KINDS_B else 6
                tot += 1
                try:
                    st = run(G, adj, sm, tg, 1000 + tot, s)
                    ok += 1
                    agg["case" + st["case"]] += 1; agg["sums" if sm else "diff"] += 1
                    agg["runs with odd lengths"] += st.get("odd", 0) > 0
                    agg["runs with 4e!=0"] += bool(st.get("e4")) and not sm
                    agg["runs with tau!=0"] += bool(st.get("tau"))
                    agg["runs with swaps"] += st["swaps"] > 0
                except (Abort, AssertionError) as ex:
                    print("FAIL", mods, kind, sm, mode, repr(ex), flush=True)
        print("group", mods, "done:", ok, "of", tot, flush=True)
    print("MAIN", ok, "of", tot, dict(agg))
    return ok == tot

def controls():
    R = random.Random(2); good = True
    def expect_fail(name, mods, kind, sums, broken, tries=8):
        nonlocal good
        G = Group(mods); fails = 0; why = Counter()
        for i in range(tries):
            adj = tree(kind, size_for(G), 500 + i)
            tg = flat_targets(G, adj, sums, "flat", R)
            try: run(G, adj, sums, tg, 900 + i, 12 if kind in KINDS_B else 6, broken)
            except (Abort, AssertionError) as ex: fails += 1; why[str(ex)[:40]] += 1
        print("control %-34s %s %-8s failed %d of %d  %s" % (name, mods, kind, fails, tries, dict(why)), flush=True)
        if fails == 0: good = False
    expect_fail("copies numbered alike", [8], "binary", False, ("alike",))
    expect_fail("copies numbered alike", [2, 2, 2], "path", False, ("alike",))
    expect_fail("no parity gadgets", [2, 2, 2], "path", False, ("noparity",))
    expect_fail("no parity gadgets", [31], "subdiv12", True, ("noparity",))
    expect_fail("no gadget giving back -e", [31], "path", False, ("nobalance",))
    expect_fail("no tau gadget", [2, 2, 2, 2], "path", False, ("notau",))
    # condition (C) is needed: star K_{1,3} has all degrees odd; sums in Z_4
    G = Group([4]); edges = [(0, 1), (0, 2), (0, 3)]
    bad = found_bad = found_good = 0
    for N in ([1, 1, 1, 1],):
        for miss in range(4):
            M = [1] * 4; M[miss] = 0
            exists = any(Counter((x[a] + x[b]) % 4 for a, b in edges) == Counter({l: M[l] for l in range(4) if M[l]})
                         for x in itertools.permutations(range(4)))
            cond = (sum(l * M[l] for l in range(4)) - sum(range(4))) % 2 == 0
            print("control condition (C), star with 3 leaves, sums mod 4, missing length %d: condition %s, labelling %s" % (miss, cond, exists))
            if exists and not cond: good = False
            if not cond: found_bad += 1
    print("CONTROLS", "as expected" if good and found_bad else "NOT as expected")
    return good

def lemmas():
    R = random.Random(3); cnt = 0
    def partitions(n, mx=None):
        # abelian groups of order n as divisor chains
        if n == 1: yield []; return
        for d in range(2, n + 1):
            if n % d == 0 and (mx is None or mx % d == 0):
                for rest in partitions(n // d, d): yield [d] + rest
    for n in range(2, 65):
        for mods in partitions(n):
            G = Group(mods); lemmaA(G); cnt += 1
            for _ in range(20):
                c = [R.randrange(n) for _ in range(n - 1)]
                c.append(G.neg[G.sum(c)]); hall(G, c)
    done = sw = 0
    for mods in ([5], [2, 2, 2], [4, 2], [3, 3], [16], [31]):
        G = Group(mods); k = G.k
        for trial in range(200):
            beta = R.randrange(1, 9); K = 2 * beta + 2      # the least K the lemma allows
            d = beta * k
            tops = [l for l in range(k) for _ in range(beta)]
            ys = [y for y in range(k) for _ in range(beta)]   # start: every pair has pattern 0
            sw += swapping(ys, tops, G.sub, K, R); done += 1
            assert Counter(ys) == Counter(tops) and max(Counter(map(G.sub, ys, tops)).values()) <= K
    print("LEMMA B: %d worst starts with K = 2*beta + 2, %d swaps: passed" % (done, sw))
    print("LEMMAS: Lemma A and Hall on all %d abelian groups of order 2..64: passed" % cnt)
    return True

if __name__ == "__main__":
    sys.exit(0 if dict(main=main, controls=controls, lemmas=lemmas)[sys.argv[1]]() else 1)
