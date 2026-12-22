"""Do the cones cover every choice of leaf numbers? Own exact decision, no z3.
Region = {r + M u : u >= 0 integer} for each residue r mod M; subtract cones one at a time, each leaving finitely
many polyhedra with integer coefficients; a piece is dropped only when its integer emptiness is proved by exhausting
an interval obtained by exact elimination. An uncovered point is printed if met."""
import sys, itertools, math, random, collections, time
from r5 import *

def cones(s, key, L):
    """cones (b, D, tag) in the free coordinates of the reference skeleton, all symmetries applied.
    D: linearly independent directions, each the leaf count vector of one clean set."""
    par, p = skeletons(s)[key]; free = [i for i in range(1, s) if i != p]; k = len(free); out = {}
    for idx, (nm, c) in enumerate(L):
        if canon(c['par'], c['p']) != key: continue
        S, own = clean_sets(c); dirs = {}
        for X in S:
            v = [0] * s
            for l in X: v[own[l]] += 1
            dirs.setdefault(tuple(v), X)
        for m in isos(c['par'], c['p'], par, p):
            back = {m[i]: i for i in range(s)}
            b = tuple(c['cnt'][back[f]] for f in free)
            ds = {tuple(v[back[f]] for f in free): v for v in dirs}
            for r in range(0, k + 1):
                for D in itertools.combinations(sorted(ds), r):
                    # complete to a basis with unit vectors
                    full = None
                    for ex in itertools.combinations(range(k), k - r):
                        B = [list(d) for d in D] + [[int(i == e) for i in range(k)] for e in ex]
                        I = inv([list(x) for x in zip(*B)]) if k else []
                        if I is not None: full = I; break
                    if full is None: continue
                    out.setdefault((b, D), dict(b=b, D=D, I=full, r=r, cert=idx, m=m, sets=[dirs[ds[d]] for d in D]))
    return par, p, free, list(out.values())

def coef(c, x):
    """multiplicities n with x = b + sum n_i d_i, or None"""
    y = [a - b for a, b in zip(x, c['b'])]; n = [sum(i * j for i, j in zip(R, y)) for R in c['I']]
    if any(t.denominator != 1 for t in n) or any(t < 0 for t in n[:c['r']]) or any(t for t in n[c['r']:]): return None
    return [int(t) for t in n[:c['r']]]

