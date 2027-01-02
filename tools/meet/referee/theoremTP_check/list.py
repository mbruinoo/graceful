#!/usr/bin/env python3
"""Referee A's own program for the list of notes/zero_two_piles.md, section 6, written from the text only.
No random numbers. A free number is the first of a fixed sequence that avoids what is in use. Every labelling has all its
leaves written out and is tested from the edges alone.
usage: list.py n_min n_max [every] [part parts]   (all rests with n nodes, all places of p, q, v)"""
import sys, collections, itertools, networkx as nx
from deal import deal, test

class Fail(Exception): pass
STATS = collections.Counter()

# ------------------------------------------------------------------ tree with a way
class Tree:
    def __init__(s, adj, p, q, v):
        s.adj, s.p, s.q, s.v = adj, p, q, v
    def path(s, a, b):
        prev = {a: None}; st = [a]
        while st:
            x = st.pop()
            for y in s.adj[x]:
                if y not in prev: prev[y] = x; st.append(y)
        r = [b]
        while r[-1] != a: r.append(prev[r[-1]])
        return r[::-1]
    def root(s):
        """orient away from the way v..q"""
        s.way = s.path(s.v, s.q); s.par = {}; s.kids = {x: [] for x in s.adj}
        st = list(s.way); seen = set(s.way)
        for i in range(len(s.way)-1): s.par[s.way[i+1]] = s.way[i]
        while st:
            x = st.pop()
            for y in s.adj[x]:
                if y not in seen: seen.add(y); s.par[y] = x; s.kids[x].append(y); st.append(y)
        s.memo = {}
    def off(s, x, without=()): return [c for c in s.kids[x] if c not in without]
    def gr(s, ch):
        """group children (section 3): (sets, left over)"""
        key = tuple(ch)
        if key in s.memo: return s.memo[key]
        ones = [c for c in ch if not s.two(c)]; twos = [c for c in ch if s.two(c)]; sets = []
        ones.sort(key=lambda c: 0 if s.lo(c) else 1)
        if len(ones) % 2 and twos: sets.append(('21', twos.pop(0), ones.pop(0)))
        while len(twos) >= 3: sets.append(('222', twos.pop(), twos.pop(), twos.pop()))
        while len(ones) >= 2: sets.append(('11', ones.pop(0), ones.pop(0)))
        left = []
        if ones:
            o = ones[0]; l = s.lo(o)
            if not l: left = [o]
            elif len(l) == 1: sets.append(('r4', o, l[0]))
            else: sets.append(('r5', o, l[0], l[1]))
        left += twos
        s.memo[key] = (sets, left); return sets, left
    def lo(s, c): return s.gr(s.kids[c])[1]
    def two(s, c):
        l = s.lo(c); return len(l) == 1 and not s.lo(l[0])
    def deep(s, c): return bool(s.kids[c])
    def below(s, x):
        for c in s.kids[x]:
            yield c; yield from s.below(c)
    def W(s, x, a, b):
        d = len(s.adj[x]) + (a if x == s.p else 0) + (b if x == s.q else 0)
        return d % 2 == 0

def ends(T, pushes, N):
    """coordinates of the way and the pushed nodes; q is 0"""
    way = T.way; m = len(way)-1
    cnt = m+1 + sum(len(l) for l in pushes.values()); M = N+1-cnt
    nxt = [0, M+1]; lab = {}
    def take(side, x):
        lab[x] = nxt[side]; nxt[side] += -1 if side == 0 else 1
    for i in range(m, -1, -1):
        side = (m-i) % 2; take(side, way[i])
        for c in pushes.get(way[i], []): take(1-side, c)
    return lab, M

