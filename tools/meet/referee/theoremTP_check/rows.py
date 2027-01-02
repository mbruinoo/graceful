"""The dispatcher of section 6 and the rows (class rows; steps of one = Lemma S; F5; B4). Written from the text."""
from list import *

def pileW(T, x, a, b): return T.W(x, a, b)
def has_branch(T, x, excl=()): return [c for c in T.kids[x] if c not in excl]

# ------------------------------------------------------------------ steps of one: Lemma S
def lemmaS(T, a, b, N, pushes, mode, w=None):
    """q on 0, u = T.p on 1, z = M+1. mode 'a' (w inside in W) or 'b' (t solves the sum)"""
    lab, M = ends(T, pushes, N); u = T.p
    inside = [x for x in T.adj if x not in lab and x != u]
    beta = M-1-a
    top = [x for x in lab if lab[x] > M]
    tk = [c for x in top for c in T.kids[x] if c in inside]
    deepu = [c for c in T.kids[u] if T.deep(c)]
    if tk: t, c0 = tk[0], None
    elif deepu: c0 = deepu[0]; t = T.kids[c0][0]
    else: raise Fail('Lemma S: no tuner')
    if mode == 'a':
        cand = [x for x in inside if T.W(x, a, b) and not any(T.W(d, a, b) for d in T.below(x))]
        if not cand: raise Fail('Lemma S (a): no w')
        w = cand[0]
        if not T.kids[w]: raise Fail('w without child')
        s = T.kids[w][0]
    else:
        if any(T.W(x, a, b) for x in inside): raise Fail('Lemma S (b): a node inside is in W')
        s = None
    last = None
    for variant in range(12):
        W0 = min(a, b)//(4+variant % 3); ratio = [3, 2, 1.6, 1.35][variant//3]
        adj = {'ds': 0, 'wm': 0, 't': None}
        try:
            for it in range(12):
                val = dict(lab); val[u] = 1; S = []; nums = {1}; lens = set(); info = {}
                def depth(h2):   # h2 = twice the point
                    return sum(2*lo < h2 < 2*hi for lo, hi in S)
                def add(x, par, n):
                    l = abs(n-val[par])
                    if not (2 <= n <= M and 1 <= l <= M-1) or n in nums or l in lens: raise Fail('S: clash')
                    val[x] = n; nums.add(n); lens.add(l)
                    if n != l: S.append((min(n, l), max(n, l)))
                k = [0]
                def moved(x, par, n):
                    return n + (adj['wm'] if x == w else 0)
                if c0 is not None:
                    add(c0, u, moved(c0, u, M-3-variant))
                    pt = c0
                else: pt = T.par[t]
                g = val[pt]
                tv = adj['t'] if adj['t'] is not None else (g+beta)//2
                if t == w and adj['wm']: tv += adj['wm']
                add(t, pt, tv)
                tlo, thi = sorted((val[t], abs(g-val[t])))
                order = []
                frontier = [x for x in lab]+[u]
                while frontier:
                    nxt = []
                    for y in frontier:
                        for x in T.kids[y]:
                            if x in inside:
                                if x != t and x != c0: order.append((x, y))
                                nxt.append(x)
                    frontier = nxt
                # children of one node consecutive, top nodes together first
                order.sort(key=lambda e: 0 if e[1] in top else 1) if False else None
                for x, y in order:
                    k[0] += 1
                    window = int(W0/ratio**(k[0]-1))
                    if window < 12: raise Fail('S: windows exhausted')
                    free = y == T.q or y == u or (y in lab and y not in top)
                    if not free:
                        G = val[y]; d = window - (window-G) % 2
                        if x == w and adj['wm']: d += 2*adj['wm']
                        inside_ = depth(G) % 2 == 1
                        sign = -1 if inside_ else 1
                        if x == s:
                            d = d + sign*adj['ds']
                            if (d-G) % 2: raise Fail('S: parity of s')
                        info[x] = sign
                        add(x, y, (G+sign*d)//2)
                    else:
                        want = 0 if y == u else 1
                        for j in range(1, 600):
                            fr = (j*0.6180339887498949) % 1
                            if y == u:
                                xx = 2 + int(fr*(M-3))
                                if tlo-2 <= xx <= thi+2: continue
                            else: xx = tlo + 3 + int(fr*(thi-tlo-6))
                            xx += adj['wm'] if x == w else 0
                            l = abs(xx-val[y])
                            if xx in nums or l in lens or not 1 <= l <= M-1 or not 2 <= xx <= M: continue
                            lo, hi = min(xx, l), max(xx, l)
                            if depth(2*xx) % 2 != want or depth(2*l) % 2 != want: continue
                            if any(lo-2 <= e <= hi+2 for st in S for e in st): continue
                            if any(abs(xx-2*e) <= int(2*window/ratio) for st in S for e in st): continue
                            halves = [val[n_] for n_ in val if T.kids.get(n_) and n_ != u]+[lab[n_] for n_ in top if T.kids[n_]]
                            if any(abs(2*e - h_) <= 2*window for e in (xx, l) for h_ in halves): continue
                            add(x, y, xx); break
                        else: raise Fail('S: no free place')
                tot = sum(val[x]-abs(val[x]-val[T.par[x]]) for x in inside)
                r = beta-tot
                if r == 0: break
                if mode == 'b':
                    if r % 2: raise Fail('S (b): t not an integer')
                    adj['t'] = val[t] + r//2
                elif abs(r) > 8 or (s == t and r % 2 == 0):   # (a): first t goes near the wanted place (its parity kept if t is w)
                    adj['t'] = val[t] - (adj['wm'] if t == w else 0) + (2*(r//4) if t == w else r//2)
                elif r % 2: adj['wm'] ^= 1              # then w moves by one if the parity of delta of s is wrong
                else: adj['ds'] += r                    # and delta of s takes the rest
            else: raise Fail('S: no convergence')
            for x in T.adj: assert x in val
            finalize(T, val, M, {T.q: 0, u: 1}, a, b, N)
            STATS['S variant %d' % variant] += 1
            return
        except Fail as e:
            last = e
            if DEBUG: print('variant', variant, e, 'beta', beta, 'val', {x: val[x] for x in inside if x in val}, 't', t, 'M', M, lab, adj)
    raise last
DEBUG = []

# ------------------------------------------------------------------ F5: piles on 0 and 2
def rowF5(T, a, b, N, x):
    leaf = T.kids[x]
    leaf = [c for c in leaf if c != T.p and c not in T.way]
    f_node = leaf[0]
    pushes = {}
    for y in T.way:
        if y == T.q: continue
        l = [c for c in T.kids[y] if c != T.p and c != f_node and c not in T.way]
        if l: pushes[y] = l
    lab, M = ends(T, pushes, N); u = T.p; z = M+1; g = lab[x]
    branch = [n for n in T.adj if n not in lab and n not in (u, f_node)]
    last = None
    r0 = len([n for c in T.kids[u] for n in [c]+list(T.below(c))])
    for j, r in enumerate([r0, r0]+list(range(0, len(branch)+2))):
        for one in (0, 1):
            f = (z+g)//2 - a - 2 - r + one
            h = g-f
            try:
                if f % 2 != 1 or not 1 <= f <= M or h < 2: raise Fail('F5: f')
                val = dict(lab); val[u] = 2; val[f_node] = f
                nums = {2, f}; lens = {z-2, h}; cnt = [0]
                def add(n_, par, v_):
                    l = abs(v_-val[par])
                    if not (4 <= v_ <= M) or v_ % 2 or v_ in nums or not (1 <= l <= M) or l in lens: return False
                    val[n_] = v_; nums.add(v_); lens.add(l); return True
                def kids_pairs(y):
                    U = val[y]; cs = list(T.kids[y])
                    if len(cs) % 2: raise Fail('F5: odd branch')
                    for i in range(0, len(cs), 2):
                        for _ in range(4000):
                            cnt[0] += 1; fr = (cnt[0]*0.6180339887498949) % 1
                            tot = None
                            if U >= 2*h+12 and (cnt[0] % 2): lo, hi, tot = h+4, U-h-4, U
                            else: lo, hi, tot = max(4, U+2-h+2), min(h-2, U-2), U+2
                            if hi <= lo: continue
                            xx = (lo+int(fr*(hi-lo))) & ~1; yy = tot-xx
                            if xx == yy or abs(xx//2-h) < 8 or abs(yy//2-h) < 8: continue
                            if tot == U and not (xx > h and yy > h): continue
                            if tot == U+2 and not (xx < h and yy < h): continue
                            if xx in nums or yy in nums or abs(xx-U) in lens or abs(yy-U) in lens: continue
                            if add(cs[i], y, xx) and add(cs[i+1], y, yy): break
                            raise Fail('F5: pair clash')
                        else: raise Fail('F5: no pair')
                    for c in cs: kids_pairs(c)
                for y in (T.q, u):
                    for c in T.kids[y]:
                        if c == u: continue
                        for _ in range(4000):
                            cnt[0] += 1; fr = (cnt[0]*0.6180339887498949) % 1
                            lo, hi = (h+4, M-2) if y == T.q else (4, h-4)
                            if hi <= lo: raise Fail('F5: no room')
                            xx = (lo+int(fr*(hi-lo))) & ~1
                            if abs(xx//2-h) < 8: continue
                            if add(c, y, xx): break
                        else: raise Fail('F5: no place')
                        kids_pairs(c)
                assert all(n in val for n in T.adj), 'F5 unnumbered'
                finalize(T, val, M, {T.q: 0, u: 2}, a, b, N)
                STATS['F5 try %d' % min(j, 2)] += 1
                return
            except Fail as e: last = e
    raise last

# ------------------------------------------------------------------ B4
def rowB4(T, a, b, N):
    """q = v = 0, z bare, q has leaves only: label the tree B at p with p on 0 gracefully (pairs, halves, p's leaves), then z"""
    p, q = T.p, T.q; z = [c for c in T.kids[q]][0]
    nodes = list(T.below(p)); K = len(nodes)+a
    lab = {q: 0, p: 0}; used = {0}
    def add(c, n):
        if not 1 <= n <= K or n in used: return False
        lab[c] = n; used.add(n); return True
    def kids(y):
        g = lab[y]; cs = list(T.kids[y])
        while len(cs) >= 2:
            c1, c2 = cs.pop(), cs.pop()
            for j in range(1, 2000):
                x = int((j*0.6180339887498949) % 1*(g//64))*32
                if 0 < x < g and 2*x != g and x not in used and g-x not in used: add(c1, x); add(c2, g-x); break
            else: raise Fail('B4: no pair')
        if cs:
            if g % 2 or not add(cs[0], g//2): raise Fail('B4: half')
        for c in T.kids[y]: kids(c)
    for i, c in enumerate(T.kids[p]):
        for j in range(1, 3000):
            x = int((j*0.6180339887498949+0.13*i) % 1*(K//64))*64
            if x and add(c, x): break
        else: raise Fail('B4: no place')
    for c in T.kids[p]: kids(c)
    full = {q: 0, p: 1, z: K+2}
    for c in nodes: full[c] = lab[c]+1
    edges = [(x, par) for x, par in T.par.items()]
    free = [d for d in range(1, K+1) if d not in used]
    assert len(free) == a
    for d in free: full[('p', d)] = d+1; edges.append((('p', d), p))
    for x in range(K+3, N+1): full[('q', x)] = x; edges.append((('q', x), q))
    e = test(edges, full, T.v, N)
    if e: raise Fail('B4 test '+e)

# ------------------------------------------------------------------ the list
def dist(T, x, y): return len(T.path(x, y))-1

def label(adj, p, q, v, a, b):
    """returns the row used; raises Fail"""
    T = Tree(adj, p, q, v)
    if dist(T, v, p) < dist(T, v, q): p, q, a, b = q, p, b, a
    T = Tree(adj, p, q, v); T.root()
    N = len(adj)-1+a+b
    D = dist(T, p, q); way = T.way
    onp = T.path(v, p); s = [x for x in onp if x in way][-1]
    go(T, adj, p, q, v, a, b, N, D, s)

def go(T, adj, p, q, v, a, b, N, D, s):
    way = T.way
    def row(name): STATS['row '+name] += 1; STATS['now'] = name
    if D == 1:
        row('C1')
        def build(core, ctx): core.put([(p, q, ctx['P'])])
        return run_class(T, a, b, N, dict(build=build, rownodes=[p]))
    if s == q and D >= 3: return rowC2(T, a, b, N, row)
    if s == q:
        z = T.path(q, p)[1]
        br = [c for c in adj[z] if c not in (p, q)]
        if br:
            row('B1')
            e = [c for c in T.kids[z] if c != p][0]
            def build(core, ctx):
                P = ctx['P']
                lim = ctx['Tm']-2-6*ctx['cshift']
                c = next(c for c in range(lim - lim % 2, 2, -2)
                         if core.try_put([(z, q, P+c), (e, z, c), (p, z, P)], False))
                core.cls |= {c}
                ch = [k for k in T.kids[z] if k not in (e, p)]+T.kids[e]
                sets, left = T.gr(ch); core.sets(sets, c); core.left(left, c)
            return run_class(T, a, b, N, dict(build=build, rownodes=[z, p, e]))
        if v != q: return rowB2(T, a, b, N, z, row)
        deep = [c for c in T.kids[q] if c != z and T.deep(c)]
        if deep:
            row('B3'); e = deep[0]; f = T.kids[e][0]
            def build(core, ctx):
                P = ctx['P']; lim = ctx['Tm']-2-6*ctx['cshift']
                c = next(c for c in range(lim - lim % 2, 2, -2)
                         if core.try_put([(e, q, P+c), (f, e, c), (z, q, P-c), (p, z, P)], False))
                core.cls |= {c}
                ch = [k for k in T.kids[e] if k != f]+T.kids[f]
                sets, left = T.gr(ch); core.sets(sets, c); core.left(left, c)
            return run_class(T, a, b, N, dict(build=build, rownodes=[e, z, p, f]))
        row('B4'); return rowB4(T, a, b, N)
    if D >= 3: return rowC3(T, a, b, N, s, row)
    # D = 2, v not beyond a pile
    z = s; assert z in adj[p] and z in adj[q]
    branches = [c for c in adj[z] if c not in (p, q)]
    nonpile = [x for x in adj if x not in (p, q)]
    zbare = (v == z and not branches) or (v != z and len(branches) == 1)
    offway = [x for x in nonpile if x not in way]
    Woff = [x for x in offway if T.W(x, a, b)]
    def swapped():
        T2 = Tree(adj, q, p, v); T2.root(); return T2, q, p, b, a
    def with_u(h):
        """tree in which pile h is on 1 (named p)"""
        if h == p: return T, a, b
        T2 = Tree(adj, q, p, v); T2.root(); return T2, b, a
    def deep(h): return any(len(adj[c]) > 1 for c in adj[h] if c != z)
    if not zbare:
        if Woff:
            row('A1'); return lemmaS(T, a, b, N, {}, 'a')
        row('A2'); return rowA2(T, a, b, N, z)
    if v == z:
        if not (deep(p) or deep(q)): STATS['D(a,b)'] += 1; return
        Wn = [x for x in nonpile if x != v and T.W(x, a, b)]
        if Wn:
            row('D1'); h = p if deep(p) else q
            T2, a2, b2 = with_u(h); return lemmaS(T2, a2, b2, N, {}, 'a')
        dp = [h for h in (p, q) if deep(h)]
        hw = [h for h in dp if T.W(h, a, b)]
        if N % 2 and hw and (len(dp) == 2 or hw == dp):
            row('D2'); T2, a2, b2 = with_u(hw[0]); return lemmaS(T2, a2, b2, N, {}, 'b')
        row('D3')
        cand = [h for h in dp if not (N % 2 and T.W(h, a, b))]
        if not cand: raise Fail('D3: the deep pile is in W and N odd')
        h = cand[0]
        T2 = Tree(adj, p if h == q else q, h, v); T2.root()
        return rowD3(T2, a if h == q else b, b if h == q else a, N, z)
    return rowEF(T, adj, p, q, v, a, b, N, z, Woff, offway, row)

def rowC2(T, a, b, N, row):
    row('C2'); p, q = T.p, T.q
    arm = T.path(q, p)[1:-1]
    def build(core, ctx):
        P = ctx['P']; lim = ctx['Tm']-2-6*ctx['cshift']
        a1, a2 = arm[0], arm[1]; nxt = arm[2] if len(arm) > 2 else p
        ch = [k for k in T.kids[a1] if k != a2]+[k for k in T.kids[a2] if k != nxt]
        sets, left = T.gr(ch)
        for c in range(lim - lim % 2, 2, -2):
            save = snapshot(core)
            try:
                core.put([(a1, q, P+c), (a2, a1, c)]); core.cls |= {core.cl(c)}
                core.sets(sets, c); core.left(left, c); along(core, T, arm, 1, p); return
            except Fail: restore(core, save); STATS['another c'] += 1
        raise Fail('C2: no c')
    return run_class(T, a, b, N, dict(build=build, rownodes=arm+[p]))

def snapshot(c): return (dict(c.val), set(c.nums), set(c.lens), set(c.cls))
def restore(c, s): c.val, c.nums, c.lens, c.cls = dict(s[0]), set(s[1]), set(s[2]), set(s[3])

def along(core, T, arm, i, p):
    """arm[i] is numbered and its class is owed; number the rest of the arm and then p"""
    R = core.R; P = core.P
    for j in range(i+1, len(arm)):
        x, prev = arm[j], arm[j-1]; h = core.val[prev]; nxt = arm[j+1] if j+1 < len(arm) else p
        ch = [k for k in T.kids[x] if k != nxt]; sets, left = T.gr(ch)
        if not left:
            core.put([(x, prev, R(2*h))], 'arm 2h'); core.sets(sets, core.val[x]); continue
        o = left[0]
        if T.lo(o):
            g = T.lo(o)[0]
            core.free(lambda t: [(x, prev, t), (o, x, R(t-h)), (g, o, core.half(R(t-h)))],
                      lambda t: P % 2 == 1 or (t-h) % 2 == 0)
            core.finish(o, True); core.finish(g)
        else:
            core.free(lambda t: [(x, prev, t), (o, x, R(t-h))]); core.finish(o)
        t = core.val[x]; core.sets(sets, t)
        if len(left) == 2:
            o2 = left[1]; g2 = T.lo(o2)[0]
            core.put([(o2, x, core.div(t, 1, 3)), (g2, o2, core.div(t, 2, 3))], 'second 2'); core.finish(o2, True); core.finish(g2)
    last = arm[-1]
    core.put([(p, last, P)], 'p')

def rowB2(T, a, b, N, z, row):
    row('B2'); p, q, v = T.p, T.q, T.v
    f = [c for c in T.kids[v] if c not in T.way and c != p][0]
    low = (len(T.way)-1 - 0) % 2 == 0
    def build(core, ctx):
        P = ctx['P']; R = core.R; g = core.val[v]; fv = R(g)
        ch = [k for k in T.kids[v] if k not in T.way and k != f]+T.kids[f]
        sets, left = T.gr(ch)
        single = len(left) == 1 and not T.lo(left[0])
        mult = 2 if (single and P % 2 == 0) else 1
        zv = R(-mult*g)
        if low and ctx['Podd'] and ctx['bit']: zv += P
        core.put([(f, v, fv), (z, q, zv), (p, z, P)], 'B2')
        core.cls |= {core.cl(fv), core.cl(zv)}
        if mult == 2:
            core.put([(left[0], v if left[0] in T.kids[v] else f, R(2*g))], 'B2 h'); core.finish(left[0])
            left = []
        core.sets(sets, g); core.left(left, g)
    spec = dict(build=build, treated=(v,), rownodes=[f, z, p], nofix=low, pushall=low)
    return run_class(T, a, b, N, spec)

def rowC3(T, a, b, N, s, row):
    p, q, v = T.p, T.q, T.v; way = T.way
    arm = T.path(s, p)[1:-1]; s1 = arm[0]
    lev = (len(way)-1-way.index(s)) % 2      # 0 low
    nxt = lambda j: arm[j+1] if j+1 < len(arm) else p
    off_s = [c for c in T.kids[s] if c != s1 and c not in way]
    ch = off_s+[k for k in T.kids[s1] if k != nxt(0)]
    sets, left = T.gr(ch)
    single = len(left) == 1 and not T.lo(left[0])
    # is there an awkward low node other than s?
    awk = []
    for i, x in enumerate(way):
        if x in (q, s) or (len(way)-1-i) % 2: continue
        k = [c for c in T.kids[x] if c not in way and c != p]
        l = T.gr(k)[1]
        if l and T.lo(l[0]): awk.append(x)
    push_s1 = False; mode = 'merge'
    if not awk:
        row('C3even')
        if single:
            if off_s: mode = 'push_child'
            elif len(arm) >= 2:
                if not T.gr([k for k in T.kids[arm[1]] if k != nxt(1)])[1]: mode = '3sigma'
                else: mode = 'push_s1'
            else: mode = 'push_s1'
    else:
        row('C3odd')
        if lev == 0:
            if len(arm) >= 2 or T.kids[s1] != [p]: mode = 'push_s1'
            else:
                i = way.index(s); mid = way[i+1]
                if dist(T, s, q) != 2 or dist(T, s, p) != 2: raise Fail('C3: D is not 4')
                if [c for c in T.kids[mid] if c not in way]:
                    STATS['C3 exchange'] += 1
                    T2 = Tree(T.adj, q, p, v); T2.root()
                    return go(T2, T.adj, q, p, v, b, a, N, dist(T2, p, q), s)
                mode = 'one'
    STATS['C3 '+mode] += 1
    if mode == 'push_child':
        plain = [c for c in off_s if not T.lo(c)]
        if not plain: STATS['C3 pushed child has a left-over'] += 1
        o = (plain or off_s)[0]
        def build(core, ctx):
            g = core.val[s]
            core.put([(s1, s, core.R(g))], 's1'); core.cls |= {core.cl(g)}
            sets2, left2 = T.gr([c for c in ch if c != o]); core.sets(sets2, g); core.left(left2, g)
            along(core, T, arm, 0, p)
        return run_class(T, a, b, N, dict(build=build, treated=(s,), rownodes=arm+[p], push_extra=[(s, o)]))
    if mode in ('merge', '3sigma'):
        def build(core, ctx):
            g = core.val[s]; R = core.R
            core.put([(s1, s, R(g))], 's1'); core.cls |= {core.cl(g)}
            if mode == '3sigma':
                o = left[0]; s2 = arm[1]
                core.put([(o, s1, R(2*g)), (s2, s1, R(3*g))], '3sigma'); core.finish(o); core.sets(sets, g)
                core.sets(T.gr([k for k in T.kids[s2] if k != nxt(1)])[0], core.val[s2]); along(core, T, arm, 1, p)
            else:
                core.sets(sets, g); core.left(left, g); along(core, T, arm, 0, p)
        return run_class(T, a, b, N, dict(build=build, treated=(s,), rownodes=arm+[p]))
    if mode == 'push_s1':
        def build(core, ctx):
            R = core.R; g = core.val[s1]
            if len(arm) >= 2:
                s2 = arm[1]
                core.put([(s2, s1, R(g))], 's2'); core.cls |= {core.cl(g)}
                ch2 = [k for k in T.kids[s1] if k != s2]+[k for k in T.kids[s2] if k != nxt(1)]
                se, le = T.gr(ch2); core.sets(se, g); core.left(le, g); along(core, T, arm, 1, p)
            else:
                kids1 = [k for k in T.kids[s1] if k != p]
                if not kids1: raise Fail('push_s1: s1 has no child')
                pl = [k for k in kids1 if not T.lo(k)]
                f = (pl or kids1)[0]
                core.put([(f, s1, R(g)), (p, s1, core.P)], 'f'); core.cls |= {core.cl(g)}
                se, le = T.gr([k for k in kids1 if k != f]+T.kids[f]); core.sets(se, g); core.left(le, g)
        push = [(s, s1)]
        spec = dict(build=build, rownodes=arm+[p], push_extra=push, nofinish=[s1], odd=bool(awk))
        if awk:
            pass     # s is an ordinary low node now
        else: spec['treated'] = ()
        if lev == 1 or not awk:
            spec['kids_of'] = {s: off_s}
        return run_class(T, a, b, N, spec)
    if mode == 'one':
        def build(core, ctx):
            core.put([(s1, s, core.P-1), (p, s1, core.P)], 'one'); core.cls |= {1}
        # s = -1: every left over at s is pushed
        k = list(off_s); ex = []
        while True:
            l = T.gr(k)[1]
            if not l: break
            ex.append((s, l[0])); k.remove(l[0])
        return run_class(T, a, b, N, dict(build=build, treated=(s,), rownodes=arm+[p], push_extra=ex, c3j3=True))

def rowA2(T, a, b, N, z, lead=False, odd=False):
    p, q, v = T.p, T.q, T.v
    off = [c for c in T.kids[z] if c != p and c not in T.way]
    e = off[0]
    others = [c for c in off if c != e]+T.kids[e]
    push = []
    l = T.gr(others)[1]
    if l and not (len(l) == 1 and not T.lo(l[0])):
        if not lead: raise Fail('A2: left over at z is not one 1')
    elif l:
        cand = [c for c in off if c != e and not T.lo(c)]
        if not cand: cand = [c for c in off if c != e]; STATS['A2 pushed child has a left-over'] += 1
        if cand: push = [(z, cand[0])]; STATS['A2 single 1 at z (pushed)'] += 1
        elif not lead: raise Fail('A2: no child of z to push')
    def build(core, ctx):
        P = core.P; Tm = core.val[z]-P
        core.put([(e, z, Tm), (p, z, P)], 'A2'); core.cls |= {core.cl(Tm)}
        ch = [c for c in others if (z, c) not in push]
        se, le = T.gr(ch); core.sets(se, Tm); core.left(le, Tm)
    return run_class(T, a, b, N, dict(build=build, treated=(z,), rownodes=[e, p], push_extra=push, odd=odd))

def rowD3(T, a, b, N, z):
    """deep pile q on 0, p on P, v = z"""
    p, q = T.p, T.q
    e = [c for c in T.kids[q] if c != z and T.deep(c)]
    if not e: raise Fail('D3: no deep child')
    e = e[0]; c1, c2 = T.kids[e][0], T.kids[e][1]; n = len(T.adj)
    lab, M = ends(T, {}, N)
    last = None
    for k in (30*n, 30*n+7, 45*n+2):
        P = N-2*k
        def build(core, ctx):
            core.put([(e, q, P+k), (c1, e, k), (c2, e, 2*k), (p, z, P)], 'D3'); core.cls |= {k, 2*k}
            se, le = T.gr(T.kids[e][2:]); core.sets(se, k); core.left(le, k)
            core.finish(c1); core.finish(c2)
        try: return run_class(T, a, b, N, dict(build=build, treated=(z,), rownodes=[p, e], P=lambda l, M, P=P: P))
        except Fail as ex: last = ex
    raise last

def rowEF(T, adj, p, q, v, a, b, N, z, Woff, offway, row):
    way = T.way
    ends_way = [x for x in way if x not in (q,)]
    level = {x: (len(way)-1-i) % 2 for i, x in enumerate(way)}     # 0 low, 1 top
    off = {x: [c for c in T.kids[x] if c not in way and c not in (p, q)] for x in way if x != q}
    low = [x for x in off if level[x] == 0]; top = [x for x in off if level[x] == 1]
    def with_u(h):
        if h == p: return T, a, b
        T2 = Tree(adj, q, p, v); T2.root(); return T2, b, a
    def deep(h): return any(len(adj[c]) > 1 for c in adj[h] if c != z)
    if Woff:
        if any(off[x] for x in top):
            row('E1'); return lemmaS(T, a, b, N, {}, 'a')
        dp = [h for h in (p, q) if deep(h)]
        if dp:
            row('E2'); T2, a2, b2 = with_u(dp[0]); return lemmaS(T2, a2, b2, N, {}, 'a')
        dy = [(x, y) for x in low for y in off[x] if T.deep(y)]
        for x, y in dy:
            if any(w != y for w in Woff):
                row('E3'); return lemmaS(T, a, b, N, {x: [y]}, 'a')
        row('E4')
        if not (len(Woff) == 1 and len(dy) == 1 and dy[0][1] == Woff[0]): raise Fail('E4 description wrong')
        L, w = dy[0]; x = T.kids[w][0]
        push = [(L, c) for c in off[L] if c != w]
        # the other ends: even numbers of children (no node of W off the way)
        return rowFclass(T, a, b, N, z, 'E4', L, [w], w, x, push, off)
    # no node of W off the way
    many = [x for x in low if len(off[x]) >= 2]
    if many:
        row('F1'); L = many[0]; f, h = off[L][0], off[L][1]
        return rowFclass(T, a, b, N, z, 'F1', L, [f, h], f, h, [], off)
    dt = [(x, y) for x in top for y in off[x] if T.deep(y)]
    if dt:
        row('F2'); x, y = dt[0]
        return rowFclass(T, a, b, N, z, 'F2', y, T.kids[y][:2], T.kids[y][0], T.kids[y][1], [(x, y)], off)
    ka = int(T.W(p, a, b)); kb = int(T.W(q, a, b)); k = ka+kb
    one = [x for x in low if len(off[x]) == 1]
    if one:
        # i is known after the pushes at the other ends
        for L in one:
            push = odd_pushes(T, off, skip=[L])
            lab, M = ends(T, group_push(push), N); i = -lab[L]
            if i % 2 or k:
                row('F3'); f = off[L][0]
                return rowFclass(T, a, b, N, z, 'F3', L, [f], f, None, [], off)
    leaves = not any(T.deep(c) for x in off for c in off[x]) and not deep(p) and not deep(q)
    if k == 0 and leaves:
        row('F4'); push = [(x, c) for x in off for c in off[x]]
        T2, a2, b2 = (T, a, b) if a <= b else with_u(q)
        def build(core, ctx): core.put([(T2.p, z, core.P)], 'F4')
        return run_class(T2, a2, b2, N, dict(build=build, push_extra=push, kids_of={x: [] for x in off}, rownodes=[T2.p], P=lambda l, M: (M+1)//2, nofix=True))
    # F5 / F6
    withc = [x for x in top if off[x]]
    # "last": the farthest from v
    x = max(withc, key=way.index) if withc else None
    if k == 2 and not any(off[y] for y in low) and x is not None:
        lows_after = sum(1 for i in range(way.index(x)+1, len(way)-1) if level[way[i]] == 0)
        if lows_after % 2 == 0:
            row('F5'); return rowF5(T, a, b, N, x)
    row('F6')
    return rowF6(T, adj, p, q, v, a, b, N, z, off, top, low, k, with_u, deep)

def group_push(l):
    d = {}
    for x, c in l: d.setdefault(x, []).append(c)
    return d
def odd_pushes(T, off, skip):
    r = []
    for x in off:
        if x in skip: continue
        l = T.gr(off[x])[1]
        if l:
            assert len(l) == 1 and not T.lo(l[0])
            r.append((x, l[0]))
    return r

def rowFclass(T, a, b, N, z, kind, L, used, f, h, push_extra, off):
    p, q = T.p, T.q
    ka = int(T.W(p, a, b)); kb = int(T.W(q, a, b))
    # which pile goes on P
    want_in_W = kind != 'E4'
    if ka+kb == 1 and (ka == 1) != want_in_W:
        T2 = Tree(T.adj, q, p, T.v); T2.root(); T, p, q, a, b = T2, q, p, b, a
    rest = [c for c in (off[L] if L in off else T.kids[L]) if c not in used]
    if kind == 'E4': rest = []
    kids_of = {L: rest} if L in off else {}
    if kind == 'F2':
        x, y = push_extra[0]
        rx = [c for c in off[x] if c != y]
        kids_of = {x: rx}
    def P_of(lab, M):
        i = -lab[L]
        return M+1-(i if kind == 'F3' else 2*i)
    def build(core, ctx):
        P = core.P; i = -core.val[L]
        if kind == 'F3':
            core.put([(f, L, P-i), (p, z, P)], 'F3'); core.finish(f)
        elif kind == 'E4':
            core.put([(f, L, P-i), (h, f, P-2*i), (p, z, P)], 'E4')
            se, le = T.gr([c for c in T.kids[f] if c != h]); core.sets(se, core.val[f]); core.left(le, core.val[f]); core.finish(h)
        else:
            core.put([(f, L, P-i), (h, L, P-2*i), (p, z, P)], kind); core.finish(f); core.finish(h)
            if kind == 'F2':
                se, le = T.gr(rest); core.sets(se, core.val[L]); core.left(le, core.val[L])
    spec = dict(build=build, kids_of=kids_of, rownodes=list(used)+[p], push_extra=push_extra, P=P_of, nofix=True,
                nofinish=[L] if kind == 'F2' else [])
    return run_class(T, a, b, N, spec)

def rowF6(T, adj, p, q, v, a, b, N, z, off, top, low, k, with_u, deep):
    way = T.way
    def S(T2, a2, b2, pushes):
        """sum over W of the numbers, v on 0 (way, pushed nodes, piles)"""
        lab, M = ends(T2, pushes, N); lab = dict(lab); lab[T2.p] = 1
        return sum(lab[x]-lab[v] for x in lab if T2.W(x, a2, b2)) % 2
    tops = [c for x in top for c in off[x]]
    if k == 1:
        STATS['F6 k=1'] += 1
        for h in (p, q):
            T2, a2, b2 = with_u(h)
            if S(T2, a2, b2, {}) == 0: return lemmaS(T2, a2, b2, N, {}, 'b')
        raise Fail('F6 k=1: neither exchange gives an even sum')
    if k == 2:
        STATS['F6 k=2'] += 1
        if S(T, a, b, {}) == 0: return lemmaS(T, a, b, N, {}, 'b')
        for x in top:
            if not off[x]: continue
            push = {x: [off[x][0]]}
            if len(tops) >= 2 and S(T, a, b, push) == 0: return lemmaS(T, a, b, N, push, 'b')
        raise Fail('F6 k=2: no push')
    dp = [h for h in (p, q) if deep(h)]
    if dp:
        STATS['F6 k=0 deep pile'] += 1
        T2, a2, b2 = with_u(dp[0])
        for push in [{}]+[{x: [off[x][0]]} for x in off if off[x]]:
            if S(T2, a2, b2, push) == 0: return lemmaS(T2, a2, b2, N, push, 'b')
        raise Fail('F6 k=0 deep pile: no push')
    ys = [(x, y) for x in low for y in off[x] if T.deep(y)]
    if not ys: raise Fail('F6 k=0: nothing deep')
    x, y = ys[0]
    if S(T, a, b, {x: [y]}) == 0:
        STATS['F6 k=0 push y, even'] += 1; return lemmaS(T, a, b, N, {x: [y]}, 'b')
    for x2 in off:
        if x2 != x and off[x2]:
            push = {x: [y], x2: [off[x2][0]]}
            if S(T, a, b, push) == 0:
                STATS['F6 k=0 push y and another'] += 1; return lemmaS(T, a, b, N, push, 'b')
    if S(T, a, b, {}) == 0 and tops:
        STATS['F6 k=0 LAST sub-case'] += 1; return lemmaS(T, a, b, N, {}, 'b')
    raise Fail('F6 k=0: falls through')
