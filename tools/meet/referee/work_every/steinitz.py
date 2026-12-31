#!/usr/bin/env python3
"""Exact-rule Steinitz ordering (Grinberg-Sevastyanov elimination, grouped by type), then rerun all checks."""
import sys, random, math
import refA

def null4(c):   # c: 4 columns (x,y,1); signed 3x3 minors give a null vector
    def det(a, b, d):
        return a[0]*(b[1]-d[1]) - b[0]*(a[1]-d[1]) + d[0]*(a[1]-b[1])
    return (det(c[1], c[2], c[3]), -det(c[0], c[2], c[3]), det(c[0], c[1], c[3]), -det(c[0], c[1], c[2]))

def order(vec):
    """vec: list of integer (x,y) with zero sum; returns an order with prefix sums <= 2 max|.|"""
    types = {}
    for i, v in enumerate(vec): types.setdefault(v, []).append(i)
    T = list(types); n = {t: len(types[t]) for t in T}
    total = len(vec); out = []
    z = {t: n[t]*(total-2)/total for t in T}
    EPS = 1e-7
    while total > 3:
        f = (total-3)/(total-2)
        free = []
        for t in T:
            z[t] *= f
            if EPS < z[t] < n[t]-EPS: free.append(t)
        while len(free) > 3:
            four = free[-4:]
            d = null4([(t[0], t[1]) for t in four])
            if max(map(abs, d)) == 0:           # rank < 3: first three dependent
                a, b, c = [(t[0], t[1]) for t in four[:3]]
                # collinear points: a - b and c - b parallel
                k = 0 if a[0] != c[0] else 1
                d = (c[k]-b[k], a[k]-c[k], b[k]-a[k], 0)
                assert max(map(abs, d)) > 0
            step = min(((n[t]-z[t])/di if di > 0 else z[t]/-di) for t, di in zip(four, d) if di)
            for t, di in zip(four, d):
                z[t] += step*di
            del free[-4:]
            free += [t for t in four if EPS < z[t] < n[t]-EPS]
        t = max(T, key=lambda t: n[t]-z[t])
        assert n[t]-z[t] >= 1-1e-4, (n[t]-z[t], total)
        out.append(types[t].pop()); n[t] -= 1; total -= 1
        z[t] = min(z[t], n[t])
        if n[t] == 0: T.remove(t)
    for t in T: out += types[t]
    return out[::-1]

def run(job):
    name, N, variant = job
    r = random.Random(hash((N, variant)) & 0xffff)
    E = refA.FAM[name](N, r)
    perm = list(range(N)); r.shuffle(perm); E = [(perm[a], perm[b]) for a, b in E]
    root = perm[0] if variant == 0 else r.randrange(N)
    R = refA.check(N, E, root=root, rng=None if variant == 0 else r, order=order)
    return (name, N, variant, 'sigma', R['sig'], 'k', R['k'], 'err', R['err'], 'bound', R['bound'], 'drift/h %.2f' % (R['drift']/R['h']), R['fails'])

if __name__ == '__main__':
    for name in ('pref', 'recursive', 'uniform', 'br_rand', 'cat_skew', 'spider_mixed'):
        for N in (1000, 10000, 100000):
            for v in (0, 1):
                print(run((name, N, v)), flush=True)
