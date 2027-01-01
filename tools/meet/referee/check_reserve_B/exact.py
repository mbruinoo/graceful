"""Reader B's checks of the finite parts of notes/proofs/reserve_B.md, written from the statements; exact integers and fractions."""
import itertools, random
from fractions import Fraction as Fr
from collections import Counter
import numpy as np
rnd = random.Random(5)
KINDS = {  # points 0..k'; columns (head, tail); V, S, W; centres in thousandths of M; length columns
 'leaf': dict(n=3, cols=[(1,0),(2,0),(2,1)], V=(0,1,3), S=(1,2,3), W=(0,1,5), cen=(500,501), L=[2]),
 'path': dict(n=4, cols=[(1,0),(2,0),(3,0),(2,1),(3,2),(1,3)], V=(0,1,3,7), S=(1,2,3,4,6,7), W=(0,2,13,18), cen=(500,501,503,499), L=[3,4,5])}
def perms(n):
    for p in itertools.permutations(range(n)):
        if n == 3 or sum(p[i] > p[j] for i in range(n) for j in range(i+1, n)) % 2 == 0: yield p
def setup(kind, M):
    d = KINDS[kind]; c = [x*M//1000 for x in d['cen']]
    if kind == 'leaf': return d, [c[0], c[1], c[1]-c[0]], None
    return d, [c[0], c[1], c[2], c[1]-c[0], c[2]-c[1], c[3]-c[2]], c[3]-c[0]
disp = lambda d, p: [p[a]-p[b] for a, b in d['cols']]
def objs(kind, cen, g, D):
    e = [x+c for x, c in zip(D, cen)]
    if kind == 'leaf': return [('A', e[0]), ('P', e[1]), ('D', abs(e[2]))]
    return [('A', e[0], e[0]+g), ('P', e[1]), ('P', e[2])]+[('D', abs(x)) for x in e[3:]]
# 1. packets: (V1), (V2); real packets at M = 3*10^10, K = 1000: all integers different, one row left out frees exactly the ports
for kind in KINDS:
    d = KINDS[kind]; h = len(d['cols']); P = list(perms(d['n'])); M = 3*10**10; K = M//(3*10**7)
    for a, b in d['cols']: assert sorted(d['V'][p[a]]-d['V'][p[b]] for p in P) == sorted([s for s in d['S']]+[-s for s in d['S']])
    Wd = disp(d, d['W']); r = [s*w for w in Wd for s in d['S']]; assert len({abs(x) for x in r}) == len(r)
    d, cen, g = setup(kind, M); far = 0
    for trial in range(60):
        lim = 6*K
        while True:
            U = (0,)+tuple(rnd.choice([rnd.randint(-lim, lim), rnd.choice([-lim, 0, lim])]) for _ in range(d['n']-1)); t = disp(d, U)
            if max(map(abs, t)) <= lim: break
        rows = []
        for i in range(h):
            e = 100*K*Wd[i]+t[i]; rows += [disp(d, [e*d['V'][p[j]]-100*K*d['W'][j] for j in range(d['n'])]) for p in P]
        far = max(far, max(abs(x) for q in rows for x in q)); have = Counter(o for q in rows for o in objs(kind, cen, g, q)); assert max(have.values()) == 1
        num = [x for o in have if o[0] != 'D' for x in o[1:]]; ln = [o[1] for o in have if o[0] == 'D']
        assert len(num) == len(set(num)) and min(num) > 0 and max(num) < M and 0 < min(ln) and max(ln) < .8*M and (kind == 'path' or not set(num) & set(ln))
        Up = [x+100*K*w for x, w in zip(U, d['W'])]; new = []
        for s in d['S']:
            for p in P:
                if s == 1 and p == tuple(range(d['n'])): continue
                new.append(disp(d, [s*Up[p[j]]-100*K*d['W'][j] for j in range(d['n'])]))
        got = Counter(o for q in new for o in objs(kind, cen, g, q)); assert have-got == Counter(objs(kind, cen, g, t)) and not got-have
    assert far <= 14442*K; print(f'1. {kind}: (V1), (V2); 60 sets of {h} packets, all integers different, farthest {far/K:.0f}K; exactly the {h} ports come free')
# 2. (R3) by linear algebra: which coincidences do not depend on the free numbers?
def forms(kind, given):
    d = KINDS[kind]; names = ['a', 'x', 'x-a'] if kind == 'leaf' else ['a', 'x', 'y', 'x-a', 'y-x', 'b-y']
    num = {'a': {'a': 1}, 'x': {'x': 1}}
    if kind == 'path': num.update(y={'y': 1}, b={'a': 1, 'g': 1})
    sub = lambda p, q, s=-1: {k: v for k in {**p, **q} if (v := p.get(k, 0)+s*q.get(k, 0))}
    ln = {n: sub(num[n[0]], num[n[2]]) for n in names if '-' in n}
    eq = {f'{p}={q}': sub(num[p], num[q]) for p, q in itertools.combinations(num, 2) if {p, q} != {'a', 'b'}}
    if kind == 'path':
        for p, q in itertools.combinations(ln, 2): eq[f'{p}={q}'] = sub(ln[p], ln[q]); eq[f'{p}=-({q})'] = sub(ln[p], ln[q], 1)
        for p in ln: eq[f'{p}=g'] = sub(ln[p], {'g': 1})
    else:
        for p in num:
            for s in (1, -1): eq[f'{p}={"" if s > 0 else "-"}(x-a)'] = sub(num[p], ln['x-a'], -s)
    # put in the given entry: eliminate one letter
    f = {**num, **ln}[given]; z = next(k for k in f if k != 'g'); rest = {k: -v*f[z] for k, v in f.items() if k != z}; rest['t'] = f[z]; fixed = []
    for n, e in eq.items():
        c = e.get(z, 0); e = {k: v for k, v in e.items() if k != z}; e = sub(e, {k: c*v for k, v in rest.items()}, 1)
        free = {k: v for k, v in e.items() if k in 'axy'}; assert all(abs(v) <= 3 for v in free.values())
        if not free: fixed.append((n, e))
    return len(eq), fixed
for kind in KINDS:
    for given in (['a', 'x', 'x-a'] if kind == 'leaf' else ['a', 'x', 'y', 'x-a', 'y-x', 'b-y']):
        n, fx = forms(kind, given); vals = {tuple(sorted(e.items())) for _, e in fx}
        ok = {(('t', 1),), (('t', -1),), (('g', 1), ('t', -1)), (('g', -1), ('t', 1))}   # never () : no coincidence holds always
        assert vals <= ok, (kind, given, fx)
        print(f'2. {kind}, given {given}: {n} equations; not depending on the free numbers: '+(', '.join(f'{a} (means {"t = 0" if "g" not in e else "t = g"})' for a, e in fx) or 'none'))
# 3. the rule at the ends of its ranges, all completions counted
M = 6*10**11; K = M//(3*10**7); q0 = K//100; q = 2*q0+1; worst = {}
for kind in KINDS:
    d, cen, g = setup(kind, M); bad = {}; lo = 1 if kind == 'leaf' else 0; E = np.arange(-q0, q0+1); num = 0
    for c, (hd, tl) in enumerate(d['cols']):
        L = c in d['L']; top = (4 if kind == 'path' else 49)*M//100 if c == 0 else 49*M//100
        ts = [s*x for s in (1, -1) for x in (0, 1, 2, K-1, K, K+1, 7*M//100-1, 7*M//100, 7*M//100+1, 8*M//1000, 4*M//1000, top)]
        if kind == 'path' and c == 0: ts = [t for t in ts if abs(t) <= top]+[s*5*M//100 for s in (1, -1)]
        ts += [rnd.randint(-top, top) for _ in range(6)]
        if c == 1 or (kind == 'leaf' and c == 0): ts += [v-cen[c] for v in (lo, lo+1, M-1, M)]
        if (kind, c) in (('leaf', 2), ('path', 4)): ts += [v-cen[c] for v in (1, 2, 8*M//10-1, 8*M//10)]
        if L: ts += [s*v-cen[c] for s in (1, -1) for v in (1, 2, abs(g or 1)-1, abs(g or 1)+1, 2*abs(g or 1))]
        for t in ts:
            if L and (t+cen[c] == 0 or t+cen[c] == g): continue
            p = [None]*d['n']; p[tl], p[hd] = 0, t; free = [i for i in range(d['n']) if p[i] is None]
            first = kind == 'leaf' or abs(t) <= 7*M//100 or c == 4
            if first: base = t//2
            else: e = [i for i in (tl, hd) if i in (0, 1)]; assert len(e) == 1; o = hd+tl-e[0]; base = p[e[0]]+(p[o]-p[e[0]])//15
            G = np.meshgrid(*[E]*len(free), indexing='ij')
            for i, x in zip(free, G): p[i] = base+x
            D = [np.broadcast_to(p[a]-p[b], G[0].shape) for a, b in d['cols']]; v = [x+y for x, y in zip(D, cen)]
            bound = max(K, .53*abs(t)) if first else .934*abs(t)
            for i, x in enumerate(D):
                if i != c: assert np.abs(x).max() <= bound and np.abs(x).max() <= 49*M//100, (kind, c, t, i)
            if kind == 'path': assert c == 0 or np.abs(D[0]).max() <= 4*M//100
            nums = [v[0], v[1]] if kind == 'leaf' else [v[0], v[0]+g, v[1], v[2]]; ln = [v[i] for i in d['L']]
            assert all(x.min() >= lo and x.max() <= M for x in nums) and all(np.abs(x).max() <= 8*M//10 for x in ln)
            no = np.zeros(G[0].shape, bool)
            for x, y in itertools.combinations(nums, 2): no |= x == y
            for x in ln: no |= x == 0
            for x, y in itertools.combinations(ln, 2): no |= np.abs(x) == np.abs(y)
            if kind == 'path':
                for x in ln: no |= x == g
            else:
                for x in nums: no |= x == np.abs(ln[0])
            r = no.sum()/q**(len(free)-1); worst[kind] = max(worst.get(kind, 0), r); num += no.size; assert r <= (14 if kind == 'path' else 5)
    print(f'3. {kind}: {num} completions at the ends of the ranges: sizes, ranges, prescriptions hold; refused at most {worst[kind]:.1f} q^(j-1)')
# 4. the offer at one integer of a leaf window, number and length together; a neighbour on local number 0
for _ in range(200):
    th = Fr(rnd.randint(1, 30), 100); p, p2 = Fr(rnd.randint(1, 20), 100), Fr(rnd.randint(1, 20), 100)
    for packet in (0, 1):
        idle = 1-th*packet; both = idle*Fr(1, 2)*(2*p/idle)*(2*p2/idle); one = idle*Fr(1, 2)*(2*p/idle); assert one == p and both == 2*p*p2/idle >= p*p2
H = 200000; pr = .2; G = np.random.default_rng(1); par = G.random(H) < .5; num = ~par & (G.random(H) < 2*pr); ln = ~par & (G.random(H) < 2*pr)
for kk, c in ((1, [0]), (2, [0, 70001]), (3, [0, 70001, 190000])):
    x = np.arange(2*H//5, 3*H//5, 2); ok = num[x].copy(); ds = [np.abs(x-v) for v in c]
    for z in ds: ok &= ln[z]
    for a, b in itertools.combinations(ds, 2): assert (a == b).sum() <= 1; ok &= a != b
    assert ok.sum() >= pr**(kk+1)*H/20; print(f'4. leaf, {kk} given numbers with 0 among them: {ok.sum()} choices, bound p^(k+1)H/20 = {pr**(kk+1)*H/20:.0f}')
# 5. constants, in exact fractions, for theta = 10^-25 times 1, 1/10, ... (theta is never larger)
for z in range(0, 60, 7):
    th = Fr(1, 10**(25+z)); rho = Fr(1, 10**150)*th**24; p1 = Fr(1, 10**19)*th; q = Fr(1, 18*10**8); Kf = Fr(1, 3*10**7)
    assert q*q*th/2 >= p1 and q*th/2 >= p1
    T3 = 25**27*Fr(25, 24)*480*25*216*(2*rho+rho/10**6); assert T3 <= 10**45*2*rho*(1+Fr(1, 10**6))
    bad = 3*T3
    assert bad <= q*p1**5/8 and bad <= q*p1**2/8 and 2*bad <= Fr(9, 1000)*p1**2/2/2 and bad <= Fr(1, 400)*p1/2 and bad <= q*th**5/8
    assert 24*(42*T3+72*rho)*(1+Fr(1, 10**6)) <= th**24*Kf/12
    assert 2500*rho/10**6*(1+Fr(1, 10**6)) <= rho/100
for g0, name in ((Fr(1), 'gamma = 1'),):
    assert 128*2*Fr(1, 10**25)*(3*10**7)**3 <= g0
assert Fr(934, 1000)**30*49 <= 7 and Fr(53, 100)**24*Fr(7, 100) <= Fr(1, 3*10**7) and Fr(53, 100)**28*Fr(1, 2) <= Fr(1, 3*10**7)
for n in range(1, 2000): assert 6*n+6+36*(75*n+2) <= 480*6*n and 3*n+6*(75*n+2) <= 480*3*n
assert Fr(20)*6*6/(14*10**8) < 1 and 36*Fr(17, 10)/(14*10**8) <= Fr(1, 10**6) and 3*5**4*Fr(1, 10**4) <= Fr(19, 100)
print('5. constants of sections 3, 4, 7 hold')
# 6. Lemma P: rows of its table for random laws with L1 to L3, all numbers summed
worst = Counter()
for _ in range(60):
    H = rnd.choice([60, 90, 120]); R = H//rnd.choice([3, 5, 8]); w = Fr(R, H); tau = Fr(1, rnd.choice([2, 4, 10])); law = []
    for v in range(4):
        z = rnd.randint(-R, H-1); f = np.zeros(H)
        for e in range(R+1):
            if 0 <= z+e-R//2 < H: f[z+e-R//2] += 1/(R+1)
        if rnd.random() < .3: f = np.minimum(1.5*f, 1)              # a complete window
        if rnd.random() < .3: a = rnd.randrange(H); f[a] += 1/float(tau*H)  # an open one
        m = rnd.random(); new = np.zeros(H); s = rnd.sample(range(H), H//5); new[s] = 5/H
        law.append(f+m*new)
    B = 5/float(w*tau); be = 2*B; u, v, x, y = law; idx = np.arange(H); dist = np.abs(idx[:, None]-idx[None])
    def edge(f, g): return np.array([(np.outer(f, g)*(dist == l)).sum() for l in range(1, H)])
    worst['two nodes'] = max(worst['two nodes'], np.outer(u, v).max()/(be/H)**2)
    worst['{v},{v,w}'] = max(worst['{v},{v,w}'], max((u[i]*sum(v[j] for j in {i-l, i+l} if 0 <= j < H)) for i in idx for l in range(1, H))/(2*be**2/H**2))
    eu = edge(u, v); worst['{v},{u,w}'] = max(worst['{v},{u,w}'], x.max()*eu.max()/(2*be**3/H**2))
    side = lambda f: np.array([[sum(f[j] for j in {i-l, i+l} if 0 <= j < H) for l in range(1, H)] for i in idx])
    worst['{u,v},{v,w}'] = max(worst['{u,v},{v,w}'], (side(u).T@(v[:, None]*side(x))).max()/(4*be**3/H**2))
    worst['{u,v},{w,z}'] = max(worst['{u,v},{w,z}'], eu.max()*edge(x, y).max()/(4*be**4/H**2))
assert max(worst.values()) <= 1; print('6. Lemma P, share of each bound reached: '+', '.join(f'{k} {v:.3f}' for k, v in worst.items()))
