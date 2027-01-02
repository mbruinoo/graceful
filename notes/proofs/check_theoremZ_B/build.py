"""Sections 1-5 of theoremZ_B.md as a program. Every claim of the case analysis is asserted; every labelling is
checked from scratch. Usage: python3 build.py MAXNODES RANDOMTREES"""
import random, sys, itertools
from collections import Counter
from functools import lru_cache
from common import *

ROWS = read_rows()
rng = random.Random(2027)
used_rows, stats = Counter(), Counter()

class T:
    """tree seen from p: kids[node] = list of children; 'p' and 'v' are fixed names"""
    def __init__(s, parent):
        s.par = dict(parent); s.kids = kids(s.par)
    def ch(s, a): return s.kids.get(a, [])
    def branch(s, a): return [a] + [x for c in s.ch(a) for x in s.branch(c)]
    def without(s, roots):
        gone = {x for r in roots for x in s.branch(r)}
        assert 'v' not in gone
        return T({a: b for a, b in s.par.items() if a not in gone})
    def nodes(s): return ['p'] + list(s.par)

def kind(t, a):
    c = t.ch(a)
    if not c: return 'leaf'
    if len(c) == 1:
        d = t.ch(c[0])
        if not d: return 'leg'
        if len(d) == 1 and not t.ch(d[0]): return 'path3'
        return None
    if len(c) == 2 and all(kind(t, x) == 'leg' for x in c): return 's2'
    return None

def units(t):
    for u in t.nodes():
        cs = [c for c in t.ch(u) if c != 'v']
        k = {c: kind(t, c) for c in cs}
        if u == 'p':
            for c in cs:
                if k[c]: yield (u, k[c], [c])
            continue
        leaves = [c for c in cs if k[c] == 'leaf']; legs = [c for c in cs if k[c] == 'leg']
        for a, b in itertools.combinations(leaves, 2): yield (u, '2 leaves', [a, b])
        for a in leaves:
            for b in legs: yield (u, 'leaf+leg', [a, b])
        for tr in itertools.combinations(legs, 3): yield (u, '3 legs', list(tr))
        for c in cs:
            if k[c] in ('path3', 's2'): yield (u, k[c], [c])

def is_Da(t):
    """a >= 1 if t is D(a), else None"""
    if len(t.ch('v')) != 1: return None
    c = t.ch('v')[0]
    if not t.ch(c) or any(t.ch(z) for z in t.ch(c)): return None
    if any(t.ch(q) for q in t.ch('p') if q != 'v'): return None
    return len(t.ch(c))

def odd_nodes(t): return {a for a in t.par if len(t.ch(a)) % 2}

def bad(t, N):
    a = is_Da(t)
    if N % 4 == 2: return 'Da' if a and a % 2 else None
    if N % 2 == 0: return None
    if odd_nodes(t) == {'v'}: return 'B1'
    if a and a % 2: return 'Da'
    if len(t.ch('v')) == 2 and all(kind(t, c) == 'leg' for c in t.ch('v')) \
       and not any(t.ch(q) for q in t.ch('p') if q != 'v'): return 'B3'
    return None

