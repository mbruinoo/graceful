#!/usr/bin/env python3
"""Checks for VANISHING.md. Usage: python3 src/blurred/corner.py   (one thread)
A) the exact corner from many short paths of g+1 nodes with K slots each: every number below the front and every
   place below the top is used once, except the last holes; then how even the far numbers of these holes can be.
B) one node dropped and the two pieces swapped: a slot is equally likely at every position.
C) the cloud: its density and the slots it eats, level by level.
D) second eigenvalue of two steps of the walk of an ordinary stage in the limit picture (no lambda, no eps in it)."""
import random
import numpy as np

def offsets(kind, g, K, rnd):
    if kind == 'random': o = rnd.sample(range(2, g+1), K)
    if kind == 'ends':   o = list(range(2, 2+K//2)) + list(range(g+1-(K-K//2), g+1))
    if kind == 'equal':  o = [2+(g-1)*i//K for i in range(K)]
    assert len(set(o)) == K
    return sorted(o)

def corner(g, K, m, kind, seed):
    rnd = random.Random(seed); T = g*m/2
    used = [{}, {}]; placeof = {}; cloud = [set(), set()]; front = [0, 0]
    slots = []; stock = {'R0': [], 'R': [], 'S': []}; usedslot = set(); holes = []
    starts = passes = 0; last = None; expect = 0; n = 0
    def zone(t): return 'R0' if .04*T < t <= .08*T else 'R' if .55*T < t <= .6*T else ''
    def allowed(y, z):
        if y <= max(front)+1: return False
        t = y/T
        return t < .55 if z < .96*T else .82 < t < .95
    def fill(z):
        opts = [q for q in slots if q[2:] not in usedslot and allowed(z-q[0], z) and (z-q[0]) not in used[1-q[1]]]
        assert opts, ('no slot for place', z, z/T)
        opts.sort(key=lambda q: q[0]); x, e, p, i = rnd.choice(opts[:max(1, len(opts)//2)])   # deep half
        usedslot.add((p, i)); used[1-e][z-x] = 'far'; cloud[1-e].add(z-x)
        assert z not in placeof; placeof[z] = 1
    def hole(z):
        if z < 1.1*T: fill(z)
        else: holes.append(z)
    for A in range(m):
        sl = offsets(kind, g, K, rnd)
        if A == 0 and sum(o <= g/2 for o in sl) < K/2: sl = sorted(g+2-o for o in sl)
        S = set(sl); cnt = 0; zn = zone(max(front)); r = rnd.randrange(g+1) if zn else 0
        for idx in list(range(r+2, g+2)) + list(range(1, r+1)):
            e = n % 2; n += 1
            while front[e] in cloud[e]: front[e] += 1; passes += 1
            x = front[e]; front[e] += 1
            assert x not in used[e]; used[e][x] = (A, idx)
            if idx in S:
                cnt += 1; q = (x, e, A, idx)
                (stock[zn] if zn else slots if cnt % 2 else stock['S']).append(q)
            if last:
                x0, A0, i0 = last; z = x0+x
                for h in range(expect, z): hole(h)
                if A0 == A and i0+1 == idx:
                    assert z not in placeof; placeof[z] = 1
                else: starts += 1; hole(z)
                expect = z+1
            last = (x, A, idx)
    for e in (0, 1):
        while front[e] in cloud[e]: front[e] += 1
        assert all(x in used[e] for x in range(front[e]))
    assert sorted(holes) == [z for z in range(expect) if z not in placeof]
    return dict(T=T, front=tuple(front), top=expect, starts=starts, passes=passes, greedy=len(usedslot),
                of=len(slots), holes=holes, stock=stock, g=g, K=K, m=m)

def final(res):
    g, T = res['g'], res['T']; out = []
    for nm, lo, hi in (('R0', 1.1, 1.64), ('R', 1.64, 2.1)):
        H = [z for z in res['holes'] if lo*T <= z < hi*T]; S = res['stock'][nm]
        ys = np.array([z-x for z in H for (x, e, A, i) in S])
        l, h = np.quantile(ys, .3), np.quantile(ys, .7); k = int((h-l)//g)
        ys = ys[(ys >= l) & (ys < l+k*g)]; c = np.bincount((ys % g).astype(int), minlength=g)
        mean = c.mean(); out.append((nm, len(H), len(S), round(float(mean), 1), round(float(c.min()/mean), 2), round(float(c.max()/mean), 2)))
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
    for kind in ('random', 'ends', 'equal'):
        for g, K, m in ((131, 120, 300), (401, 120, 300), (401, 120, 1600)):
            r = corner(g, K, m, kind, 1)
            print('A', kind, {k: r[k] for k in ('g', 'K', 'm', 'front', 'top', 'starts', 'passes', 'greedy', 'of')}, 'last holes', len(r['holes']),
                  'stock low/high', [sum(q[1] == e for q in r['stock']['S']) for e in (0, 1)])
            print('   (zone, holes, slots, pairs per residue mod g, least/mean, most/mean)', final(r), flush=True)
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
