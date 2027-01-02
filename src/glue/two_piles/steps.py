#!/usr/bin/env python3
"""Piles on 0 and 1 (a leaf with number x has length x, or x-1) and piles on 0 and 2. notes/zero_two_piles.md, sections 4 and 5."""
from core import Clash, Gap, Ends

def deal(num, t, M, zero, one, d, ends):
    """from the top down: number l+d waits and pays l from the pile on d, or l pays itself from the pile on 0"""
    ns = set(num.values()); ls = {abs(num[a]-num[b]) for a, b in t.E}; lv = []
    if sum(0 < a <= M for a in ns) != t.n-sum(a <= 0 or a > M for a in ends) or len(ns) < t.n or len(ls) < t.n-1 or 0 in ls: raise Clash('taken')
    if any(abs(num[a]-num[b]) > M for a, b in t.E if 0 < num[a] <= M or 0 < num[b] <= M): raise Clash('long')
    for r in range(d):
        wait = None
        for l in range(M, 0, -1):
            if l % d != r: continue
            n_, f_ = l not in ns, l not in ls
            if wait is not None:
                if not f_: raise Clash('flux')
                lv.append((one, wait)); wait = l if n_ else None
            elif f_:
                if not n_: raise Clash('flux')
                lv.append((zero, l))
            elif n_: wait = l
        if wait is not None: raise Clash('flux')
    return lv

def shift1(t, rnd, Q, push, zero, one):
    """Q = v .. z; then the pile 'zero' on 0 and the pile 'one' on 1. A child of a top node, or a grandchild of the pile on 1, is the tuner"""
    import random
    push = dict(push); push[len(Q)-1] = push.get(len(Q)-1, [])+[zero]; E = Ends(t, Q+[one], push, 1); M = E.M; A = t.size[one]; B = t.size[zero]
    tiny = min(A, B) < 100*t.n
    off = {x: [y for y in t.ch[x] if y not in E.num] for x in range(t.n)}; w0 = max(4, min(A, B)*3//2 if tiny and rnd.random() < .6 else min(A, B)//4); seed = rnd.random()
    tops = [(y, x) for x in E.top for y in off[x]]; T = None
    for it in range(12):
        r = random.Random(seed); num = dict(E.num); up = []; dn = []; todo = []           # lengths and numbers in use
        def bit(a): return 1+sum(l >= a for l in up)-sum(n >= a for n in dn)
        def note(y, x, a): num[y] = a; dn.append(a); up.append(abs(a-num[x])); todo.append(y)
        def nest(pairs, lim):
            """children at half +- j, j falling, signs in turn: the first number lies above the half where a number waits, below it where none does"""
            if not pairs: return
            if lim < (len(pairs)+1 if tiny else 3*len(pairs)+6): raise Clash('no room')
            js = sorted(r.sample(range(0 if tiny else 1, int(lim)), len(pairs)), reverse=True); s = 1 if bit(num[pairs[0][1]]//2) else -1
            if s not in (1, -1): raise Clash('bit')
            for (y, x), j in zip(pairs, js):
                g = num[x]; j = 2*(j//2)+g % 2; a = (g+s*j)//2
                if s == 1 and j == 0: raise Clash('j')
                note(y, x, a); s = -s
        if tops: tt = list(tops); r.shuffle(tt); y, x = tt.pop(0); g = num[x]
        else:
            deep = [c for c in off[one] if off[c]]
            if not deep: raise Gap('no tuner')
            c = r.choice(deep); num[c] = M-r.randrange(0, w0); dn.append(num[c]); up.append(num[c]-1); todo.append(c); g = num[c]; tt = [(y, c) for y in off[c]]; r.shuffle(tt); y, x = tt.pop(0)
        if T is None: T = (g+B)//2+r.randrange(-w0//2, w0//2)
        if not g < 2*T or T > M-2: raise Clash('range')
        note(y, x, T); nest(tt, w0 if tiny else min(2*T-g, w0)-2)
        for x in E.low:
            for y in off[x]:
                if y in num: continue
                for _ in range(300):
                    a = r.randrange(2, M+1); i = -num[x]
                    if y not in num and bit(a) == (x == one) and (x == one or a+i <= M and not any(a <= l <= a+i for l in up+dn)): note(y, x, a); break
                else: raise Clash('full')
        while todo:
            x = todo.pop(0); K = [y for y in off[x] if y not in num]
            if K:
                h = num[x]/2; lim = min([w0]+[2*abs(h-a) for a in up+dn]+[2*h]); nest([(y, x) for y in r.sample(K, len(K))], w0 if tiny else lim-3)
        if len(num) < t.n: raise Gap('forgotten')
        lv = deal(num, t, M, zero, one, 1, E.num.values()); C = sum(h == one for h, a in lv)
        if C == A: return E.out(num, lv)
        if (C-A) % 2: raise Clash('odd')
        T += (C-A)//2
    raise Clash('count')

def shift2(t, rnd, Q, push, zero, two, f):
    """Q = v .. z; 'zero' on 0, 'two' on 2; f a leaf at a top node whose number is z plus an even number; z odd. Everything else off the ends hangs at the piles"""
    E = Ends(t, Q+[zero], push); num = dict(E.num); num[two] = 2; M = E.M; Z = M+1; g = num[t.par[f]]; A = t.size[two]
    if Z % 2 == 0 or g % 2 == 0: raise Gap('z must be odd')
    off = lambda x: [y for y in t.ch[x] if y not in num]; w0 = min(t.size.values())//4
    F = Z+(g-Z)//2-A; F -= 1-F % 2
    for it in range(12):
        if not 1 < F < M: raise Clash('range')
        num[f] = F; h = g-F; todo = []                                     # even numbers: 0 pays above h, 2 pays below h
        if it == 0:
            for x, lo, hi in ((zero, h+1, M), (two, 4, h-1)):
                for y in off(x):
                    if hi-lo < 2: raise Clash('no room')
                    num[y] = 2*rnd.randrange((lo+1)//2, hi//2+1); todo.append(y)
            while todo:
                x = todo.pop(); K = off(x)
                if len(K) % 2: raise Gap('odd branch')
                for y, y2 in zip(K[::2], K[1::2]):
                    for _ in range(200):
                        a = 2*rnd.randrange(1, num[x]//2+1)
                        if a > h and num[x]-a > h: b = num[x]-a; break
                        if 2 < a < h and 2 < num[x]+2-a < h: b = num[x]+2-a; break
                    else: raise Clash('no pair')
                    num[y], num[y2] = a, b; todo += [y, y2]
        if len(num) < t.n: raise Gap('forgotten')
        lv = deal(num, t, M, zero, two, 2, E.num.values()); C = sum(k == two for k, a in lv)
        if (C-A) % 2:
            if (zero, 1) not in lv: raise Gap('leaf 1')
            lv[lv.index((zero, 1))] = (two, 1); C += 1
        if C == A: return E.out(num, lv)
        F += C-A
    raise Clash('count')
