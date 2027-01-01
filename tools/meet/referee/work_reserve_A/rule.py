"""Packets, the rule (ranges, sizes, coincidences) and the loads, for leaves and paths. From notes/proofs/reserve.md only."""
import itertools, random
from fractions import Fraction as F
rnd = random.Random(3)
def even(p): return sum(p[i] > p[j] for i in range(len(p)) for j in range(i)) % 2 == 0
def sgn(x): return (x > 0) - (x < 0)
CFG = {'leaf': dict(pts=3, V=(0,1,3), W=(0,1,5), S={1,2,3}, cols=[(1,0),(2,0),(2,1)]),
       'path': dict(pts=4, V=(0,1,3,7), W=(0,2,13,18), S={1,2,3,4,6,7}, cols=[(1,0),(2,0),(3,0),(2,1),(3,2),(1,3)])}
# points 0, Z, X, Y = 0, 1, 2, 3
for kind, c in CFG.items():
    P = [p for p in itertools.permutations(range(c['pts'])) if c['pts'] == 3 or even(p)]
    for u, v in c['cols']: assert sorted(c['V'][p[u]] - c['V'][p[v]] for p in P) == sorted([s for s in c['S']] + [-s for s in c['S']])
    w = [c['W'][u] - c['W'][v] for u, v in c['cols']]
    pr = [r * a for a in w for s in c['S'] for r in (s, -s)]; assert len(set(pr)) == len(pr)
    print(kind, 'V1, V2 hold; largest displacement in K:', 100 * (max(pr) + max(map(abs, w))) + 6 * max(c['S']))