# ------------------------------------------------------------------ class rows
class Core:
    def __init__(s, T, lab, M, P, bit, plan):
        s.T, s.M, s.P, s.bit, s.plan = T, M, P, bit, plan
        s.strict = True; s.val = dict(lab); s.nums = set(); s.lens = set(); s.cls = set(); s.edges = set(); s.seq = 0
    def R(s, x): return x % s.P
    def cl(s, x): return min(x % s.P, -x % s.P)
    def try_put(s, items, fresh):
        """items: (node, parent, number). All or nothing."""
        nm, ln, vals = set(), set(), {}
        for x, par, n in items:
            vals[x] = n
            if x == s.plan.get('ah') and not (n % 4 == 0 and n % 5 == 0 and (n+s.P) % 3 == 0): return False
            pv = vals[par] if par in vals else s.val[par]; l = abs(n-pv)
            if not (1 <= n <= s.M) or n in s.nums or n in nm: return False
            if not (1 <= l <= s.M) or l in s.lens or l in ln: return False
            if s.P % 2 == 0 and (2*n % (2*s.P) == s.P or 2*l % (2*s.P) == s.P): return False
            if fresh and n < s.P and s.cl(n) in s.cls: return False
            if fresh and (s.cl(n) <= 3*len(s.T.adj) or (s.strict and s.cl(l) <= 3*len(s.T.adj) and l != s.P)): return False      # free numbers keep off the constants
            nm.add(n); ln.add(l)
        s.nums |= nm; s.lens |= ln; s.val.update(vals); s.cls |= {s.cl(n) for n in nm}
        s.edges |= {x for x, _, _ in items}
        return True
    def put(s, items, why='fixed'):
        if not s.try_put(items, False): raise Fail(why+' number clash %r' % [(n) for _, _, n in items])
    def free(s, make, ok=lambda x: True):
        s.seq += 1                       # one stream per call, so that what is not the deciding piece is numbered the same for both signs
        for k in range(12000):
            s.strict = k < 6000
            x = int(((s.seq*1009+k)*0.6180339887498949 % 1)*(s.P-2))+1
            if not ok(x): continue
            if s.try_put(make(x), True): return x
        raise Fail('no free number')
    def half(s, G, opt=0):
        P = s.P; g = G % P
        if P % 2: return g*(P+1)//2 % P
        if g % 2: raise Fail('half of an odd class, P even')
        return [g//2, (g+P)//2][opt % 2]
    def div(s, G, num, den):
        return G*num*pow(den, -1, s.P) % s.P
    def par(s, x): return s.T.par[x]

    def finish(s, c, handled=False):
        T = s.T; sets, left = T.gr(T.kids[c]); s.sets(sets, s.val[c])
        if not handled: s.left(left, s.val[c], c)
    def sets(s, sets, G):
        T = s.T; R = s.R; pa = s.par
        for S in sets:
            k = S[0]; dec = s.plan.get('group') == S
            if k == '11':
                _, a, b = S
                s.free(lambda x: [(a, pa(a), x), (b, pa(b), R(G-x))])
                s.finish(a); s.finish(b)
            elif k == '21':
                _, t, o = S; h = T.lo(t)[0]
                ok = (lambda x: R(2*x) % 2 == s.bit) if dec else (lambda x: True)
                s.free(lambda x: [(t, pa(t), R(2*x)), (h, t, x), (o, pa(o), R(G-2*x))], ok)
                s.finish(t, True); s.finish(h); s.finish(o)
            elif k == '222':
                _, t1, t2, t3 = S; h1, h2, h3 = [T.lo(t)[0] for t in (t1, t2, t3)]
                Y = lambda x: (x*7919+12345) % s.P
                ok = (lambda x: (R(2*x)+Y(x)+R(G-Y(x))) % 2 == s.bit) if dec else (lambda x: True)
                def mk(x):
                    y = Y(x)
                    return [(t1, pa(t1), R(2*x)), (h1, t1, x), (t2, pa(t2), y), (h2, t2, R(y-2*x)), (t3, pa(t3), R(G-y)), (h3, t3, R(G-2*x))]
                s.free(mk, ok)
                for t in (t1, t2, t3): s.finish(t, True)
                for h in (h1, h2, h3): s.finish(h)
            elif k == 'r4':
                _, o, h = S; g = T.lo(h)[0]
                ok = (lambda x: (x > R(G)) == bool(s.bit)) if dec else (lambda x: True)
                s.free(lambda x: [(o, pa(o), x), (h, o, R(G-x)), (g, h, R(G-2*x))], ok)
                s.finish(o, True); s.finish(h, True); s.finish(g)
            else:
                _, o, h1, h2 = S; g1, g2 = T.lo(h1)[0], T.lo(h2)[0]
                ok = (lambda x: (x > R(G)) == bool(s.bit)) if dec else (lambda x: True)
                s.free(lambda x: [(o, pa(o), R(2*x)), (h1, o, x), (g1, h1, R(2*x-G)), (h2, o, R(x-G)), (g2, h2, R(-x-G))], ok)
                s.finish(o, True); s.finish(h1, True); s.finish(h2, True); s.finish(g1); s.finish(g2)
    def left(s, left, G, owner=None):
        """left over at a number of class G"""
        T = s.T; R = s.R; pa = s.par
        if not left: return
        if len(left) == 1 and not T.lo(left[0]):
            o = left[0]
            for opt in (0, 1):
                if s.try_put([(o, pa(o), s.half(G, opt))], False): break
            else: raise Fail('half clash')
            s.finish(o); return
        dec = owner is not None and owner == s.plan.get('ah')
        hs = [(h, T.lo(h)[0]) for h in left]
        if len(left) == 1:
            h, g = hs[0]; P = s.P
            opts = []
            if P % 3: opts.append((s.div(G, 1, 3), s.div(G, 2, 3)))
            opts.append((R(-G), R(-2*G)))
            if P % 2: opts.append((s.div(G, 1, 2), s.div(G, 1, 4)))
            elif R(G) % 4 == 0: opts.append((R(G)//2, R(G)//4))
            if dec:     # thirds: sign 1, halves: sign 0 (number of h is a free residue class mod 60)
                opts = [((G+P)//3, 2*(G+P)//3 % P)] if s.bit else [(G//2, G//4)]
            for m, n in opts:
                if s.try_put([(h, pa(h), m), (g, h, n)], False): break
            else: raise Fail('one 2: clash')
        else:
            (h1, g1), (h2, g2) = hs
            if dec and s.bit:
                opts = [[((G+s.P)//3, 2*(G+s.P)//3 % s.P), (G//2, G//4)]]
            else:
                opts = [[(s.div(G, 3, 5), s.div(G, 2, 5)), (s.div(G, 1, 5), s.div(G, 4, 5))]]
            for (m1, n1), (m2, n2) in opts:
                if s.try_put([(h1, pa(h1), m1), (g1, h1, n1), (h2, pa(h2), m2), (g2, h2, n2)], False): break
            else: raise Fail('two 2s: clash')
        for h, g in hs: s.finish(h, True); s.finish(g)
    def atpile(s, c):
        """a child of a pile: free"""
        T = s.T; pa = s.par
        if T.two(c):
            h = T.lo(c)[0]
            s.free(lambda x: [(c, pa(c), s.R(2*x)), (h, c, x)]); s.finish(c, True); s.finish(h)
        else:
            ah = s.plan.get('ah') == c
            ok = lambda x: True
            if ah: ok = lambda x: x % 4 == 0 and x % 5 == 0 and (x+s.P) % 3 == 0
            if ah: s.seq_step = 1
            s.free(lambda x: [(c, pa(c), x)], ok); s.sets(T.gr(T.kids[c])[0], s.val[c]); s.left(T.lo(c), s.val[c], c)

def pick_P(M, Tm, even, j=0, tries=4000):
    P = M+1-Tm
    for _ in range(tries):
        if (P % 2 == 0) == even and P % 3 and P % 5 and (j % 3 == 0 or P % 3 == j % 3) and (j != 3 or P % 4 == 3): return P
        P -= 1
    raise Fail('no P')

def finalize(T, val, M, piles_at, a, b, N):
    """piles_at: {pile node: number}; deals the leaves, tests from the edges"""
    (x0, n0), (x1, n1) = [(x, piles_at[x]) for x in piles_at]
    counts = {T.p: a, T.q: b}
    used = {val[x] for x in val if 1 <= val[x] <= M}
    lens = set()
    for x, par in T.par.items():
        l = abs(val[x]-val[par])
        if 1 <= l <= M:
            if l in lens: raise Fail('core lengths clash')
            lens.add(l)
    got = deal(used, lens, M, [(n0, counts[x0]), (n1, counts[x1])])
    if got is None: raise Fail('leaves cannot be dealt')
    lab = dict(val); edges = [(x, par) for x, par in T.par.items()]
    for k, (x, i) in enumerate(got):
        lab[('leaf', k)] = x; edges.append((('leaf', k), [x0, x1][i]))
    mn = min(lab.values()); lab = {x: y-mn for x, y in lab.items()}
    if lab[T.v] != 0: lab = {x: N-y for x, y in lab.items()}
    e = test(edges, lab, T.v, N)
    if e: raise Fail('test: '+e)

# ------------------------------------------------------------------ the class-row builder
def class_row(T, a, b, N, row, treated=(), kids_of=None, rownodes=(), c3=None):
    """generic part: pushes at the ends, section 4, numbering. `row` does the row's own nodes.
    treated: way nodes whose children the row groups itself. kids_of: {node: children list to use at that end}"""
    kids_of = dict(kids_of or {}); way = T.way
    rownodes = set(rownodes)
    pushes = {}; awk = []
    endlist = [x for x in way if x != T.q and x != T.p and x not in treated]
    K = {x: kids_of.get(x, [c for c in T.kids[x] if c not in rownodes and c != T.p]) for x in endlist}
    level = {x: (len(way)-1-way.index(x)) % 2 for x in endlist}
    for x in endlist:
        left = T.gr(K[x])[1]
        if len(left) == 1 and not T.lo(left[0]):
            pushes.setdefault(x, []).append(left[0]); K[x] = [c for c in K[x] if c != left[0]]
        elif left and level[x] == 0: awk.append(x)
    return pushes, K, awk, level

def run_class(T, a, b, N, spec):
    """spec: dict with keys treated, kids_of, rownodes, build(core, ctx), needT, even, push_extra"""
    treated = spec.get('treated', ()); way = T.way
    pushes, K, awk, level = class_row(T, a, b, N, None, treated, spec.get('kids_of'), spec.get('rownodes', ()))
    for x, c in spec.get('push_extra', []):
        pushes.setdefault(x, []).append(c)
    nofinish = set(spec.get('nofinish', ()))
    if spec.get('pushall'):
        for x in awk:
            for y in T.lo_list(K[x]): pushes.setdefault(x, []).append(y); K[x] = [c for c in K[x] if c != y]
    Podd = bool(awk) or spec.get('odd', False); plan = {}; j = 0
    ah_kids = []
    if awk and not spec.get('nofix'):
        ys = [(x, y) for x in awk for y in T.lo_list(K[x])]
        case1 = [(x, y) for x, y in ys if not any(T.two(d) for d in T.below(y))]
        keep = None
        if case1: keep = case1[0]
        for x, y in ys:
            if (x, y) != keep:
                pushes.setdefault(x, []).append(y); K[x] = [c for c in K[x] if c != y]
        if not case1:
            depth = {}
            def walk(x, d):
                for c in T.kids[x]: depth[c] = d+1; walk(c, d+1)
            for x, y in ys: walk(y, 0)
            twos = [d for d in depth if T.two(d)]; top = max(depth[d] for d in twos)
            deepest = [d for d in twos if depth[d] == top]
            def sets_at(u): return T.gr(T.kids[u])
            # x in a group at u
            for d in deepest:
                u = T.par[d]; sets, left = sets_at(u)
                G = [S for S in sets if (S[0] == '21' and S[1] == d) or (S[0] == '222' and d in S[1:])]
                if G: plan = {'group': G[0]}; STATS['s4 group']+=1; break
            else:
                for d in deepest:
                    u = T.par[d]
                    lead = [S for S in sets_at(T.par[u])[0] if S[0] in ('r4', 'r5') and S[1] == u]
                    if d in sets_at(u)[1] and not lead: plan = {'ah': u}; STATS['s4 thirds/halves']+=1; break
                else:
                    u = T.par[deepest[0]]
                    lead = [S for S in sets_at(T.par[u])[0] if S[0] in ('r4', 'r5') and S[1] == u]
                    if not lead: raise Fail('s4: no role')
                    plan = {'group': lead[0]}; STATS['s4 row four/five']+=1
        else:
            plan = {'AB': keep}; STATS['s4 A/B']+=1
            K[keep[0]] = [c for c in K[keep[0]] if c != keep[1]]
    lab, M = ends(T, pushes, N)
    if plan.get('AB'): j = -lab[plan['AB'][0]]
    n = len(T.adj)
    last = None
    for bit in (0, 1):
        for Tm, cshift, off in ((60*n, 0, 0), (60*n+37, 2, 0), (90*n+11, 4, 0), (60*n, 0, 1), (60*n+37, 2, 2), (90*n+11, 4, 3)):
            try:
                if spec.get('P'): P = spec['P'](lab, M)
                else: P = pick_P(M, Tm, not Podd, j if plan.get('AB') else 0)
                core = Core(T, lab, M, P, bit, plan); core.seq = off*5003
                spec['build'](core, {'lab': lab, 'M': M, 'P': P, 'cshift': cshift, 'Podd': Podd, 'Tm': M+1-P, 'bit': bit, 'K': K})
                # the pushed nodes and the way nodes' own children
                for x in list(K):
                    sets, left = T.gr(K[x]); G = core.val[x]
                    if plan.get('AB') and plan['AB'][0] == x:
                        y = plan['AB'][1]; y1 = T.lo(y)[0]
                        if bit == 1: v1, v2 = j, 2*j                       # B: sign 0
                        elif j == 3 and spec.get('c3j3'): v1 = (P-3)//2; v2 = v1//2
                        elif j % 3: v1 = (P-j)//3; v2 = 2*(P-j)//3
                        else: v1 = (-j//3) % P; v2 = (-2*j//3) % P
                        core.sets(sets, G)
                        core.put([(y, x, v1), (y1, y, v2)], 'A/B'); core.finish(y, True); core.finish(y1)
                    else:
                        core.sets(sets, G); core.left(left, G, x)
                for x, l in pushes.items():
                    for c in l:
                        if c not in nofinish: core.finish(c)
                for c in [c for c in T.kids[T.q] if c not in spec.get('rownodes', ()) and c != T.p]: core.atpile(c)
                if T.p not in way:
                    for c in [c for c in T.kids[T.p] if c not in spec.get('rownodes', ())]: core.atpile(c)
                if set(T.adj) - set(core.val): raise Fail('unnumbered nodes')
                finalize(T, core.val, M, {T.q: core.val[T.q], T.p: core.val[T.p]}, a, b, N)
                if cshift or off: STATS['a later free number / T needed']+=1
                return
            except Fail as e:
                last = e
                if spec.get('P'): break
    raise last

def lo_list(T, ch): return T.gr(ch)[1]
Tree.lo_list = lo_list
