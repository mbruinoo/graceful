#!/usr/bin/env python3
"""Referee A's own corner for VANISHING sections 2, 3 (written from the text; corner.py read, no code shared).
rule 'page'  : the table of Lemma 2; the end of the far node and the slot are free, so three legal pickers are tried.
rule 'mended': random zone R0 = (.04T,.05T], NO far node in R0, far nodes <= .54T or in (.82T,.95T), R=(.56T,.61T],
               ends of the far nodes alternate (once z >= 40g); paths sorted by number of slots at odd positions.
Usage: python3 corner_A.py"""
import random, bisect
from collections import Counter

def pattern(kind, g, K, rnd):
    L = g+1
    if kind == 'run':    a = rnd.randrange(1, L-K+2); return list(range(a, a+K))
    if kind == 'end':    return list(range(L-K, L))
    if kind == 'odd':    return sorted(rnd.sample(range(1, L+1, 2), K))
    if kind == 'mix':    p = rnd.choice((1, 2)); return sorted(rnd.sample(range(p, L+1, 2), K))
    return sorted(rnd.sample(range(1, L+1), K))

def build(g, K, m, kind, rule, pick, sR0, sR, seed=0, Cstar=60):
    rp, r0, r1, rc = (random.Random(x) for x in (seed, sR0, sR, seed+77))
    T = g*m/2; mended = rule == 'mended'
    Z0 = (.04*T, .05*T) if mended else (.04*T, .08*T); ZR = (.56*T, .61*T) if mended else (.55*T, .6*T)
    pats = [pattern(kind, g, K, rp) for _ in range(m)]
    if mended: pats.sort(key=lambda s: sum(o % 2 for o in s))
    if 2*sum(o <= g/2 for o in pats[0][::2]) < len(pats[0][::2]): pats[0] = sorted(g+2-o for o in pats[0])
    used = [dict(), dict()]; cloud = [set(), set()]; front = [0, 0]; win = Counter()
    gs = [[], []]; free = [[], []]           # greedy slots by end, increasing number
    stock = [[], []]; zs = {'R0': [[], []], 'R': [[], []]}
    H = []; filled = set(); last = None; expect = 0; n = 0; turn = 0; ngreedy = 0; worst = 1e9
    def ok(y, z, e):
        if y <= max(front)+1 or y > z or y in used[e] or win[e, y//g] >= Cstar: return False
        t, v = y/T, z/T
        if z < 8*g: return y >= .74*z
        if mended:
            if .04 < t <= .05: return False
            if v < .04: return y >= .87*z
            if v < .06: return y >= .6*z and t <= .04
            if v < .5: return y >= .87*z or (v < .1 and t > .05)
            if v < .9: return t > v/2+.03 and t <= .54
            return .82 < t < .95
        if v < .5: return y >= .87*z
        if v < .9: return t > v/2+.03 and t <= .55
        return .82 < t < .95
    def fill(z):
        nonlocal turn, ngreedy, worst
        ends = (0, 1) if not (mended and z >= 40*g) else ((turn,), )[0]
        c = [(x, e) for e in ends for x in free[1-e] if x < z and ok(z-x, z, e)]
        assert c, ('no slot', z/g, z/T, ends)
        worst = min(worst, len(c)*g/(K*z))
        if pick == 'random': x, e = rc.choice(c)
        elif pick == 'low':  x, e = min(c, key=lambda q: (q[1], q[0]))     # far nodes low when possible
        else:                x, e = min(c)
        y = z-x; used[e][y] = 1; cloud[e].add(y); win[e, y//g] += 1; free[1-e].remove(x); filled.add(z); turn ^= 1; ngreedy += 1
    for A in range(m):
        t = max(front); zone = 'R0' if Z0[0] < t <= Z0[1] else 'R' if ZR[0] < t <= ZR[1] else None
        r = (r0 if zone == 'R0' else r1).randrange(g+1) if zone else g
        S = pats[A]; idx = {o: k for k, o in enumerate(S)}
        odd = [o for o in S if o % 2]; ev = [o for o in S if o % 2 == 0]
        greedy = set(odd[::2]+ev[::2]) if mended else set(S[::2])
        for o in list(range(r+2, g+2))+list(range(1, r+1)):
            e = n % 2; n += 1
            while front[e] in cloud[e]: front[e] += 1
            x = front[e]; front[e] += 1; assert x not in used[e]; used[e][x] = 1
            if o in idx:
                if zone: zs[zone][e].append(x)
                elif o in greedy: free[e].append(x)
                else: stock[e].append(x)
            if last:
                x0, A0, o0 = last; z = x0+x; joined = A0 == A and o0+1 == o
                for h in range(expect, z+(0 if joined else 1)):
                    if h < 1.1*T: fill(h)
                    else: H.append(h)
                if joined: assert z not in filled; filled.add(z)
                expect = z+1
            last = (x, A, o)
    for e in (0, 1):
        while front[e] in cloud[e]: front[e] += 1
        assert all(x in used[e] for x in range(front[e]))
    assert all((z in filled) != (z in set(H)) for z in range(0, expect, 97)) and len(filled)+len(H) == expect
    inR0 = sum(Z0[0] < y <= Z0[1] for e in (0, 1) for y in cloud[e])
    return dict(cloud=cloud, T=T, front=front, H=H, H1=[z for z in H if z < 1.62*T], H2=[z for z in H if z >= 1.62*T], zs=zs, stock=stock,
                fills=ngreedy, per=ngreedy/m, inR0=inR0/(2*(Z0[1]-Z0[0])), win=max(win.values()), worst=worst)

def bal(stock):
    s = sorted([(x, 1) for x in stock[0]]+[(x, -1) for x in stock[1]]); c = b = 0
    for _, d in s: c += d; b = max(b, abs(c))
    return b

if __name__ == '__main__':
    print('1. does H1 see the rotations of R0? same R, same patterns, other R0')
    for rule in ('page', 'mended'):
        for pick in ('random', 'low'):
            res = [build(101, 40, 600, 'random', rule, pick, a, 5) for a in (1, 2, 3)]
            base = set(res[0]['H1'])
            for q in res[1:]:
                s = q['H1'][len(q['H1'])//2]
                best = max(range(-3000, 3001), key=lambda d: len(base & {z+d for z in q['H1']}))
                print(rule, pick, '|H1|', len(base), 'common', len(base & set(q['H1'])), 'best shift', best, 'then common', len(base & {z+best for z in q['H1']}))
    print('2. H2 with other R, same R0: equal?', [build(101, 40, 600, 'random', r, 'random', 1, 5)['H2'] == build(101, 40, 600, 'random', r, 'random', 1, 6)['H2'] for r in ('page', 'mended')])
    print('3. runs')
    for rule in ('page', 'mended'):
        for g, K, m in ((101, 40, 600), (201, 80, 1000), (401, 80, 600)):
            for kind in ('random', 'run', 'end', 'odd', 'mix'):
                for pick in ('random', 'low', 'small'):
                    try:
                        r = build(g, K, m, kind, rule, pick, 1, 2)
                        print(rule, g, K, m, kind, pick, 'T_l-T_h', r['front'][0]-r['front'][1], 'T/g', int(r['T']/g), '|H|', len(r['H']), 'fills/path %.2f' % r['per'],
                              'cloud share of R0 %.4f' % r['inR0'], 'most in window', r['win'], 'stock imbalance', bal(r['stock']), 'of', sum(map(len, r['stock'])), 'least choices*g/(Kz) %.4f' % r['worst'], flush=True)
                    except AssertionError as x: print(rule, g, K, m, kind, pick, 'FAILS', x.args)
