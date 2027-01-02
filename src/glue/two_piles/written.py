#!/usr/bin/env python3
"""The list of notes/zero_two_piles.md carried out AS WRITTEN: nothing is ever tried a second time. One pass; a clash anywhere is an error of the page.
Where the page says "any" (which child, which pile, a free number), one is drawn, once; a free number is the first one, from a random start,
that avoids the numbers and classes already in use. Parity is decided by section 4, never by luck.
Piles may be huge (10^40 leaves): the leaves are then not written down; tested are the criteria of sections 3, 5 and 7, on the nodes of the rest.
usage: written.py all n [part parts] | written.py ways|random|odd|even trees seed | written.py full trees seed (class rows, every leaf written down)"""
import sys, random, collections, itertools
import core, two_piles as tp
from core import Tree, Classes, Ends, FORM, flat, test
class Wrong(Exception): pass
FULL = [False]; CERT = collections.Counter()

# ---------------------------------------------------------------- class rows
def below(t, y):
    r = []; st = [(c, 1) for c in t.ch[y]]
    while st: x, d = st.pop(); r.append((d, x)); st += [(c, d+1) for c in t.ch[x]]
    return r
def exchange(t, Q, left, awk, kind, start):
    """section 4: which 2 decides the parity"""
    if kind == 'mirror' and (len(Q)-1) % 2 == 0: return {'role': 'z'}
    ys = [y[0] for i in awk for y in left[i]]
    for y in ys:
        if not any(t.two(x) for d, x in below(t, y)): return {'role': 'AB', 'stay': y}
    B = [(d, x) for y in ys for d, x in [(len(t.up(x, {y})[0]), x) for _, x in below(t, y)] if t.two(x)]; top = max(d for d, x in B); side = None
    for d, x in B:                                                       # the deepest 2s: nothing below the deciding piece has a sign of its own
        if d < top: continue
        u = t.par[x]
        for G in t.groups[u]:
            if x in flat(G[1:]):
                if G[0] not in ('12', '222'): raise Wrong('2 in a group of another kind')
                return {'role': 'group', 'at': u, 'G': G}
        lead = [G for G in t.groups[t.par[u]] if G[0] in ('1+1', '1+2') and G[1] == u]
        if lead: side = {'role': 'side', 'at': t.par[u], 'G': lead[0]}
        else: return {'role': 'AH', 'at': u}
    if side: return side
    raise Wrong('no role')
def pick(t, M, odd, plan, j):
    """P: even or odd, prime to 15; with j: P = j mod 3 if 3 does not divide j, and P = 3 mod 4 (used for j = 3)"""
    n = t.n; P = M+1-random.randrange(4000*n, 8000*n)
    while (P % 2 == 1) != odd or P % 3 == 0 or P % 5 == 0 or j % 3 and P % 3 != j % 3 or j and P % 4 != 3: P -= 1
    return P
def span(t, a, b):
    n = t.n
    return random.randrange(4000*n, 8000*n) if (a, b) == (40, 80) else random.randrange(40*n, 80*n) if (a, b) == (2, 15) else random.randrange(2*n, 20*n)