M = 3 * 10 ** 17 + 12345; K = M // (3 * 10 ** 7); k0 = K // 100; J = 8 * M // 10
cen = {'leaf': [0, M // 2, 501 * M // 1000], 'path': [0, M // 2, 501 * M // 1000, 503 * M // 1000]}
bc = 499 * M // 1000; g = bc - M // 2
def rule(kind, col, t, eps):
    """potentials of a completion, point 0 at 0"""
    u, v = CFG[kind]['cols'][col]           # entry = pot[u]-pot[v] = t
    pot = {v: 0, u: t}
    rest = [p for p in range(CFG[kind]['pts']) if p not in pot]
    if kind == 'leaf' or abs(t) <= 7 * M // 100 or (u, v) == (3, 2): base = t // 2
    else:
        e = 0 if 0 in (u, v) else 1; o = u if e == v else v
        base = pot[e] + sgn(pot[o] - pot[e]) * (abs(t) // 15)
    for p, x in zip(rest, eps): pot[p] = base + x
    return [pot[p] - pot[0] for p in range(CFG[kind]['pts'])]
def row(kind, pot):
    if kind == 'leaf':
        a, x = cen[kind][1] + pot[1], cen[kind][2] + pot[2]; return [a, x], [x - a]
    a, b, x, y = M // 2 + pot[1], bc + pot[1], cen[kind][2] + pot[2], cen[kind][3] + pot[3]
    return [a, b, x, y], [x - a, y - x, b - y]
def prescr(kind, col):
    h = 49 * M // 100
    if kind == 'leaf':
        if col == 0: return 1 - M // 2, M - M // 2
        if col == 1: return 1 - cen[kind][2], M - cen[kind][2]
        return -h, J - (cen[kind][2] - M // 2)
    if col == 0: return -4 * M // 100, 4 * M // 100
    if col == 1: return -cen[kind][2], M - cen[kind][2]
    if col == 4: return -h, J - (cen[kind][3] - cen[kind][2])
    return -h, h
def lenc(kind, col):
    c = cen[kind]
    return {('leaf',2): c[2]-M//2}.get((kind,col)) if kind=='leaf' else {3: c[2]-M//2, 4: c[3]-c[2], 5: bc-c[3]}.get(col)
for kind in CFG:
    nf = CFG[kind]['pts'] - 2; big = zmax = 0; lo, hi = M, 0; tests = 0
    for col, (u, v) in enumerate(CFG[kind]['cols']):
        a, b = prescr(kind, col)
        ts = [a, a+1, b, b-1, 0, 1, -1, K, -K, 2*K, -2*K, 7*M//100, 7*M//100+1, -7*M//100-1] + [rnd.randint(a, b) for _ in range(1500)] + [rnd.randint(-5*K, 5*K) for _ in range(300)]
        for t in ts:
            if not a <= t <= b: continue
            lc = lenc(kind, col)
            if lc is not None and (lc + t == 0 or (kind == 'path' and lc + t == g)): continue
            for eps in itertools.product((-k0, 0, k0), repeat=nf):
                pot = rule(kind, col, t, eps); nums, lens = row(kind, pot); tests += 1
                assert pot[u] - pot[v] == t
                mid = kind == 'leaf' or abs(t) <= 7*M//100 or (u, v) == (3, 2)
                for c2, (p, q) in enumerate(CFG[kind]['cols']):
                    d = pot[p] - pot[q]
                    if c2 != col:
                        assert abs(d) <= max(K, F(53,100)*abs(t) if mid else F(934,1000)*abs(t)) and abs(d) <= F(469,1000)*M
                        x, y = prescr(kind, c2); assert x <= d <= y
                assert all(0 <= z <= M for z in nums) and all(abs(z) <= J for z in lens)
                if kind == 'leaf':
                    given = {0: 0, 1: 1}.get(col)
                    for i, z in enumerate(nums):
                        if i != given: lo = min(lo, z); hi = max(hi, z); assert .09*M <= z <= .91*M
                else: zmax = max(zmax, abs(pot[1])) if col else zmax; assert all(.45*M <= z <= .55*M for z in nums[:2])
    print(kind, f'rule: {tests} completions, sizes and ranges hold;', f'other numbers in [{lo/M:.4f}, {hi/M:.4f}]M' if kind=='leaf' else f'Z at most {zmax/M:.4f}M')
# coincidences: each condition as a linear form in the free numbers; is it ever an identity, and how many are there?
for kind in CFG:
    nf = CFG[kind]['pts'] - 2; worst = 0; consts = set()
    for col in range(len(CFG[kind]['cols'])):
        a, b = prescr(kind, col)
        for t in [a, b, K, -K, a//3, b//3, 1, -g, 2*g] + [rnd.randint(a, b) for _ in range(60)]:
            lc = lenc(kind, col)
            if not a <= t <= b or (lc is not None and (lc+t == 0 or (kind=='path' and lc+t == g))): continue
            def conds(eps):
                n, l = row(kind, rule(kind, col, t, eps)); o = []
                nm = 'ax' if kind == 'leaf' else 'abxy'
                o += [(nm[i]+'='+nm[j], n[i]-n[j]) for i in range(len(n)) for j in range(i) if not (kind=='path' and (i,j)==(1,0))]
                o += [(f'l{i}={s}l{j}', l[i]-s*l[j]) for i in range(len(l)) for j in range(i) for s in (1,-1)]
                if kind == 'path': o += [(f'l{i}=g', l[i]-g) for i in range(3)]
                else: o += [(f'{nm[i]}={s}l', n[i]-s*l[0]) for i in range(2) for s in (1,-1)]
                return o
            base = conds((0,)*nf); var = [conds(tuple(int(i==j) for i in range(nf))) for j in range(nf)]
            live = 0
            for z, (name, val) in enumerate(base):
                co = [w[z][1]-val for w in var]
                if any(co): live += 1; assert all(abs(c) <= 2 for c in co)
                else: consts.add((CFG[kind]['cols'][col], name)); assert val != 0, (kind, col, t, name)
            worst = max(worst, live)
    print(kind, 'coincidences: at most', worst, 'equations; constant but never zero:', sorted(consts))
# loads: how many t give one value of another entry, for a fixed free number (text: 16)
mm = 3000; cnt = {}
for t in range(-490, 491):
    T = t; v = T//2 if abs(T) <= 70 else sgn(T)*(abs(T)//15)
    cnt[v] = cnt.get(v, 0)+1
print('values of t for one value of an entry, model:', max(cnt.values()), '(text 16; 10^-6 theta leaves a factor above 50)')
