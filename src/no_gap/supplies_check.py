"""Checks for notes/proofs/supplies.md, from its statements.   python3 supplies_check.py
1. the length tables of the two moves, by direct tally on a fine grid;
2. the recipes of Lemma 2 for every degree 1..200000: no G left, gain per mass as claimed;
3. the counting lemma on random trees and on trees with hubs at every scale;
4. the worst tree: whole exchange carried out on a grid, with hubs of every scale mobile."""
import random
import numpy as np
from fractions import Fraction as Q

m = 400; cells = 200
def tally(val, w):
    h, _ = np.histogram(val, bins=cells, range=(0, 1), weights=w); return h*cells
t = (np.arange(m*cells)+.5)/(m*cells); wt = 2*(1-t); wt = wt/wt.sum()
x = (np.arange(cells)+.5)/cells
F = 2*x-1; G = 4*np.maximum(F, 0)-1
def close(a, b): assert np.abs(a-b).max() < .02, np.abs(a-b).max()

MOVES = {'U': (t, t/2), 'Ubar': (1-t, 1-t/2), 'V': (3*t/4, t/4)}
def law(move, role):                      # excess density of an edge (new - old) and of a contact
    u, v = MOVES[move] if role == 1 else MOVES[move][::-1]
    return (tally(abs(1-u-v), wt)-tally(abs(1-2*u), wt), tally(v, wt)-tally(u, wt))
def tables():
    for mv in ('U', 'Ubar'):
        close(law(mv, 1)[0], G/9); close(law(mv, 2)[0], G/9-F)
        s = 3 if mv == 'U' else 1
        close(law(mv, 1)[1], G-s*F); close(law(mv, 2)[1], -(G-s*F))
    close(law('V', 1)[0], F-G/9); close(law('V', 2)[0], F-G)

# (move, role): coefficients of (F, G/9) for one edge and for one contact
CO = {('U', 1): ((0, 1), (-3, 9)), ('U', 2): ((-1, 1), (3, -9)),
      ('Ubar', 1): ((0, 1), (-1, 9)), ('Ubar', 2): ((-1, 1), (1, -9)),
      ('V', 1): ((1, -1), None), ('V', 2): ((1, -9), None)}
def recipe(kind, d):
    """list of (who, move, role, mass); who = x (the node of degree d) or l (a leaf)"""
    if kind == 'I':   return [('x', 'V', 1, d+1), ('l', 'V', 2, d+1), ('x', 'U', 1, d+9), ('l', 'U', 2, d+9)]
    if kind == 'III': return [('l', 'V', 1, d+10), ('l', 'V', 2, d+10), ('x', 'Ubar', 1, 10), ('l', 'Ubar', 2, 10)]
    if d <= 9:        return [('x', 'U', 1, d+9), ('l', 'U', 2, d+9), ('l', 'Ubar', 1, 9-d), ('x', 'Ubar', 2, 9-d)]
    return [('x', 'V', 1, d-9), ('x', 'V', 2, d-9), ('x', 'U', 1, 10*d), ('l', 'U', 2, 10*d)]
SHAPE = {'I': ((0,), (1, 0)), 'III': ((1,), (1, 0)), 'II': ((0,), (0, 1))}   # contact of x; (edges, contact) of leaf
def gain(kind, d):
    f = g = mx = ml = 0; bal = {}
    for who, mv, role, w in recipe(kind, d):
        e, c = (d, SHAPE[kind][0][0]) if who == 'x' else SHAPE[kind][1]
        a, b = CO[mv, role]
        f += w*e*a[0]; g += w*e*a[1]
        if c: f += w*b[0]; g += w*b[1]
        if who == 'x': mx += w
        else: ml += w
        bal[mv] = bal.get(mv, 0)+(w if role == 1 else -w)
    assert g == 0 and not any(bal.values()) and f > 0
    return Q(f), mx, ml
def recipes():
    lo = {'I': 3, 'III': 1, 'II': 2}; out = {}
    for k in lo:
        r1 = r2 = None
        for d in range(lo[k], 200001):
            f, mx, ml = gain(k, d)
            a, b = mx*d/float(f), ml/float(f)
            r1 = max(r1 or a, a); r2 = max(r2 or b, b)
        out[k] = (round(r1, 3), round(r2, 3))
    return out                        # largest mass_x*d/gain, largest leaf mass/gain

