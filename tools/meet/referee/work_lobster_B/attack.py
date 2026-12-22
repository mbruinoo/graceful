"""Attack runs.  python3 attack.py"""
import random, itertools, time
from ref import *
rnd = random.Random(20261222)
def T(name, f):
    t = time.time(); print(f"{name}: {f()}  [{time.time()-t:.0f}s]", flush=True)

def end_bound():
    ok = bad = below = belowbad = 0
    for m in range(1, 7):
        for _ in range(3000):
            A = [rnd.choice([1, 1, 2, 3, rnd.randint(1, 9), rnd.randint(1, 60)]) for _ in range(m)]
            b = 0 if m == 1 else 5*m-4
            for K in {b, b+1, b+rnd.randint(0, 9)}: check([(K, A)], end_piece(K, A), False); ok += 1
            if m > 1:
                below += 1
                try: check([(b-1, A)], end_piece(b-1, A), False)
                except AssertionError: belowbad += 1
    # which arms break the rule itself one below
    return f"{ok} right at or above 5m-4; at 5m-5 the rule clashes in {belowbad} of {below}"

def thm2():
    ok = 0; big = 0
    for _ in range(6000):
        m = rnd.randint(1, 6); g = rnd.choice([1, 1, 2, 3, 7]); hi = rnd.choice([1, 3, 12, 40])
        A = [g*rnd.randint(1, hi) for _ in range(m)]; B = [g*rnd.choice([1, rnd.randint(1, hi)]) for _ in range(m)]
        G = gmm([(0, A), (0, B)])[0]
        for d in ((0, 0), (rnd.randint(0, 5), rnd.randint(0, 5))):
            s = [(sum(B)//G-m+d[0], A), (sum(A)//G-m+d[1], B)]; n, e, last = theorem2(s)
            check(s, (n, e)); t = min(max(p) for p in e)
            assert last == t and any(0 in p and last in p for p in e); ok += 1; big = max(big, n)
    return f"{ok} right, half exactly at the bound, largest {big}"

def explicit():
    ok = big = 0; worst = 0
    sizes = [[1], [2], [1, 2], [2, 3], [3, 5], [4, 6], [6, 10, 15], [1, 9], [7, 11], [1, 30], [2, 40]]
    for S in sizes:
        for shape in [(1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1), (1, 0, 1), (1, 1, 1), (2, 0, 1), (1, 0, 2), (1, 2, 1), (2, 1, 1), (1, 3, 1)]:
            for _ in range(6):
                sp = [(0, [rnd.choice(S) for _ in range(k)]) for k in shape]; C = enough(sp)
                if C > 60000: continue
                mv = moves(sp); g = gmm(sp)[0]; us = walk(sp, mv, range(-g, 0), g); nd = need(sp, mv, us)
                assert max(nd) <= C, (sp, nd, C); worst = max(worst, max(nd)/C)
                for ks in (nd, [C]*len(sp), [z+rnd.randint(0, 9) for z in nd]):
                    s = [(k, a) for k, (_, a) in zip(ks, sp)]; n, e, last = ring_explicit(s); check(s, (n, e))
                    t = min(max(p) for p in e); assert last in (t-1, t); ok += 1; big = max(big, n)
                # one below what the walk uses must be refused
                j = rnd.randrange(len(sp))
                if nd[j] > 0:
                    s = [(k-(i == j), a) for i, (k, (_, a)) in enumerate(zip(nd, sp))]
                    try: ring_explicit(s); raise SystemExit("not refused")
                    except AssertionError: pass
    return f"{ok} right, largest {big} nodes; largest (leaves used)/(bound) {worst:.2f}"

def generic():
    """any choice in general position, not only powers: random real moves, random start"""
    from fractions import Fraction as Fr
    ok = skip = 0
    for _ in range(4000):
        k3 = rnd.random() < .5
        sp = [(0, [rnd.randint(1, 9) for _ in range(rnd.randint(1, 3))]) for _ in range(2)]
        if k3: sp = [sp[0], (0, sp[1][1] if rnd.random() < .6 else []), (0, [rnd.randint(1, 9) for _ in range(rnd.randint(1, 3))])]
        g = gmm(sp)[0]; big = 10**12
        mv = [[rnd.randint(big//10, big) for _ in s[1]] for s in sp] + [[]]*(3-len(sp))
        dn = sum(a*x for s, v in zip(sp[1:], mv[1:]) for a, x in zip(s[1], v)); upw = sum(a*x for a, x in zip(sp[0][1], mv[0]))
        mv = [[x*dn for x in mv[0]], [x*upw for x in mv[1]], [x*upw for x in mv[2]]]
        lo = min(mv[1]) if mv[1] else min(mv[2]); x0 = -rnd.randint(1, lo-g-1)
        walk(sp, mv, [x0-j for j in range(g)], g); ok += 1
    return f"{ok} random general choices: never stuck, no position twice, never on 0 or a centre"

def whole():
    ok = big = al = 0; longest = 0
    for _ in range(1500):
        sp, rings, L = [], [], rnd.choice([1, 2, 3, 8, 40]); lim = rnd.choice([1, 2, 5])
        for _ in range(L):
            kind = rnd.random()
            if kind < .25: K = rnd.choice([0, 0, 1, 3]); s = [(K, [])]; r = star(K)
            elif kind < .75:
                m = rnd.randint(1, 3); A = [rnd.randint(1, lim*3) for _ in range(m)]; B = [rnd.randint(1, lim*3) for _ in range(m)]
                G = gmm([(0, A), (0, B)])[0]
                s = [(sum(B)//G-m+rnd.choice([0, 2]), A), (sum(A)//G-m+rnd.choice([0, 1]), B)]; r = theorem2(s)
            else:
                s0 = [(0, [rnd.randint(1, 3)]), (0, [rnd.randint(1, 2)] if rnd.random() < .5 else []), (0, [rnd.randint(1, 3)])]
                g = gmm(s0)[0]; mv = moves(s0); nd = need(s0, mv, walk(s0, mv, range(-g, 0), g))
                s = [(k+rnd.randint(0, 1), a) for k, (_, a) in zip(nd, s0)]; r = ring_explicit(s)
            sp += s; rings.append(r)
        end = None
        if rnd.random() < .4:
            m = rnd.randint(1, 4); A = [rnd.randint(1, 9) for _ in range(m)]; K = 0 if m == 1 else 5*m-4
            sp.append((K, A)); end = end_piece(K, A)
        lab = nest(rings, end); check(sp, lab, end is None); ok += 1; al += end is None
        big = max(big, lab[0]); longest = max(longest, len(sp))
        if ok % 10 == 0 and lab[0] > 2:                                   # controls
            n, e = lab; i = rnd.randrange(len(e)); bad = e[:]; bad[i] = (bad[i][0], (bad[i][1]+1) % n)
            try: check(sp, (n, bad)); raise SystemExit("control missed")
            except AssertionError: pass
    return f"{ok} whole lobsters right ({al} with the cut), largest {big} nodes, longest spine {longest}; controls caught"

T("end piece", end_bound); T("theorem 2", thm2); T("explicit walk", explicit); T("general position", generic); T("whole lobsters", whole)