class Strict(Classes):
    exchange = None
    def need(s, c, why):
        if not c: raise Wrong(why)
    def fill(s, merged=(), how=None, sure=False):
        t, P = s.t, s.P; seen = {x for m in merged for x in m}; X = s.exchange or {'role': None}; role = X['role']
        todo = [list(m) for m in merged]+[[x] for x in s.num if x not in seen]; used = set(s.num.values()); cls = {min(a % P, -a % P) for a in used}; late = []
        s.need(len(used) == len(s.num), 'core numbers')
        def draw(n_free, rule, ok=lambda r, x: True, near=None):
            """the first free numbers that keep classes apart; rule gives the residues"""
            x, y = s.rnd.randrange(1, P), s.rnd.randrange(1, P)
            for k in range(500*t.n+500):
                r = [a % P for a in rule((near[k % 2] if near else x)+k, y)]; c = [min(a, P-a) for a in r]
                if 0 not in r and all(2*a != P for a in r) and len(set(c)) == len(c) and not cls & set(c) and ok(r, x): return r
                if k % 50 == 49: y = s.rnd.randrange(1, P); x = s.rnd.randrange(1, P)      # the two sides of P/2 must both be seen
            raise Wrong('no free number')
        def setn(ns, rs):
            for x, r in zip(ns, rs):
                a = r % P; s.need(a and a not in used, 'number taken'); used.add(a); s.num[x] = a; cls.add(min(a, P-a))
        want = lambda u: role == 'AH' and u == X['at']
        def good(a, two): return a % 4 == 0 and (a+P) % 3 == 0 and (not two or a % 5 == 0)       # A has sign 1, H sign 0
        def group(G, g, ok=lambda r, x: True, near=None):
            ns = flat(G[1:]); rule = lambda x, y: FORM[G[0]](g, x, y); i = next((i for i, u in enumerate(ns) if want(u)), None)
            if i is not None:
                two = len(t.rest[ns[i]]) == 2; old = ok; ok = lambda r, x: old(r, x) and good(r[i], two)
            setn(ns, draw(2, rule, ok, near)); return ns
        def serve(m):
            g = s.num[m[0]] % P; s.need(all(s.num[x] % P == g for x in m), 'merged'); K = [y for x in m for y in s.off(x)]
            if not K: return
            if g == 0:
                for y in K:
                    if t.two(y): setn([y, t.rest[y][0]], draw(1, lambda x, z: [2*x, x])); todo.extend([[y], [t.rest[y][0]]])
                    else: setn([y], draw(1, lambda x, z: [x])); todo.append([y])
                return
            stay = [y for y in K if role == 'AB' and y == X['stay']]; K = [y for y in K if y not in stay]; G, L = t.plan(K)
            if stay: late.append(('AB', stay[0], g)); s.need(not L, 'left over beside y')
            for a in G:
                if role in ('group', 'side') and m == [X['at']] and a == X['G']: late.append((role, a, g)); continue
                todo.extend([y] for y in group(a, g))
            if L:
                if want(m[0]): late.append(('AH', L, g)); return
                ns = flat(L); setn(ns, [s.frac(g, 1, 2)] if len(ns) == 1 else [s.frac(g, 1, 3), s.frac(g, 2, 3)] if len(ns) == 2 else [s.frac(g, k, 5) for k in (3, 2, 1, 4)]); todo.extend([y] for y in ns)
        while todo: serve(todo.pop())
        if role: CERT['sign decided by '+role] += 1
        if role and role != 'z':
            s.need(len(late) == 1, 'one place for the exchange'); kind, a, g = late[0]; rest = s.sign()
            other = (t.size[s.p]-rest) % 2                                # the sign that is wanted from the last piece
            def sgn(ns, rs):
                k = len(s.num); s.num.update({x: r % P for x, r in zip(ns, rs)}); z = s.sign(); [s.num.pop(x) for x in ns]; return (z-rest) % 2
            if kind == 'AB':
                j = -(g-P); ns = [a, t.rest[a][0]]; s.need(0 < j < 200*t.n, 'j'); A = [s.frac(g, 1, 3), s.frac(g, 2, 3)]; inside = {min(a % P, -a % P) for a in list(s.num.values())+[abs(s.num[x]-s.num[z]) for x, z in t.E if x in s.num and z in s.num] if 0 < a <= s.M}; clash = [r for r in A if min(r % P, -r % P) in inside]
                if clash: s.need(j == 3, 'only j = 3'); A = [s.frac(g, 1, 2), s.frac(g, 1, 4)]
                rs = A if other else [-g, -2*g]; s.need(not any(min(r % P, -r % P) in inside for r in rs), 'constant taken'); s.need(sgn(ns, rs) == other, 'sign AB'); setn(ns, rs)
            elif kind == 'AH':
                ns = flat(a); f = s.frac
                if len(ns) == 2: rs = [f(g, 1, 3), f(g, 2, 3)] if other else [f(g, 1, 2), f(g, 1, 4)]
                else: rs = [f(g, 1, 3), f(g, 2, 3), f(g, 1, 2), f(g, 1, 4)] if other else [f(g, k, 5) for k in (3, 2, 1, 4)]
                s.need(sgn(ns, rs) == other, 'sign AH'); setn(ns, rs)
            elif kind == 'side':                                         # the two sides of g are looked at in turn
                ns = group(a, g, lambda r, x: sgn(flat(a[1:]), r) == other, (g//5+1, g+(P-g)//5))
            else: ns = group(a, g, lambda r, x: sgn(flat(a[1:]), r) == other)
            todo = [[y] for y in ns]; s.need(not any(t.two(y) and y not in ns for x in ns for d, y in below(t, x)), 'a 2 below the last piece')
            while todo: serve(todo.pop())
        if role == 'z' and (s.sign()-t.size[s.p]) % 2: s.num[X['z']] += P
        s.need(len(s.num) == t.n, 'forgotten')
        if FULL[0]: return s.leaves(True)
        s.check(); return s.num, None
    def deals(s):
        """for each class in use the possible numbers of leaves at p"""
        t, P, M = s.t, s.P, s.M; num = s.num; nn = [a for a in num.values() if 0 < a <= M]; ll = [l for l in (abs(num[a]-num[b]) for a, b in t.E if a in num and b in num) if l <= M]
        s.need(len(set(nn)) == len(nn) and len(set(ll)) == len(ll) and 0 not in ll, 'same number or length twice'); res = []; by = collections.defaultdict(lambda: ([], []))
        for i, L in enumerate((nn, ll)):
            for a in L: by[min(a % P, -a % P)][i].append(a)
        for c, (N_, L_) in by.items():
            R = {a for a in (c, P-c, P+c, 2*P-c) if 0 < a <= M}; ns = sorted(R-set(N_)); ls = R-set(L_)
            if c == 0: s.need(P in L_, 'length P'); continue
            s.need(len(ns) == len(ls), 'class not balanced'); ks = set()
            for pick in itertools.product((0, 1), repeat=len(ns)):
                if {abs(x-P) if k else x for x, k in zip(ns, pick)} == ls: ks.add(sum(pick))
            s.need(ks, 'class can not be dealt'); res.append((c, ks))
        return res
    def sign(s):
        try: r = s.deals()
        except Wrong:                                                    # before the last piece is placed a class may be open (never at the end)
            raise
        s.need(all(len({k % 2 for k in ks}) == 1 for c, ks in r), 'sign not fixed'); return sum(min(ks) for c, ks in r) % 2
    def check(s):
        d = s.deals(); a = s.t.size[s.p]; lo = sum(min(k) for c, k in d); free = (s.P-1)//2-len(d)+(0 if s.P % 2 else 0); half = s.P % 2 == 0 and s.P//2 not in [c for c, k in d]
        s.need(half or (a-lo) % 2 == 0, 'parity'); s.need(lo <= a <= lo+2*free+half, 'size of p')

# ---------------------------------------------------------------- steps of one (section 5)
def shift1(t, rnd, Q, push, zero, one):
    push = dict(push); push[len(Q)-1] = push.get(len(Q)-1, [])+[zero]; E = Ends(t, Q+[one], push, 1); M = E.M; n = t.n; u = one
    off = {x: [y for y in t.ch[x] if y not in E.num] for x in range(n)}; beta = M-1-t.size[u]; W1 = min(t.size.values())//(100*n); K = 1000*n
    top = [(y, x) for x in E.top for y in off[x]]; free = {}; par = {}; sg = {}; dl = {}; order = []         # free places; signs and even parts of delta
    if top: y0 = rnd.choice(top); rest = [a for a in top if a != y0]; tn, tg = y0
    else:
        deep = [c for c in off[u] if off[c]]; c = rnd.choice(deep); free[c] = M-rnd.randrange(2, W1); order.append(c); tn = rnd.choice(off[c]); tg = c; rest = [(y, c) for y in off[c] if y != tn]
    order.append(tn); tt = [None]
    def place(exact=None):
        """all numbers, from the ends inwards; t from the sum"""
        num = dict(E.num); t0 = exact
        for x in order:
            if x in free: num[x] = free[x]
            elif x == tn:
                if t0 is None:
                    S = sum(-(-E.num[t.par[y]]) if E.num[t.par[y]] < 0 else E.num[t.par[y]] for y in free)+sum(sg[y]*dl[y] for y in dl)
                    t0 = (num[tg]+beta-S)//2
                num[x] = t0
            else: g = num[t.par[x]]; num[x] = (g+sg[x]*(dl[x]+g % 2))//2
        return num
    def ends(num): return [(num[y], y) for y in order]+[(abs(num[y]-num[t.par[y]]), y) for y in order]
    def beta_at(num, h): return 1-sum(a > h for a in (num[y] for y in order))+sum(abs(num[y]-num[t.par[y]]) > h for y in order)
    def halves(num, skip=()): return [num[x]/2 if num[x] < 2**50 else num[x]//2 for x in order if off[x] and any(y not in order for y in off[x]) and x not in skip]
    def apart(num, mu, skip=()):
        H = halves(num, skip); S = [a for a, y in ends(num)]+[0, M]
        return all(abs(h-a) > mu for h in H for a in S) and all(abs(h-k) > mu for i, h in enumerate(H) for k in H[:i])
    def mine(num, y, mu):
        """only what is new with y: its ends against all halves, its half against all ends and halves"""
        H = {x: num[x]//2 for x in order if off[x] and x != y and any(c not in order for c in off[x])}; a = num[y]; b = abs(a-num[t.par[y]]); h = a//2
        return all(abs(k-e) > mu for k in H.values() for e in (a, b)) and (not off[y] or all(abs(h-e) > mu for e in [e for e, z in ends(num)]+list(H.values())))
    w = W1; num = place()
    def nest(pairs, w):
        """children of one node, or of the top nodes: delta falling, signs in turn"""
        nonlocal num
        if not pairs: return
        sign = 1 if beta_at(num, num[pairs[0][1]]//2) == 1 else -1
        if beta_at(num, num[pairs[0][1]]//2) not in (0, 1): raise Wrong('beta')
        for i, (y, x) in enumerate(pairs):
            hi = w//8**i; order.append(y); sg[y] = sign; sign = -sign
            for k in range(64*n):
                dl[y] = (hi-(hi//2)*k//(64*n))//2*2; num = place()
                if apart(num, hi//K, (x,) if i < len(pairs)-1 else ()): break
            else: raise Wrong('no delta')
    nest(rest, w); w //= K*8**len(rest)
    for x in E.low:                                                      # free places: for u outside the stretch of t, for the others inside
        for y in off[x]:
            lo, hi = sorted((num[tn], abs(num[tg]-num[tn])))
            if x == u: lo, hi = (hi, M) if M-hi > lo else (0, lo)
            if y in free: continue
            order.append(y); L = hi-lo
            for k in range(200*n):
                free[y] = lo+1+rnd.randrange(L-1); num = place(); a = num[y]; b = abs(a-num[x]); others = [e for e, z in ends(num) if z != y]
                if all(abs(a-e) > W1//K for e in others) and not any(min(a, b) <= e <= max(a, b) for e in others) and beta_at({**num}, a+n) == (1 if x == u else 0) and lo+n < a < hi-n and mine(num, y, W1//K**2): break
            else: raise Wrong('no free place')
    w = min(w, W1//K**2)
    # the nodes inside: t first
    todo = [tn]+[x for x in order if x != tn]; done = set()
    while todo:
        x = todo.pop(0)
        if x in done: continue
        done.add(x); C = [y for y in off[x] if y not in order]
        if t.W and x in t.W: C.sort(key=lambda y: 0)
        nest([(y, x) for y in C], w//2)
        if x != tn or C: w //= K*8**len(C)
        todo += C
    # exact values
    inside = [x for x in order if x in t.W]
    if inside:
        ww = next(x for x in reversed(order) if x in t.W and not any(y in t.W for d, y in below(t, x))); s0 = next(y for y in order if t.par[y] == ww and (y in sg or y == tn))
        if s0 == tn:                                                     # w = c, the parent of the tuner: t takes up the sum, c gives the parity
            if ww != tg: raise Wrong('t below w')
            for again in (0, 1):
                num = place()
                if sum(num[y]-abs(num[y]-num[t.par[y]]) for y in order) == beta: break
                if again: raise Wrong('parity c')
                free[tg] -= 1
        T = num[tn]
        for again in (0, 1) if s0 != tn else ():
            num = place(T); err = beta-sum(num[y]-abs(num[y]-num[t.par[y]]) for y in order); new = dl[s0]+num[ww] % 2+sg[s0]*err
            if (new-num[ww]) % 2 == 0: break
            if again: raise Wrong('parity')
            if ww == tn: T += 1
            elif ww in free: free[ww] += 1
            else: dl[ww] += 2
        if s0 != tn: dl[s0] = new-num[ww] % 2; num = place(T)
    else:                                                                # all counts even: the sum moves only with t
        num = place(); err = beta-sum(num[y]-abs(num[y]-num[t.par[y]]) for y in order)
        if err % 2: raise Wrong('parity of the sum (case b)')
        num = place(num[tn]+err//2)
    # the criterion
    a = sorted((num[y] for y in order), reverse=True); b = sorted((abs(num[y]-num[t.par[y]]) for y in order), reverse=True)
    if len(num) < n: raise Wrong('forgotten')
    if not (M >= a[0] and b[-1] >= 1 and a[-1] >= 2 and b[0] < M and all(x > y for x, y in zip(a, b)) and all(x >= y for x, y in zip(b, a[1:]))): raise Wrong('criterion')
    if sum(a)-sum(b) != beta: raise Wrong('sum')
    CERT['steps'] += 1; return num, None

def shift2(t, rnd, Q, push, zero, two, f):
    E = Ends(t, Q+[zero], push); num = dict(E.num); num[two] = 2; M = E.M; Z = M+1; g = num[t.par[f]]; n = t.n; mu = min(t.size.values())//4**(n+2)//n
    if Z % 2 == 0 or g % 2 == 0: raise Wrong('z must be odd')
    off = lambda x: [y for y in t.ch[x] if y not in num and y != f]; h = g-((Z+g)//2-t.size[two]); S = {0}; todo = []; K = 50*n
    def ok(a, d): return all(abs(a-e) > mu//K**0//8**0 and abs(a-2*h) > mu and abs(a-h) > mu for e in S) if d == 0 else all(abs(a-e) > mu//(50*n) for e in S) and abs(a-2*h) > mu//(50*n) and abs(a-h) > mu//(50*n)
    for x, lo, hi in ((zero, h, M), (two, 0, h)):
        for y in off(x):
            for _ in range(200*n):
                a = 2*rnd.randrange(lo//2+2, hi//2)
                if ok(a, 1): break
            else: raise Wrong('no place')
            num[y] = a; S |= {a}; todo.append(y)
    while todo:
        x = todo.pop(0); C = off(x)
        if len(C) % 2: raise Wrong('odd branch')
        for y, y2 in zip(C[::2], C[1::2]):
            for _ in range(2000*n):
                a = 2*rnd.randrange(1, num[x]//2+1); b = num[x]-a
                if (a > h) == (b > h) and ok(a, 1) and ok(b, 1) and abs(a-b) > mu//(50*n): break
            else: raise Wrong('no pair')
            b += 2*(a < h); num[y], num[y2] = a, b; S |= {a, b}; todo += [y, y2]
    ev = [y for y in num if y not in E.num and y != two]; r = sum(num[y] < h for y in ev); A = t.size[two]; F = (Z+g)//2-2-r-A; one = 1-F % 2; F += one; num[f] = F; h = g-F
    if len(num) < n: raise Wrong('forgotten')
    N1 = {num[y] for y in ev}; L1 = {abs(num[y]-num[t.par[y]]) for y in ev}
    if len(N1) != len(ev) or len(L1) != len(ev) or {a for a in N1 if a > h} != {l for l in L1 if l >= h} or {a-2 for a in N1 if a < h} != {l for l in L1 if l < h} or h in N1 | L1 or any(a % 2 for a in N1) or not 1 < F < Z-2 or not all(2 < a <= M for a in N1): raise Wrong('steps of two')
    if (Z-F-2)//2+(h-2)//2-r+one != A: raise Wrong('count two')
    CERT['two'] += 1; return num, None

def near(t, rnd, q, p, z):
    """row B4: p = origin of its own branches; children on multiples of a power of 2; a number is chosen together with all halves it forces"""
    h = {}; X = t.N-2-t.size[q]-sum(y != z for y in t.ch[q]); num = {p: 0}
    for a in reversed(t.order): h[a] = 1+max([h[b] for b in t.ch[a]], default=-1)
    used = {0}
    def chain(x, a):
        r = [(x, a)]
        while len(t.ch[x]) % 2: x = t.ch[x][-1]; a //= 2; r.append((x, a))
        return r
    todo = [p]
    while todo:
        x = todo.pop(0); g = num[x]; C = list(t.ch[x]); C = C[:-1] if x != p and len(C) % 2 else C
        for pr in ([(y,) for y in C] if x == p else list(zip(C[::2], C[1::2]))):
            k = max(h[y] for y in pr)
            for _ in range(200*t.n):
                a = rnd.randrange(1, (X if x == p else g) >> k) << k; r = chain(pr[0], a)+(chain(pr[1], g-a) if len(pr) == 2 else []); v = {b for _, b in r}
                if len(v) == len(r) and not v & used and min(v) > 0: break
            else: raise Wrong('no number')
            num.update(r); used |= v; todo += [y for y, _ in r]
    ls = {abs(num[a]-num[b]) for a, b in t.E if a in num and b in num}
    if ls != used-{0} or len(used) != len(num) or max(used) > X or X-(len(num)-1) != t.size[p]: raise Wrong('near')
    CERT['near'] += 1; return num, None

def f6(t, rnd, Q, K, lows, tops, deeps, inW, p, q):
    """section 6, row F6: which children to push so that there is a tuner and the sum over W is even; no search"""
    l = len(Q)-1; c = lambda i: sum(Q[k] in t.W for k in range(i+1, l+1, 2)) % 2; pick1 = lambda i, no=(): [next(y for y in K[i] if y not in no)]
    def odd_sum(R, o):
        E = Ends(t, Q+[o[1]], {**{i: list(y) for i, y in R.items()}, l: list(R.get(l, []))+[o[0]]}, 1); return sum(E.num[x]+E.e for x in t.W) % 2
    o = rnd.sample([p, q], 2)
    def take(kind, R, o):
        CERT['F6 '+kind] += 1
        if odd_sum(R, o): raise Wrong('F6 sum '+kind)
        return R, o
    if len(inW) == 1:
        if lows or not tops: raise Wrong('F6 k=1')
        return take('k=1', {}, o if not odd_sum({}, o) else o[::-1])
    if len(inW) == 2:
        if lows or not tops: raise Wrong('F6 k=2')
        if not odd_sum({}, o): return take('k=2, nothing', {}, o)
        i = [i for i in tops if c(i) and sum(len(K[j]) for j in tops) > 1]
        if not i: raise Wrong('F6 k=2 no push')
        i = rnd.choice(i); return take('k=2, one', {i: pick1(i)}, o)
    if deeps:
        h = rnd.choice(deeps); o = [q if h == p else p, h]
        if not odd_sum({}, o): return take('k=0, deep pile, nothing', {}, o)
        i = [i for i in K if K[i] and c(i)]
        if not i: raise Wrong('F6 k=0 no push')
        i = rnd.choice(i); return take('k=0, deep pile, one', {i: pick1(i)}, o)
    i, y = rnd.choice([(i, y) for i in lows for y in K[i] if t.ch[y]])
    if not c(i): raise Wrong('F6 c of y')
    if not odd_sum({i: [y]}, o): return take('k=0, y', {i: [y]}, o)
    j = [j for j in K if K[j] and j != i and c(j)]
    if j: j = rnd.choice(j); return take('k=0, y and one', {i: [y], j: pick1(j)}, o)
    if not tops: raise Wrong('F6 k=0 no tuner')
    return take('k=0, nothing', {}, o)
def even(tot, seed):
    """z bare, v further out, no node off the way of even degree: branches in which every node has 0 or 2 children"""
    r = random.Random(seed)
    for _ in range(tot):
        l = r.randrange(1, 10); E = [(i, i+1) for i in range(l)]; n = l+3; E += [(l, l+1), (l, l+2)]; deep = r.choice((0, .3)); use = r.randrange(4); d = r.choice((.3, .8))
        def grow(x, p):
            nonlocal n
            new = [(x, p)]
            while new:
                x, p = new.pop()
                if r.random() < p:
                    for _ in range(2): E.append((x, n)); new.append((n, p*.6)); n += 1
        def child(x, p): nonlocal n; E.append((x, n)); n += 1; grow(n-1, p)
        for i in range(l):
            top = (l-i) % 2 == 0
            if i == 0 or r.random() < d:
                if i and seed >= 100 and not top and (l-i) % 4 != (1 if use < 2 else 3): continue      # seeds from 100: low branches at every second low node, piles bare
                if seed >= 100 and top and i: child(i, 0); continue
                if i and (use == 1 and not top or use == 2 and top): continue
                for _ in range(1 if not top else r.choice((1, 1, 2, 3))): child(i, (.8 if seed >= 100 else deep) if not top else r.choice((0, 0, deep)))
        for h in (l+1, l+2):
            for _ in range(0 if seed >= 100 else r.choice((0, 0, 1, 2))): child(h, 1)
        yield Tree(n, E, {l+1: 2, l+2: 2}, 0)
def odd(tot, seed):
    """ways of 3 to 9 edges, the piles not at distance 2 with z between them; low nodes carry a 2 with a random branch below it"""
    r = random.Random(seed)
    for _ in range(tot):
        l = r.randrange(2, 9); E = [(i, i+1) for i in range(l)]; n = l+1; m = r.choice((0, 0, 1, 1, 2, 3)); at = r.randrange(1, l+1); last = at
        for _ in range(m+(1 if at < l else r.choice((0, 1)))): E.append((last, n)); last = n; n += 1
        p, q = (last, l) if last != l else (l-1, l)
        def grow(x, k):
            """a random branch at x with k more nodes"""
            nonlocal n
            new = [x]
            for _ in range(k): E.append((r.choice(new[-4:]), n)); new.append(n); n += 1
        for i in range(l):
            if i == 0 or (l-i) % 2 == 0 and r.random() < .7 or r.random() < .15:
                for _ in range(r.choice((1, 1, 2, 3))): E.append((i, n)); n += 1; grow(n-1, r.randrange(1, 12))
        yield Tree(n, E, {p: 2, q: 2}, 0)
def once(t0, rnd, stats):
    t = tp.clean_tree(t0)[0]; row, (f, lv) = tp.attempt(t, rnd); stats[row+getattr(t, 'note', '')] += 1; return t, f, lv
tp.EXCHANGE, tp.PICK, tp.F6, tp.Classes, tp.span, tp.shift1, tp.shift2, tp.near = exchange, pick, f6, Strict, span, shift1, shift2, near
_out = Ends.out; Ends.out = lambda s, num, lv: _out(s, num, lv) if lv is not None else (num, lv)
if __name__ == '__main__':
    stats = collections.Counter(); bad = tot = 0; mode = sys.argv[1]; why = collections.Counter(); random.seed(1)
    def go(E, n, p, q, v, sizes, rnd):
        global bad, tot
        for A, B in sizes:
            tot += 1
            try: once(Tree(n, E, {p: A, q: B}, v), rnd, stats)
            except Exception as e:
                bad += 1; why[type(e).__name__+' '+str(e)] += 1
                if why[type(e).__name__+' '+str(e)] < 3: print('   FAILS', E, p, q, 'v', v, 'mod 4:', A % 4, B % 4, 'ratio 2^', A.bit_length()-B.bit_length(), type(e).__name__, e, flush=True)
    if mode == 'full':                                                   # class rows only: every leaf is written down, and the labelling tested from the edges
        class Skip(Exception): pass
        def no(*a): raise Skip
        tp.shift1 = tp.shift2 = tp.near = no; FULL[0] = True; seed = int(sys.argv[3]); rnd = random.Random(seed); tot = 0; want = int(sys.argv[2])
        for t in itertools.chain.from_iterable(zip(odd(10**6, seed), even(10**6, seed), tp.ways(10**6, seed))):
            if t.n > 24: continue
            p, q = t.size; H = 40000*t.n; t = Tree(t.n, t.E, {p: H*rnd.choice((1, 1, 2))+rnd.randrange(4), q: H*rnd.choice((1, 1, 2))+rnd.randrange(4)}, t.v)
            try: T, f, lv = once(t, rnd, stats)
            except Skip: continue
            E = [x for x in range(t.n) if x not in tp.clean_tree(t)[1]]; f = {E[i]: a for i, a in f.items()}; lv = [(E[h], a) for h, a in lv]
            for x, h in tp.clean_tree(t)[1].items(): j = next(j for j, c in enumerate(lv) if c[0] == h); f[x] = lv.pop(j)[1]
            test(t, f, lv); tot += 1
            if tot == want: break
    elif mode == 'all':
        n = int(sys.argv[2]); part, parts = map(int, sys.argv[3:5]) if len(sys.argv) > 4 else (0, 1); rnd = random.Random(n); H = 10**60
        for i, (E, p, q, v) in enumerate(tp.positions(n)):
            if i % parts == part:
                for a, b in itertools.product(range(4), repeat=2):
                    for ra, rb in ((1, 1), (1, 3), (3, 1), (1, 10**20), (10**20, 1)): go(E, n, p, q, v, [(4*H*ra+a, 4*H*rb+b)], rnd)
    else:
        seed = int(sys.argv[3]); rnd = random.Random(seed)
        for t in (even(int(sys.argv[2]), seed) if mode == 'even' else odd(int(sys.argv[2]), seed) if mode == 'odd' else tp.ways(int(sys.argv[2]), seed) if mode == 'ways' else tp.some(int(sys.argv[2]), seed)):
            H = 10**(6*t.n); p, q = t.size; go(t.E, t.n, p, q, t.v, [(H*rnd.choice((1, 1, 1, 3, 10**9))+rnd.randrange(4), H*rnd.choice((1, 1, 1, 3, 10**9))+rnd.randrange(4))], rnd)
    print('written.py', *sys.argv[1:], ':', tot, 'cases, one pass each; failures', bad, dict(why))
    for r, c in sorted(stats.items())+sorted(CERT.items()): print('   ', r, c)
