#!/usr/bin/env python3
"""Row 'next' of section 8: two piles with one common neighbour z, on the numbers 0 and 1 (in the middle coordinates), no class mod P at all.
The way v ... z and the two piles are numbered from the ends in zigzag; then, from the top down, the free number l+1 either pays l (a leaf at 1)
or l pays itself (a leaf at 0). One node, the tuner, sets how long each of the two zones is."""
import random
from three import Clash

def next_row(t, q, p, rnd):
    v, N = t.v, t.N; Q = [v]+t.up(q, {v})[0]; w, s = t.up(p, set(Q)); L = len(Q)-1
    if s == q and len(w) == 2: way = Q+w                               # v .. q, z, p
    elif len(w) == 1 and L and s == Q[-2]:                             # v .. z, then both piles, in either order
        way = Q+w
        if rnd.random() < .5: way[-2:] = way[:-3:-1]
    else: raise Clash('next')
    side = [i % 2 for i in range(len(way))]
    if s != q: side[-1] = side[-2]
    kids = {x: [y for y in t.adj[x] if t.par[y] == x and y not in way] for x in range(t.n)}
    big = []                                                           # possible tuners: children of a node that is not low
    for i, x in enumerate(way):
        if side[i] != side[-1]: big += kids[x]
        for y in kids[x]:
            st = [y]
            while st: a = st.pop(); st += kids[a]; big += kids[a]
    if not big: raise Clash('no tuner')
    tn = rnd.choice(big); seq = []; ends = set()
    for i, x in enumerate(way):
        if i and side[i] != side[i-1]:
            k = [y for y in kids[way[i-1]] if y != tn]
            for y in rnd.sample(k, min(len(k), rnd.choice((0, 0, 1, 1, 2)))): seq.append((y, side[i])); ends.add(y)
        seq.append((x, side[i]))
    low = [x for x, b in seq if b == side[-1]]; top = [x for x, b in seq if b != side[-1]]; e = len(low)-2
    if low[-2:] != way[-1:-3:-1][::-1] and set(low[-2:]) != {p, q}: raise Clash('next order')
    base = {x: i-e for i, x in enumerate(low)}; base.update({x: N-e-i for i, x in enumerate(top)}); M = N-e-len(top)
    one = low[-1]; zero = low[-2]; A = t.size[one]; seed = rnd.random(); T = rnd.randrange(3, M)
    order = [x for x, b in seq]
    for it in range(8):
        r = random.Random(seed); cut = [T]; zone1 = lambda x: x > cut[0] or x < cut[-1]      # is l = x paid from 1?
        num = dict(base); todo = list(order); T0 = T
        while todo:
            x = todo.pop(); g = num[x]; k = [y for y in kids[x] if y not in ends]; r.shuffle(k)
            if tn in k: k.remove(tn); num[tn] = T; todo.append(tn); cut[1:] = [abs(g-T)]
            if base.get(x, 9) < 2:
                for y in k:
                    for _ in range(40):
                        num[y] = r.randrange(2, M+1)
                        if zone1(num[y]) == (g == 1): break
            else:
                while len(k) > 1:
                    for _ in range(40):
                        a = r.randrange(1, max(2, g)); z1 = zone1(a)
                        if z1 == zone1(g-a): break
                    num[k.pop()] = a; num[k.pop()] = g-a+z1
                if k: z1 = zone1(g//2); num[k[0]] = (g+1+(0 if g % 2 else r.choice((1, 1, 1, 3))))//2 if z1 else (g-(g % 2)-(0 if r.random() < .6 else 2*r.randrange(1, 4)))//2
            todo += [y for y in kids[x] if y not in ends and y != tn]
        ns = set(num.values()); ls = {abs(num[a]-num[b]) for a, b in t.E}
        if len(ns) < t.n or len(ls) < t.n-1 or 0 in ls or any(not 2 <= num[x] <= M for x in num if x not in base) or any(l > M and (a not in base or b not in base) for a, b in t.E for l in [abs(num[a]-num[b])]): raise Clash('next: taken')
        c = 0; C = 0; ok = True; lv = []
        for l in range(M, 0, -1):
            n_ = l not in ns; f_ = l not in ls
            if c:
                if not f_: ok = False; break
                lv.append((one, l+1)); C += 1; c = n_
            elif f_:
                if not n_: ok = False; break
                lv.append((zero, l))
            else: c = n_
        if not ok or c: raise Clash('next: flux')
        if C == A:
            lowv = base[v] == -e
            return {x: (a+e if lowv else N-e-a) for x, a in num.items()}, [(h, x+e if lowv else N-e-x) for h, x in lv]
        if (C-A) % 2: T += (C-A)//2+r.choice((0, 1)) if it < 3 else 0
        else: T += (C-A)//2
        if T == T0: raise Clash('next: odd')
        if not 2 <= T <= M: raise Clash('next: range')
    raise Clash('next: count')
