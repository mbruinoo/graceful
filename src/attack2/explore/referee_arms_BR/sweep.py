# Replay Theorem A's labelling (typed from PROOF.txt) with own checker.  Usage: python3 sweep.py
import sys, time
from core import *

def one(beta, s, k, slow=False, exh=False):
    lab, E = recipe_full(beta, s, k)
    verts = set(lab); pos = ranks(lab, verts)
    g = is_graceful(pos, E)
    f = is_F(lab, E, beta, s, k, 'c')
    ok, order, rest = peel_greedy(lab, E, fast=True)
    res = dict(graceful=g, F=f, buildable=ok, c_label=lab['c'], m=len(E))
    if slow:
        ok2, _, _ = peel_greedy(lab, E, fast=False); res['slow_agrees'] = (ok2 == ok)
    if exh:
        res['exh_agrees'] = (buildable_exhaustive(lab, E) == ok)
    return res

if __name__ == '__main__':
    bad = 0; tot = 0; cnot0 = []
    t0 = time.time()
    # small: slow + exhaustive cross-check
    for beta in range(1, 4):
        for s in range(1, 4):
            for k in range(1, 5):
                if (s + 1) * k + beta > 13: continue
                r = one(beta, s, k, slow=True, exh=True); tot += 1
                if not (r['graceful'] and r['F'] and r['buildable'] and r['slow_agrees'] and r['exh_agrees']):
                    bad += 1; print('BAD small', beta, s, k, r)
                if r['c_label'] != 0: cnot0.append((beta, s, k, r['c_label']))
    print('small cases (with slow + exhaustive cross-check):', tot, 'bad', bad)
    # medium
    tot = 0
    for beta in range(1, 6):
        for s in range(1, 8):
            for k in range(1, 41):
                r = one(beta, s, k, slow=(k <= 12)); tot += 1
                if not (r['graceful'] and r['F'] and r['buildable'] and r.get('slow_agrees', True)):
                    bad += 1; print('BAD', beta, s, k, r)
                if r['c_label'] != 0: cnot0.append((beta, s, k, r['c_label']))
    print('medium cases beta<=5, s<=7, k<=40:', tot, 'bad total', bad)
    # large
    for beta, s, k in [(1, 2, 201), (3, 1, 301), (2, 5, 151), (1, 10, 99), (4, 3, 120), (1, 1, 500), (2, 9, 100)]:
        r = one(beta, s, k); print('large', beta, s, k, r)
        if not (r['graceful'] and r['F'] and r['buildable']): bad += 1
        if r['c_label'] != 0: cnot0.append((beta, s, k, r['c_label']))
    print('c not at 0 in', len(cnot0), 'cases; all k even?', all(x[2] % 2 == 0 for x in cnot0),
          '; c label == s?', all(x[3] == x[1] for x in cnot0), '; first:', cnot0[:6])
    print('total bad', bad, 'time %.0fs' % (time.time() - t0))