def tight(a, c):
    g = math.gcd(*a)
    return (a, c) if g == 0 else (tuple(x // g for x in a), c // g)

def elim(P, j):
    """Fourier-Motzkin: drop variable j (rational shadow, integer tightening)"""
    up = [q for q in P if q[0][j] < 0]; lo = [q for q in P if q[0][j] > 0]; out = {}
    def add(a, c):
        a, c = tight(a, c)
        if a not in out or out[a] > c: out[a] = c
    for a, c in P:
        if a[j] == 0: add(a, c)
    for a, c in lo:
        for d, e in up:
            add(tuple(x * -d[j] + y * a[j] for x, y in zip(a, d)), c * -d[j] + e * a[j])
    return list(out.items())

LIM = 400
def point(P, k, far=0):
    """an integer point of P, or None if there is none, or 'unknown'"""
    sh = [P]
    for j in range(k - 1, -1, -1): sh.append(elim(sh[-1], j))
    if any(c < 0 for a, c in sh[-1]): return None
    sh = sh[::-1]                    # sh[j+1] speaks of variables 0..j
    unk = [False]
    def go(j, pre):
        if j == k: return tuple(pre)
        lo, hi = 0, None
        for a, c in sh[j + 1]:
            t = c + sum(x * y for x, y in zip(a, pre))
            if a[j] == 0:
                if t < 0: return None
            elif a[j] > 0: lo = max(lo, -(t // a[j]))
            else:
                h = t // -a[j]; hi = h if hi is None else min(hi, h)
        top = lo + LIM if hi is None or hi > lo + LIM else hi
        if top != hi: unk[0] = True
        rng = range(lo, top + 1)
        if far and len(rng): 
            st = random.randrange(len(rng)); rng = list(rng[st:]) + list(rng[:st])[::-1]
        for x in rng:
            q = go(j + 1, pre + [x])
            if q is not None: return q
        return None
    q = go(0, [])
    return q if q is not None else ('unknown' if unk[0] else None)

class Hole(Exception): pass

def decide(k, C, M, stat):
    """raises Hole(x) at an uncovered point; returns when everything is covered"""
    use = [c for c in C if all((M * t).denominator == 1 for R in c['I'] for t in R)]
    for r in itertools.product(range(M), repeat=k):
        loc = []
        for c in use:
            n0 = [sum(i * (a - b) for i, a, b in zip(R, r, c['b'])) for R in c['I']]
            if any(t.denominator != 1 for t in n0): continue
            q = [tight(tuple(int(M * t) for t in R), int(n)) for R, n in zip(c['I'], n0)]
            loc.append((c, q + [tight(tuple(int(-M * t) for t in R), int(-n)) for R, n in list(zip(c['I'], n0))[c['r']:]]))
        base = [(tuple(int(i == j) for i in range(k)), 0) for j in range(k)]
        todo = [(base, 0)]
        while todo:
            P, dep = todo.pop(); stat['pieces'] += 1
            if stat['pieces'] > stat['cap']: raise Hole('cap')
            q = point(P, k)
            if q is None: continue
            if q == 'unknown': raise Hole('unknown')
            pts = [q] + [z for z in (point(P, k, 1) for _ in range(12)) if z not in (None, 'unknown')]
            sat = lambda H, u: all(c + sum(x * y for x, y in zip(a, u)) >= 0 for a, c in H)
            best = max(((sum(sat(H, u) for u in pts), c['r'], -sum(c['b']), i) for i, (c, H) in enumerate(loc) if sat(H, q)), default=None)
            if best is None: raise Hole(tuple(a + M * u for a, u in zip(r, q)))
            c, H = loc[best[3]]; stat['cones'].add((c['b'], c['D']))
            for i, (a, e) in enumerate(H):      # outside: first broken inequality is i
                todo.append((P + H[:i] + [(tuple(-x for x in a), -e - 1)], dep + 1))

def settle(s, key, L, cap=60000, Ms=(1, 2, 4, 6, 12)):
    par, p, free, C = cones(s, key, L); lo = least(par, p); k = len(free); t = time.time()
    # least leaf numbers of the free nodes: add as a shift, by treating what lies below as covered
    low = []
    for i, f in enumerate(free):
        for z in range(lo[f]):
            D = tuple(tuple(int(a == j) for a in range(k)) for j in range(k) if j != i)
            B = [list(d) for d in D] + [[int(a == i) for a in range(k)]]
            low.append(dict(b=tuple(z if a == i else 0 for a in range(k)), D=D, I=inv([list(x) for x in zip(*B)]), r=k - 1, cert=None))
    why = []
    for M in Ms:
        random.seed(1); stat = dict(pieces=0, cap=cap, cones=set())
        try: decide(k, C + low, M, stat); return par, p, free, C, ('covered', M, stat['pieces'], len(stat['cones']), round(time.time() - t, 1))
        except Hole as h:
            x = h.args[0]; why.append((M, x))
            if isinstance(x, tuple) and not any(coef(c, x) is not None for c in C + low): return par, p, free, C, ('UNCOVERED', x, why)
    return par, p, free, C, ('undecided', why)

if __name__ == '__main__':
    for s in map(int, sys.argv[1:] or '2345'):
        L = load(s); res = collections.Counter()
        for key, (par, p) in skeletons(s).items():
            *_, out = settle(s, key, L); res[out[0]] += 1
            print(s, 'parents', par, 'p', p, 'least', least(par, p), out, flush=True)
        print('==', s, dict(res), flush=True)