def pick(lo, hi, mult=1):
    return rng.randrange(int(lo)//mult + 1, int(hi)//mult)*mult

def put_unit(t, f, U, N, used):
    u, typ, roots = U
    h = f.get(u)
    def legends(r): c = t.ch(r)[0]; return r, c
    for attempt in range(200):
        new = {}
        if u == 'p':
            if typ == 'leaf': new[roots[0]] = pick(1, N)
            elif typ == 'leg':
                a, b = legends(roots[0]); x = pick(N/5, 2*N/5, 2); new = {a: x, b: x//2}
            elif typ == 'path3':
                a, b = legends(roots[0]); c = t.ch(b)[0]; x = pick(N/5, 2*N/5, 4); new = {a: x, b: x//2, c: x//4}
            else:
                s = roots[0]; (a, b), (c, d) = map(legends, t.ch(s))
                x = pick(.4*N, .45*N, 2); y = pick(.1*N, .12*N, 2)
                new = {s: x, a: y, b: y//2, c: x-y, d: (x-y)//2}
        elif typ == '2 leaves':
            y = pick(h/5, 2*h/5); new = {roots[0]: y, roots[1]: h-y}
        elif typ == 'leaf+leg':
            l, (a, b) = roots[0], legends(roots[1]); y = pick(h/5, 2*h/5, 2); new = {l: h-y, a: y, b: y//2}
        elif typ == '3 legs':
            (a1, b1), (a2, b2), (a3, b3) = map(legends, roots)
            p1 = pick(.15*h, .2*h); p2 = pick(.25*h, .3*h); p3 = h-p1-p2
            new = {a1: p1, a2: p2, a3: p3, b1: h-p3, b2: h-p1, b3: h-p2}
        elif typ == 'path3':
            x, a = legends(roots[0]); b = t.ch(a)[0]; y = pick(h/8, h/4); new = {x: y, a: h-y, b: h-2*y}
        else:
            s = roots[0]; (a, b), (c, d) = map(legends, t.ch(s)); x = pick(h/8, h/5, 4)
            new = {s: x, a: h-x, b: h-2*x, c: x//2, d: x//4}
        vals = list(new.values())
        if len(set(vals)) == len(vals) and not used & set(vals):
            assert all(0 < z < N for z in vals)
            stats['retries'] += attempt
            return new
    raise AssertionError('no free value')

def match(a, A, b, B):
    """isomorphism from branch a of tree A to branch b of tree B (v to v), assuming canon equal"""
    out = {a: b}
    ka = sorted(A.ch(a), key=lambda c: canon(A.kids, c)); kb = sorted(B.ch(b), key=lambda c: canon(B.kids, c))
    for x, y in zip(ka, kb): out.update(match(x, A, y, B))
    return out

INDEX = {}
for r in ROWS:
    rt = T(r['parent']); r['t'] = rt
    INDEX.setdefault((row_class(r['cls']), canon(rt.kids, 'p')), []).append(r)

def from_row(t, N):
    """numbers of t from a row, or None"""
    key = ('odd' if N % 2 else '2', canon(t.kids, 'p'))
    if key not in INDEX: return None
    r = rng.choice(INDEX[key])
    used_rows[r['id']] += 1
    vals = {'N': N, 'y': 0, 'x': 0, 'q': 0}
    for v in ('y', 'x', 'q'):
        if r['point'][v]:
            a, b, m = next(((c[1], c[2], c[3]) for c in r['cong'] if c[0] == v), (0, 0, 1))
            base = int(r['point'][v]*N) + rng.randrange(-N//5000 - 1, N//5000 + 1)
            vals[v] = base - (base - a*N - b) % m
    iso = match('p', r['t'], 'p', t)
    f = {}
    for name in r['parent']:
        z = r['forms'][name].at(vals); assert z.denominator == 1
        f[iso[name]] = int(z)
    return f

def lemma2(t, N):
    """a self-paid numbering of t (not bad for N)"""
    assert not bad(t, N)
    us = list(units(t))
    rng.shuffle(us)
    after = []
    for U in us:
        rest = t.without(U[2])
        b = bad(rest, N)
        if not b:
            f = lemma2(rest, N)
            f.update(put_unit(t, f, U, N, set(f.values())))
            stats['units'] += 1
            return f
        after.append((U, rest, b))
    if not us:                                   # (b)
        stats['base'] += 1
        assert t.ch('p') == ['v']
        cs = t.ch('v'); ks = [kind(t, c) for c in cs]
        f = {'v': N}
        if not cs: return f
        if ks == ['leaf']:
            assert N % 2 == 0; f[cs[0]] = N//2
        elif ks == ['leg']:
            assert N % 4 == 0; f[cs[0]] = N//2; f[t.ch(cs[0])[0]] = N//4
        else:
            assert ks == ['leg', 'leg'] and N % 2 == 0, ks
            y = pick(.1*N, .2*N, 2)
            f.update({cs[0]: y, cs[1]: N-y, t.ch(cs[0])[0]: y//2, t.ch(cs[1])[0]: (N-y)//2})
        return f
    assert all(t.ch(q) for q in t.ch('p')), 'kernel with a leaf at p'
    stats['kernel'] += 1
    classes = {b for _, _, b in after}
    if 'Da' in classes or 'B3' in classes:       # (c1), (c2)
        if 'Da' in classes: assert all(is_Da(rest) == 1 for _, rest, b in after if b == 'Da'), 'c1: a is not 1'
        f = from_row(t, N)
        assert f, ('no row', canon(t.kids, 'p'), N % 4)
        return f
    assert classes == {'B1'} and N % 2           # (c3)
    U, t1, _ = rng.choice(after)
    u = U[0]
    assert U[1] != '2 leaves'
    for w in t1.nodes():
        assert w == 'p' or len([c for c in t1.ch(w) if not t1.ch(c) and c != u and c != 'v']) <= 1
    S = [w for w in t1.par if w != 'v' and t1.ch(w)]
    assert len(t1.ch('v')) == 1, 'c3: v has one child'
    c = t1.ch('v')[0]
    k = len(S)
    if k == 0:
        assert u in ('v', c, 'p') or (t1.par[u] == 'p' and not t1.ch(u))
        f = from_row(t, N)
        assert f, ('no row', canon(t.kids, 'p'))
        return f
    assert u not in ('v', 'p') and not t1.ch(u)
    chain = []; w = t1.par[u]
    while w not in ('v', 'p'): chain.append(w); w = t1.par[w]
    chain.reverse()
    assert set(chain) == set(S)
    leaves = []
    for i, w1 in enumerate(chain):
        nxt = chain[i+1] if i+1 < k else u
        other = [z for z in t1.ch(w1) if z != nxt]
        assert len(t1.ch(w1)) == 2 and len(other) == 1 and not t1.ch(other[0])
        leaves.append(other[0])
    fromc = chain[0] == c
    assert (t1.par[chain[0]] == 'v') == fromc
    others = [x for x in t1.ch('p') if x != 'v']
    assert others == ([] if fromc else [chain[0]]), 'c3: other children of p'
    # contract: u becomes a child of p
    gone = set(leaves) | set(chain)
    if fromc: gone.discard(c)
    par0 = {a: b for a, b in t.par.items() if a not in gone}
    par0[u] = 'p'
    t0 = T(par0)
    assert not t0.ch(c)
    f = from_row(t0, N)
    assert f, ('no u-free row', canon(t0.kids, 'p'))
    stats['chain from c' if fromc else 'chain from p'] += 1
    h = f[u]
    for attempt in range(200):
        if fromc:
            y1 = f[c]; assert h < y1
        else:
            y1 = pick(h + (N-h)/4, h + 3*(N-h)/4)
        gap = y1 - h
        ys = [y1] + [h + gap*(k-i)//k + rng.randrange(-gap//(8*k*k), gap//(8*k*k)+1) for i in range(1, k)] + [h]
        new = {}
        for i, w1 in enumerate(chain):
            new[w1] = ys[i]; new[leaves[i]] = ys[i] - ys[i+1]
        if fromc: del new[c]
        vals = list(new.values())
        others = {z for a, z in f.items()}
        if len(set(vals)) == len(vals) and not others & set(vals):
            f.update(new); return f
    raise AssertionError('chain: no room')

def section4(t, N):
    """-1..N-1 numbering with p on 0, v on N-1, c on -1"""
    M = N-2; f = {'v': M+1}
    b = bad(t, N); assert b in ('B1', 'B3')
    others = [q for q in t.ch('p') if q != 'v']
    if b == 'B3':
        c1, c2 = t.ch('v')
        f.update({c1: -1, t.ch(c1)[0]: M-1, c2: M, t.ch(c2)[0]: 1})
        for q in others:                  # leaves of p: number = length, like the pile
            assert not t.ch(q)
            while q not in f:
                y = pick(1, M-2)
                if y not in f.values(): f[q] = y
        stats['s4 B3'] += 1
        return f, others
    assert N % 2 and odd_nodes(t) == {'v'} and all(t.ch(x) for x in t.ch('v'))
    c = rng.choice(t.ch('v')); f[c] = -1
    k = len(t.ch(c)); assert k >= 2 and k % 2 == 0
    tt = k//2
    def pairs(h, cs, used):
        assert len(cs) % 2 == 0
        for i in range(0, len(cs), 2):
            for _ in range(200):
                y = pick(h/5, 2*h/5)
                if y not in used and h-y not in used: break
            else: raise AssertionError
            f[cs[i]] = y; f[cs[i+1]] = h-y; used.update((y, h-y))
    v_other = [x for x in t.ch('v') if x != c]
    p_branch = [q for q in others if t.ch(q)]
    free_p = [q for q in others]
    if v_other or p_branch:
        stats['s4 outside'] += 1
        if p_branch and (not v_other or rng.random() < .5): e = rng.choice(p_branch)
        else: e = rng.choice(v_other)
        y = pick(.55*M, .65*M); x = pick(.1*M, .15*M); w = y-x-tt
        f[e] = y
        used = set(f.values())
        if e in v_other:
            rest = [z for z in v_other if z != e]
            partner = rest.pop(); f[partner] = M+1-y
        else:
            rest = list(v_other)
        cs = t.ch(c); es = t.ch(e)
        for i in range(tt): f[cs[i]] = x+i; f[cs[tt+i]] = w+i
        f[es[0]] = x+tt; f[es[1]] = w+tt
        used = set(f.values()); assert len(used) == len(f)
        pairs(M+1, rest, used)
        free_p = [q for q in others if q != e]
        done = {('e', e)}
        special = {c: None, e: es[2:]}
    else:
        stats['s4 below'] += 1
        g = rng.choice([x for x in t.ch(c) if t.ch(x)])
        two = sorted(rng.sample(t.ch(g), 2), key=lambda z: -len(t.ch(z)))
        big, small = two
        gv = pick(.3*M, .4*M)
        order = [g] + [z for z in t.ch(c) if z != g]
        slots = list(range(gv-tt, gv+tt)); slots.remove(gv)
        f[g] = gv
        for z, s in zip(order[1:], slots): f[z] = s
        f[big] = gv+tt; f[small] = tt
        used = set(f.values()); assert len(used) == len(f)
        h = gv+tt
        bs, ss = t.ch(big), t.ch(small)
        assert len(ss) <= len(bs) and len(ss) % 2 == 0
        for i in range(0, len(ss), 2):
            for _ in range(200):
                z = pick(.1*M, .15*M)
                four = [z, h-z+tt, z-tt, h-z]
                if len(set(four)) == 4 and not used & set(four): break
            else: raise AssertionError
            f[ss[i]], f[ss[i+1]], f[bs[i]], f[bs[i+1]] = four; used.update(four)
        special = {c: None, g: [z for z in t.ch(g) if z not in two], big: bs[len(ss):], small: []}
    # free children of p
    used = set(f.values())
    for q in free_p:
        for _ in range(200):
            y = pick(M/20, M)
            if y not in used: break
        f[q] = y; used.add(y)
    # everybody else: pairs, top down
    todo = ['p']
    while todo:
        a = todo.pop(0)
        todo += t.ch(a)
        if a in ('p', 'v'): continue
        rest = special[a] if a in special else t.ch(a)
        if rest: pairs(f[a], rest, used)
    return f, []

def check(par, g, N, v_label=0):
    """par: explicit nodes; g: their numbers (with p). The other numbers are leaves at p."""
    assert g['v'] == v_label
    vals = list(g.values())
    assert len(set(vals)) == len(vals) and min(vals) >= 0 and max(vals) <= N, 'numbers'
    lens = [abs(g[a] - g[b]) for a, b in par.items()]
    assert len(set(lens)) == len(lens) and min(lens) >= 1 and max(lens) <= N, 'lengths'
    P = g['p']
    # the pile: unused u has length |u-P|; P is near N and every number above P is used
    assert N-P < 10**4 and set(range(P+1, N+1)) <= set(vals), "position of p"
    assert set(lens) == {P-z for z in vals if z < P} | set(range(P+1, N+1)), 'pile'
    assert N >= len(par), 'pile size'
    if N < 100000:
        pile = set(range(N+1)) - set(vals)
        assert sorted(lens + [abs(u-P) for u in pile]) == list(range(1, N+1))

def theorem(t, N):
    """labelling of T_b (N edges) with 0 on v; None for the exception"""
    lv = [x for x in t.ch('v') if not t.ch(x)]
    j = len(lv)
    t0 = t.without(lv); N0 = N-j
    a = is_Da(t0)
    if a and not j: return None
    if a:
        stats['s1 direct'] += 1
        l = lv[0]; c = t0.ch('v')[0]
        M = N0+1
        y = pick(.3*M, .4*M, 2)
        f = {'v': M, c: y, l: M-y}
        zs = list(t0.ch(c))
        if len(zs) % 2: f[zs.pop()] = y//2
        for i in range(0, len(zs), 2):
            while True:
                z = pick(y/5, 2*y/5)
                if z not in f.values() and y-z not in f.values(): break
            f[zs[i]] = z; f[zs[i+1]] = y-z
        for q in t0.ch('p'):
            if q != 'v':
                while True:
                    z = pick(1, M)
                    if z not in f.values(): break
                f[q] = z
        f['p'] = 0
        g = {n: M-z for n, z in f.items()}
        N1 = M; extra = lv[1:]; tree1 = t.without(extra)
    else:
        if not bad(t0, N0):
            f = lemma2(t0, N0); f['p'] = 0
            g = {n: N0-z for n, z in f.items()}
        else:
            f, free = section4(t0, N0); f['p'] = 0
            g = {n: N0-(z+1) for n, z in f.items()}
        N1 = N0; extra = lv; tree1 = t0
        assert set(g) == set(t0.nodes())
    check(tree1.par, g, N1)
    for i, l in enumerate(extra, 1): g[l] = N1+i
    assert N1 + len(extra) == N
    check(t.par, g, N)
    return g

@lru_cache(None)
def rooted(n):
    """rooted trees on n nodes as sorted tuples of subtrees"""
    return [tuple(f) for f in forests(n-1)]
@lru_cache(None)
def forests(n, least=(0, 0)):
    if n == 0: return [()]
    out = []
    for s in range(max(1, least[0]), n+1):
        for i, tr in enumerate(rooted(s)):
            if (s, i) < least: continue
            out += [[tr] + list(rest) for rest in forests(n-s, (s, i))]
    return out

def make(vsub, others):
    par = {}; cnt = [0]
    def add(sub, name, up):
        par[name] = up
        for s in sub:
            cnt[0] += 1; add(s, f'n{cnt[0]}', name)
    add(vsub, 'v', 'p')
    for s in others:
        cnt[0] += 1; add(s, f'n{cnt[0]}', 'p')
    return T(par)

def run(t, big):
    for r in range(4):
        N = big + 4*rng.randrange(10**6) + r
        g = theorem(t, N)
        stats['labelled' if g else 'exception'] += 1

def random_branch(budget, shape):
    """nested tuple with about budget nodes"""
    if budget <= 1: return ()
    rest = budget-1; out = []
    while rest > 0:
        s = rng.randrange(1, min(rest, shape)+1); out.append(random_branch(s, shape)); rest -= s
    return tuple(out)

if __name__ == '__main__':
    nmax, nrand = int(sys.argv[1]), int(sys.argv[2])
    trees = 0; exceptions = set()
    for n in range(2, nmax+1):
        for s in range(1, n):
            for vsub in rooted(s):
                for others in forests(n-1-s):
                    t = make(vsub, others); trees += 1
                    before = stats['exception']
                    run(t, 10**12)
                    if stats['exception'] > before:
                        assert len(t.ch('v')) == 1 and is_Da(t), 'unexpected exception'
                        exceptions.add(canon(t.kids, 'p'))
                    if n <= 7: run(t, 20000)
        print(f'  to {n} nodes: {trees} trees', flush=True)
    for i in range(nrand):
        sh = rng.choice([1, 2, 3, 5, 12])
        t = make(random_branch(rng.randrange(2, 40), sh), [random_branch(rng.randrange(1, 12), sh) for _ in range(rng.randrange(0, 3))])
        run(t, 10**15)
    print('exhaustive trees:', trees, ' random:', nrand)
    print('exceptional trees met (all D(a) with v one child):', len(exceptions))
    print(dict(stats))
    print('rows used:', len(used_rows), 'of', len(ROWS), ' unused:', ' '.join(r['id'] for r in ROWS if r['id'] not in used_rows))
