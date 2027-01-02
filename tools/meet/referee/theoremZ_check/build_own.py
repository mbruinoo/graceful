"""Theorem Z run as a program, written from the text of notes/zero_anywhere.md (sections 1-4, 7) only.
Every labelling is verified from scratch in the exact form: p, the nodes off the pile and the pile leaves get
0..N once each, lengths are 1..N once each, v is on N (turn over: 0). N is about 10^15, so the pile is checked
by an exact count and not listed; 'small' mode also lists it."""
import random, sys
from common import *
from rowcheck import setup, evaluate, Lin

class Node:
    def __init__(s, ch=()): s.ch = list(ch)
def mk(t): return Node(mk(c) for c in t)
def can(n): return S(can(c) for c in n.ch)
class Fail(Exception): pass

rng = random.Random(0)
ROWS = rows()
USED_ROWS = set(); COUNT = {'chain': 0, 'row': 0, 'unit': 0, 'B1out_p': 0, 'B1out_v': 0, 'B1below': 0, 'B1nokids': 0, 'B3': 0}

class State:
    def __init__(s, N): s.N = N; s.lab = {}; s.used = {0, N}
    def put(s, node, val):
        assert val.denominator == 1 if hasattr(val, 'denominator') else True
        val = int(val)
        if not 0 < val < s.N or val in s.used: raise Fail('clash %d' % val)
        s.lab[node] = val; s.used.add(val)