def grow(n, kind, rng):
    par = [0]*n
    if kind == 'random':
        r = rng.choice([1, 3, 30, n])
        for v in range(1, n): par[v] = rng.randrange(max(0, v-r), v)
    elif kind == 'uniform-hubs':
        k = max(2, n//rng.choice([10, 50, 200]))
        for v in range(1, n): par[v] = rng.randrange(v) if v < n//3 else rng.randrange(k)
    else:                             # scales: equal share of leaves per scale, hubs along a path-like tree
        core = n//4; J = 5
        for v in range(1, core): par[v] = v-1 if rng.random() < .8 else rng.randrange(v)
        v = core
        for j in range(J):
            d = 4**(j+1); end = core+(n-core)*(j+1)//J
            while v < end:
                h = v; par[h] = rng.randrange(core); v += 1
                for _ in range(min(d, end-v)): par[v] = h; v += 1
    return par
def counts(n, kind, rng):
    par = grow(n, kind, rng); adj = [[] for _ in range(n)]
    for v in range(1, n): adj[v].append(par[v]); adj[par[v]].append(v)
    Dst = rng.choice([30, 100, 400, n//3])
    site = {v for v in range(n) if len(adj[v]) > Dst}
    site |= set(rng.sample(range(n), rng.choice([1, 1, 1, n//200])))
    todo = list(site); hit = {}
    while todo:                       # forced
        v = todo.pop()
        for w in adj[v]:
            if w not in site:
                hit[w] = hit.get(w, 0)+1
                if hit[w] == 2: site.add(w); todo.append(w)
    gone = {v for v in rng.sample(range(n), rng.choice([0, 0, 2, n//100])) if v not in site}
    lost = len(site)+sum(len(adj[v]) for v in gone)
    leaves = sum(len(a) == 1 for a in adj); eta = min(leaves, n-leaves)
    ML = SL = W1 = W3 = W0 = N1 = free = 0
    for v in range(n):
        if v in site or v in gone: continue
        d = sum(w not in site and w not in gone for w in adj[v]); s = sum(w in site for w in adj[v])
        assert s <= 1
        free += s == 0
        if len(adj[v]) == 1: ML += d; SL += s; continue
        if s: W1 += d; N1 += d >= 1
        elif d >= 2: W0 += d; W3 += d if d >= 3 else 0
    assert ML <= 3*(W1+W3)+2*lost and ML >= N1-3*lost
    assert max(ML, min(SL, W0)) >= eta/4-4*lost and free >= eta-4*lost
    return lost < eta/20

def worst():
    """J scales: hubs of degree d, all neighbours leaves but one; s0 window edges to be corrected"""
    rng = random.Random(3); H = 10**6; ds = [4**j for j in range(1, 9)]
    num = {d: H//(len(ds)*d) for d in ds}
    on = {d: max(1, k//20) for d, k in num.items()}          # hubs in the exchange; leaves from the others
    W = sum(on[d]*(d+1) for d in ds); leaves = sum((num[d]-on[d])*d for d in ds)
    s0 = H/1000
    unit = s0/float(sum(on[d]*gain('I', d+1)[0]/gain('I', d+1)[1] for d in ds))   # equal mass at every hub
    tot = np.zeros(cells); leafmass = 0
    for d in ds:
        f, mx, ml = gain('I', d+1); k = on[d]*unit/mx
        for who, mv, role, w in recipe('I', d+1):
            tot += k*w*(d+1 if who == 'x' else 1)*law(mv, role)[0]
        leafmass += k*ml
    print('worst tree: mass per hub %.4f, per leaf %.6f; left over after the exchange, relative to s0: %.4f' %
          (unit, leafmass/leaves, np.abs(tot/s0-F).max()))
    assert np.abs(tot/s0-F).max() < .05 and unit <= 12*s0/W

if __name__ == '__main__':
    tables(); print('length tables: agree')
    print('recipes, (mass at x)*d/gain and (mass at leaves)/gain, largest values:', recipes())
    rng = random.Random(5); good = {}
    for i in range(3000):
        k = ['random', 'uniform-hubs', 'scales'][i % 3]
        good[k] = good.get(k, 0)+counts(rng.choice([400, 1500, 4000]), k, rng)
    print('counting lemma: 3000 trees, no failure; with few losses:', good)
    worst()
