#!/usr/bin/env python3
"""Checks for VANISHING.md. Usage: python3 src/blurred/corner.py   (one thread)
A) the exact corner from many short paths of g+1 nodes with K slots each: every number below the front and every
   place below the top is used once, except the last holes; then how even the far numbers of these holes can be.
B) one node dropped and the two pieces swapped: a slot is equally likely at every position.
C) the cloud: its density and the slots it eats, level by level.
D) second eigenvalue of two steps of the walk of an ordinary stage in the limit picture (no lambda, no eps in it)."""
import bisect, random
import numpy as np

def offsets(kind, g, K, rnd):
    odd = list(range(3, g+1, 2)); even = list(range(2, g+1, 2))
    if kind == 'random': o = rnd.sample(range(2, g+1), K)
    if kind == 'ends':   o = list(range(2, 2+K//2)) + list(range(g+1-(K-K//2), g+1))
    if kind == 'parity': c = rnd.choice([0, 0, K//3, K, K]); o = rnd.sample(odd, c)+rnd.sample(even, K-c)
    assert len(set(o)) == K
    return sorted(o)

CAP = 200                                  # far nodes allowed in one window of g numbers

def corner(g, K, m, kind, seed, seedR0=0, seedR=0):
    """version 2 of the rule. seed: the paths and the greedy choices; seedR0, seedR: the rotations in the two zones."""
    rnd = random.Random(seed); T = g*m/2
    rot = {'R0': random.Random(1000+seedR0), 'R': random.Random(2000+seedR)}; greedy = random.Random(seed+7)
    paths = [offsets(kind, g, K, rnd) for _ in range(m)]
    first = max(range(m), key=lambda i: sum(o <= g/2 for o in paths[i])); P0 = paths.pop(first)
    paths.sort(key=lambda o: sum(x % 2 for x in o))                 # order by the number of slots at odd positions
    paths.insert(0, P0)
    used = [{}, {}]; placeof = {}; far = [set(), set()]; front = [0, 0]
    slots = [[], []]; stock = {'R0': [], 'R': [], 'S': []}; dead = set(); win = {}; holes = []
    starts = passes = 0; last = None; expect = 0; n = 0; turn = 0; madefar = []
    def zone(A):                           # fixed path indices; checked below that the numbers lie in the zone
        lo, hi = A*g/2/T, (A+1)*g/2/T
        return 'R0' if .0405 < lo and hi < .049 else 'R' if .561 < lo and hi < .59 else ''
    Aopen = -int(-1.1*T//g)                # jumped places from this path on stay open
    def ranges(z):                         # interval for the slot x
        if z < 8*g: return 0, g/4
        if z <= .04*T: return 0, z/8
        if z <= .06*T: return z-.04*T, .4*z
        if z < .5*T: return 0, min(z/8, z-.05*T-1)
        if z < .9*T: return max(0, z-.54*T), z/2-.03*T
        return max(0, z-.95*T+1), z-.82*T-1
    def fill(z):
        nonlocal turn
        lo, hi = ranges(z); ends = [turn % 2] if z >= 40*g else [0, 1]
        opts = []
        for e in ends:                     # e: end of the slot
            L = slots[e]; i, j = bisect.bisect_left(L, (lo,)), bisect.bisect_right(L, (hi, 9**9))
            for q in (L[i:j] if j-i < 400 else [L[greedy.randrange(i, j)] for _ in range(400)]):
                y = z-q[0]
                if q[1:] not in dead and y not in used[1-e] and y > max(front) and win.get((1-e, y//g), 0) < CAP: opts.append((e, q))
        assert opts, ('no slot for place', z, z/T)
        e, q = greedy.choice(opts); y = z-q[0]; turn += 1
        dead.add(q[1:]); used[1-e][y] = 1; far[1-e].add(y); win[1-e, y//g] = win.get((1-e, y//g), 0)+1; madefar.append(y)
        assert z not in placeof; placeof[z] = 1
    def hole(z, A, start):
        if A < Aopen: fill(z)
        else: holes.append(z); group[0 if start and A*g < 1.62*T else 1].append(z)
    group = [[], []]; span = {'R0': [], 'R': []}
    for A, sl in enumerate(paths):
        ok = [[o for o in sl if o % 2 == c] for c in (0, 1)]
        gr = set(ok[0][:(len(ok[0])+1)//2] + ok[1][:len(ok[1])//2]); S = set(sl)
        zn = zone(A); r = rot[zn].randrange(g+1) if zn else 0
        for idx in list(range(r+2, g+2)) + list(range(1, r+1)):
            e = n % 2; n += 1
            while front[e] in far[e]: front[e] += 1; passes += 1
            x = front[e]; front[e] += 1
            assert x not in used[e]; used[e][x] = 1
            if zn: span[zn].append(x)
            if idx in S:
                if zn: stock[zn].append((x, e, A, idx))
                elif idx in gr: slots[e].append((x, A, idx))
                else: stock['S'].append((x, e, A, idx))
            if last:
                x0, A0, i0 = last; z = x0+x
                for h in range(expect, z): hole(h, A, 0)
                if A0 == A and i0+1 == idx:
                    assert z not in placeof; placeof[z] = 1
                else: starts += 1; hole(z, A, 1)
                expect = z+1
            last = (x, A, idx)
    for e in (0, 1):
        while front[e] in far[e]: front[e] += 1
        assert all(x in used[e] for x in range(front[e]))
        assert max(far[e]) < front[e]
    assert sorted(holes) == [z for z in range(expect) if z not in placeof]
    assert not [y for y in madefar if .04*T < y <= .05*T or .54*T < y <= .82*T or y >= .95*T]
    assert .04*T < min(span['R0']) and max(span['R0']) <= .05*T and .56*T < min(span['R']) and max(span['R']) <= .61*T
    d = b = 0                              # low minus high stock slots, worst beginning
    for q in sorted(stock['S'], key=lambda q: q[2]): d += 1-2*q[1]; b = max(b, abs(d))
    return dict(T=T, front=tuple(front), top=expect, starts=starts, passes=passes, holes=holes, stock=stock, slots=slots,
                g=g, K=K, m=m, balance=b, group=group)

def final(res):
    g, T = res['g'], res['T']; out = []
    for nm, k in (('R0', 0), ('R', 1)):
        H = np.array(res['group'][k]); S = np.array([q[0] for q in res['stock'][nm]])
        c = np.zeros(g)
        h = np.bincount(H % g, minlength=g); t = np.bincount(S % g, minlength=g)    # pairs (z, x) by z-x mod g
        for r in range(g): c[r] = np.dot(h, t[(np.arange(g)-r) % g])
        out.append((nm, len(H), len(S), round(float(c.min()/c.mean()), 2), round(float(c.max()/c.mean()), 2)))
    return out

def chain():
    dt = .01; n = int(40/dt); ry = np.zeros(n+200); ry[10:100] = 1.0   # first cloud: density 1 on u in (.1,1), both ends
    dep = np.arange(.1, 1, dt); idx = np.rint(dep/dt).astype(int); eaten = 0; rows = []
    for k in range(n-120):
        rz = ry[k//2]; eaten += rz*dt; np.add.at(ry, k+idx, .5*rz/len(dep))
        if k in (200, 400, 800, 1600, 3200): rows.append((k*dt, round(float(ry[k]), 4), round(float(ry[k]*k*dt), 2), round(float(eaten/1.8), 2)))
    return rows

def gap(n):
    u = np.linspace(-1, 6, n); v = u[:, None]+u[None, :]
    W = ((v >= 0) & (v < 10) & (abs(u[:, None]-u[None, :]) <= 2)).astype(float)
    W = W[W.sum(1) > 0][:, W.sum(0) > 0]; d = W.sum(1)
    return np.sort(abs(np.linalg.eigvalsh(W/np.sqrt(np.outer(d, d)))))[-2]**2

if __name__ == '__main__':
    for kind in ('random', 'ends', 'parity'):
        for g, K, m in ((131, 40, 1000), (401, 120, 1000), (131, 60, 6000)):
            r = corner(g, K, m, kind, 1); T = r['T']; h1 = lambda q: q['group'][0]
            h2 = lambda q: q['group'][1]
            print('A', kind, 'g K paths', g, K, m, 'fronts', r['front'], 'starts', r['starts'], 'far nodes', r['passes'], 'last places', len(r['holes']),
                  'stock', len(r['stock']['S']), 'worst low-high', r['balance'])
            a = corner(g, K, m, kind, 1, seedR0=5); b = corner(g, K, m, kind, 1, seedR=5)
            sh = {y-x for x, y in zip(h1(r), h1(a))} if len(h1(r)) == len(h1(a)) else None
            print('   other rotations in R0: first group shifted by', sh, '; other rotations in R: second group the same:', h2(b) == h2(r),
                  '; (zone, places, slots, least/mean, most/mean by remainder mod g)', final(r), flush=True)
    g = 37
    for o in range(1, g+2):
        c = [0]*g
        for r in range(g+1):
            order = list(range(r+2, g+2))+list(range(1, r+1))
            if o in order: c[order.index(o)] += 1
        assert c == [1]*g
    print('B every position once, g =', g)
    print('C (level/T, density, density*level/T, slots eaten / first cloud)', chain())
    print('D', round(float(gap(400)), 3), round(float(gap(800)), 3))