def pick(lo, hi, mod=1, res=0):
    if hi - lo < 100*mod: raise Fail('no room')
    return rng.randrange(lo//mod + 1, hi//mod - 1)*mod + res

def T_of(v, P): return (can(v), S(can(c) for c in P if c.ch))

def concrete_units(v, P):
    """(unit name, node u or None for p, [child nodes removed])"""
    def match(ch, what):
        left = list(ch); got = []
        for w in what:
            for c in left:
                if can(c) == w: got.append(c); left.remove(c); break
            else: return None
        return got
    out = []
    def walk(u):
        for name, what in UNITS.items():
            g = match(u.ch, what)
            if g is not None: out.append((name, u, g))
        for c in u.ch: walk(c)
    walk(v)
    for c in P: walk(c)
    for name, w in PUNITS.items():
        g = match(P, (w,))
        if g is not None: out.append((name, None, g))
    return out

def without(v, P, u, got):
    """copy-free removal with undo"""
    lst = P if u is None else u.ch
    old = list(lst)
    lst[:] = [c for c in lst if c not in got]
    return lambda: lst.__setitem__(slice(None), old)

def add_unit(st, name, u, got, pname):
    N = st.N; st_put = st.put
    if u is None:                                    # unit at p
        x = pick(N//8, N*7//8, 4); g = got[0]
        if name == 'leg': st_put(g, x); st_put(g.ch[0], x//2)
        elif name == 'tail 1': st_put(g, x); st_put(g.ch[0], x//2); st_put(g.ch[0].ch[0], x//4)
        else:
            a, b = g.ch; st_put(g, x); y = pick(x//8, x*7//8, 2)
            st_put(a, y); st_put(a.ch[0], y//2)
            y2 = x - y
            if y2 % 2: raise Fail('parity')
            st_put(b, y2); st_put(b.ch[0], y2//2)
        return
    if u not in st.lab: st_put(u, pick(N//4, N*3//4, 1))   # a leaf of p gets a free number
    h = st.lab[u]
    if name == 'two leaves':
        y = pick(h//8, h*7//8); st_put(got[0], y); st_put(got[1], h-y)
    elif name == 'leaf+leg':
        y = pick(h//8, h*7//8, 2); st_put(got[0], h-y); st_put(got[1], y); st_put(got[1].ch[0], y//2)
    elif name == '3 legs':
        a1 = pick(h//10, h*4//10); a2 = pick(h//10, h*4//10); a = [a1, a2, h-a1-a2]
        for i in range(3): st_put(got[i], a[i]); st_put(got[i].ch[0], h - a[i-1])
    elif name == 'tail 1':
        x = pick(h//10, h*4//10); g = got[0]
        st_put(g, x); st_put(g.ch[0], h-x); st_put(g.ch[0].ch[0], h-2*x)
    else:
        x = pick(h//10, h*4//10, 4); g = got[0]
        a, b = g.ch
        st_put(g, x); st_put(a, h-x); st_put(a.ch[0], h-2*x); st_put(b, x//2); st_put(b.ch[0], x//4)

def iso_map(shape, node, names):
    """match row shape (name, children) to actual node; fill names"""
    names[shape[0]] = node
    left = list(node.ch)
    for sc in shape[1]:
        for c in left:
            if can(c) == canon(sc): iso_map(sc, c, names); left.remove(c); break
        else: raise Fail('iso')

def run_row(st, row, names, cap=None):
    defs, nd, free = setup(row)
    N = st.N
    for trial in range(200000):
        vals = {k: rng.randrange(1, N//24)*24 + rng.randrange(24) for k in free}
        env = {'N': Fraction(N), **{k: Fraction(v) for k, v in vals.items()}}
        evaluate(defs, env)
        num = {n: env[n] for n, _ in nd}; num['v'] = Fraction(N); num['_p'] = Fraction(0)
        labs = [num[n] for n, _ in nd]
        if any(x.denominator != 1 or not N//10000 < x < N for x in labs): continue
        lens = [abs(num[n]-num[p]) for n, p in nd]
        if len(set(labs)) != len(labs) or sorted(labs) != sorted(lens): continue
        if any(int(x) in st.used for x in labs): continue
        if cap is not None and not env['u'] < cap - N//10000: continue
        for n, _ in nd:
            if n in names: st.put(names[n], env[n])
        USED_ROWS.add((row['mod'], row['place'], row['unit']))
        return env
    raise Fail('row %s %s %s no numbers at N mod 48 = %d' % (row['mod'], row['place'], row['unit'], N % 48))

from fractions import Fraction

def pile_like(P): return [c for c in P if c.ch]

def kernel(st, v, P):
    N = st.N; mod = 'odd' if N % 2 else 'two'
    T = T_of(v, P); Pn = pile_like(P)
    cands = [r for r in ROWS if r['mod'] == mod and r['T'] == T]
    if cands:
        row = rng.choice(cands); names = {}
        vs, ps = row['v'], row['p']
        left = list(v.ch)
        for sc in vs[1]:
            for c in left:
                if can(c) == canon(sc): iso_map(sc, c, names); left.remove(c); break
            else: raise Fail('iso')
        left = list(Pn)
        for sc in ps[1]:
            if not sc[1]: continue
            for c in left:
                if can(c) == canon(sc): iso_map(sc, c, names); left.remove(c); break
            else: raise Fail('iso')
        run_row(st, row, names); COUNT['row'] += 1
        return
    # chain
    if can(v) == (L,) and len(Pn) == 1: s, fromc = Pn[0], False
    elif len(v.ch) == 1 and not Pn and v.ch[0].ch: s, fromc = v.ch[0], True
    else: raise Fail('kernel without row %r' % (T,))
    path = [s]
    while True:
        s = path[-1]
        ur = [r for r in ROWS if r['mod'] == mod and r['place'].endswith('u free') and r['T'][1][0] == can(s)]
        if ur and (len(path) > 1 or not fromc): break
        nxt = [c for c in s.ch if c.ch]
        if len(s.ch) != 2 or len(nxt) != 1: raise Fail('kernel without row %r' % (T,))
        path.append(nxt[0])
    row = rng.choice(ur)
    u = path[-1]
    names = {}
    uspec = row['p'][1][0]
    iso_map(uspec, u, names)
    nodes = path[:-1]                   # above u
    if fromc:
        # c = (N-y)/2 is the top of the chain: the row's other nodes are the leaf of v
        capnode = nodes[0]
        names['c'] = capnode
        defs, nd, free = setup(row)
        # in the row the leaf of v is called c; here it is the first node of the chain
        cenv = run_row_chain(st, row, names)
        top = st.lab[capnode]; above = nodes[1:]
        if len(v.ch) != 1: raise Fail('?')
    else:
        leafv = v.ch[0]; names['c'] = leafv
        env = run_row(st, row, names, cap=(N - N//50) if nodes else None)
        top = None; above = nodes
    uval = st.lab[u]
    # numbers down the chain
    if fromc:
        vals_top = top
        seq = [vals_top]
        k = len(above)
        for i, nd_ in enumerate(above):
            hi = seq[-1]
            y = uval + (hi - uval)*(k - i)//(k + 1) + rng.randrange(-(hi-uval)//(4*(k+1)) - 1, (hi-uval)//(4*(k+1)) + 1)
            st.put(nd_, y); seq.append(y)
        chain_nodes = nodes
    else:
        k = len(above); hi = N - N//100
        if k:
            for i, nd_ in enumerate(above):
                y = uval + (hi - uval)*(k - i)//(k + 1) + rng.randrange(-(hi-uval)//(4*(k+1)) - 1, (hi-uval)//(4*(k+1)) + 1)
                st.put(nd_, y)
        chain_nodes = nodes
    for i, a in enumerate(chain_nodes):
        b = path[i+1]
        leaf = [c for c in a.ch if c is not b][0]
        st.put(leaf, st.lab[a] - st.lab[b])
    COUNT['chain'] += 1

def run_row_chain(st, row, names):
    # same as run_row with u < c, the row's node c being the first chain node
    defs, nd, free = setup(row)
    N = st.N
    for trial in range(200000):
        vals = {k: rng.randrange(1, N//24)*24 + rng.randrange(24) for k in free}
        env = {'N': Fraction(N), **{k: Fraction(v) for k, v in vals.items()}}
        evaluate(defs, env)
        num = {n: env[n] for n, _ in nd}; num['v'] = Fraction(N); num['_p'] = Fraction(0)
        labs = [num[n] for n, _ in nd]
        if any(x.denominator != 1 or not N//10000 < x < N for x in labs): continue
        lens = [abs(num[n]-num[p]) for n, p in nd]
        if len(set(labs)) != len(labs) or sorted(labs) != sorted(lens): continue
        if not env['u'] < env['c'] - N//200: continue
        for n, _ in nd: st.put(names[n], env[n])
        USED_ROWS.add((row['mod'], row['place'], row['unit']))
        return env
    raise Fail('chain row no numbers')

def solve(st, v, P):
    N = st.N
    units = concrete_units(v, P)
    rng.shuffle(units)
    for name, u, got in units:
        undo = without(v, P, u, got)
        bad = badtype(T_of(v, P), N)
        if not bad:
            solve(st, v, P)
            undo()
            add_unit(st, name, u, got, None); COUNT['unit'] += 1
            return
        undo()
    T = T_of(v, P); Pn = pile_like(P)
    if not units:
        if Pn: raise Fail('Lemma 1')
        if T[0] == (): return
        if T[0] == (L,):
            if N % 2: raise Fail('one leaf odd')
            st.put(v.ch[0], N//2); return
        if T[0] == (LEG,):
            if N % 4: raise Fail('leg')
            st.put(v.ch[0], N//2); st.put(v.ch[0].ch[0], N//4); return
        if T[0] == (LEG, LEG):
            if N % 2: raise Fail('two legs odd')
            y = pick(N//8, N*3//8, 4, 0 if N % 4 == 0 else 0)
            if (N-y) % 2: raise Fail('p')
            st.put(v.ch[0], y); st.put(v.ch[0].ch[0], y//2); st.put(v.ch[1], N-y); st.put(v.ch[1].ch[0], (N-y)//2); return
        raise Fail('Lemma 1 %r' % (T,))
    kernel(st, v, P)

# ---------- section 4 ----------
def pairs(st, node, kids, h, mod=1):
    if len(kids) % 2: raise Fail('odd pairs')
    for i in range(0, len(kids), 2):
        y = pick(h//8, h*7//8); st.put(kids[i], y); st.put(kids[i+1], h-y)

def down(st, node, skip=()):
    kids = [c for c in node.ch]
    if not kids or node in skip: return
    if any(c not in st.lab for c in kids):
        if any(c in st.lab for c in kids): raise Fail('partial')
        pairs(st, node, kids, st.lab[node])
    for c in kids: down(st, c, skip)

def sec4(v, P, N):
    """returns (state, shift): labels in st.lab are on the scale p=0, v=M+1, c=-1; final = label+1"""
    T = T_of(v, P); Pn = pile_like(P); M = N - 2
    st = State(M+1)         # numbers of others in 1..M, v = M+1
    if T == ((LEG, LEG), ()):
        c1, c2 = v.ch
        st.lab[c1] = -1; st.put(c1.ch[0], M-1); st.put(c2, M); st.put(c2.ch[0], 1); COUNT['B3'] += 1
        return st
    c = v.ch[0]; k = len(c.ch)
    if k % 2: raise Fail('c odd')
    st.lab[c] = -1
    t = k//2
    others = v.ch[1:]
    ep = [e for e in Pn if len(e.ch) >= 2]
    if k == 0:
        COUNT['B1nokids'] += 1
        pairs(st, v, others, M+1)
        for x in others: down(st, x)
        for e in Pn:
            st.put(e, pick(N//8, N*7//8)); down(st, e)
        return st
    if ep or others:
        if ep and (not others or rng.random() < .5):
            e = rng.choice(ep); y = pick(M//2, M*7//8); st.put(e, y); pairs(st, v, others, M+1); COUNT['B1out_p'] += 1
        else:
            e = others[0]
            if len(e.ch) < 2: raise Fail('e has <2')
            y = pick(M//2, M*7//8); st.put(e, y); st.put(others[1], M+1-y); pairs(st, v, others[2:], M+1); COUNT['B1out_v'] += 1
        x = pick(y//8, y//3); w = y - x - t
        vals = [x+i for i in range(t)] + [w+i for i in range(t)]
        for node, val in zip(c.ch, vals): st.put(node, val)
        st.put(e.ch[0], x+t); st.put(e.ch[1], w+t)
        pairs(st, e, e.ch[2:], y)
        for n in c.ch: down(st, n)
        for n in e.ch: down(st, n)
        down(st, e)
        for n in others:
            down(st, n)
        for n in Pn:
            if n not in st.lab: st.put(n, pick(N//8, N*7//8))
            down(st, n)
        return st
    if Pn: raise Fail('p child with one child in B1')
    gs = [g for g in c.ch if g.ch]
    if not gs: raise Fail('D(a) reached section 4')
    g = rng.choice(gs); COUNT['B1below'] += 1
    gv = pick(N//8, N*6//8)
    slots = [gv+i for i in range(-t, t)]
    slots.remove(gv)
    st.put(g, gv)
    for n, val in zip([n for n in c.ch if n is not g], slots): st.put(n, val)
    two = rng.sample(g.ch, 2); f, f2 = sorted(two, key=lambda n: -len(n.ch))
    h = gv + t
    st.put(f, h); st.put(f2, t)
    pairs(st, g, [n for n in g.ch if n not in (f, f2)], gv)
    m = len(f2.ch)
    fk = list(f.ch); gk = list(f2.ch)
    for i in range(0, m, 2):
        z = pick(h//4, h*3//4)
        st.put(gk[i], z); st.put(gk[i+1], h-z+t); st.put(fk[i], z-t); st.put(fk[i+1], h-z)
    pairs(st, f, fk[m:], h)
    for n in fk + gk: down(st, n)
    for n in g.ch:
        if n not in (f, f2): down(st, n)
    for n in c.ch:
        if n is not g: down(st, n)
    return st

# ---------- section 1 and the check ----------
def edges(node, par):
    for c in node.ch:
        yield c, node
        yield from edges(c, node)

class Exception_D(Exception): pass

def theorem(Vt, Pt, N):
    """Vt: children of v (tuples); Pt: the non-leaf children of p other than v. N = number of edges."""
    v = mk(Vt); P = [mk(t) for t in Pt]
    leaves = [c for c in v.ch if not c.ch]
    v.ch = [c for c in v.ch if c.ch]
    m = len(leaves); keep = []
    T = T_of(v, P)
    isD = len(T[0]) == 1 and T[0][0] and all(x == L for x in T[0][0]) and not T[1]
    if isD:
        if not m: raise Exception_D()
        keep = [leaves.pop()]; v.ch += keep; m -= 1
    N1 = N - m
    if keep:
        # D(a) plus one leaf: c=y, l=N-y, a leaves of c paired, y/2 if a is odd
        st = State(N1); c = v.ch[0]
        y = pick(N1//8, N1*3//8, 2)
        st.put(c, y); st.put(keep[0], N1-y)
        kids = c.ch
        if len(kids) % 2: st.put(kids[-1], y//2); kids = kids[:-1]
        pairs(st, c, kids, y)
        lab = dict(st.lab); lab[v] = N1; p0 = 0
    else:
        bad = badtype(T_of(v, P), N1)
        if bad in ('B1', 'B3'):
            st = sec4(v, P, N1)
            lab = {n: x+1 for n, x in st.lab.items()}; lab[v] = N1; p0 = 1
        elif bad:
            raise Fail('bad %s' % bad)
        else:
            st = State(N1); st.lab[v] = N1; solve(st, v, P)
            lab = dict(st.lab); lab[v] = N1; p0 = 0
    # put the leaves of v back: old numbers move up by m, new leaves get 0..m-1
    lab = {n: x+m for n, x in lab.items()}; p0 += m
    for i, l in enumerate(leaves): lab[l] = i; v.ch.append(l)
    check(v, P, lab, p0, N)
    return v, P, lab, p0

def check(v, P, lab, q, N):
    es = [(v, None)] + [e for e in edges(v, None)]
    for n in P:
        if n.ch or n in lab: es.append((n, None)); es += list(edges(n, None))
    nums = {q}; lens = set()
    for n, par in es:
        if n not in lab: raise Fail('unlabelled')
        x = lab[n]; pv = q if par is None else lab[par]
        assert isinstance(x, int), x
        if not 0 <= x <= N or x in nums: raise Fail('number %d' % x)
        nums.add(x)
        d = abs(x-pv)
        if not 1 <= d <= N or d in lens: raise Fail('length %d' % d)
        lens.add(d)
    if lab[v] != N: raise Fail('v not on the end')
    # pile: unused numbers s, lengths |s-q|, must be exactly the unused lengths
    if q > 10000 or q > N//2: raise Fail('q')
    for d in range(1, q+1):
        free = [s for s in (q-d, q+d) if s not in nums]
        if len(free) != (0 if d in lens else 1): raise Fail('pile small %d' % d)
    A = {s-q for s in nums if s - q > q}
    B = {d for d in lens if q < d <= N - q}
    if A != B: raise Fail('pile: %r %r' % (sorted(A-B)[:4], sorted(B-A)[:4]))
    if sum(d > N - q for d in lens) != q: raise Fail('pile top')

def run(Vt, Pt, Nbase, residues=(0,1,2,3), tries=6):
    out = []
    for r in residues:
        N = Nbase + r
        err = None
        for _ in range(tries):
            try: theorem(Vt, Pt, N); err = None; break
            except Exception_D: return 'D'
            except (Fail, AssertionError) as e: err = e
        if err: out.append((Vt, Pt, r, str(err)))
    return out
