"""Small systems in exact fractions: the two second-moment bounds (section 4.2), the drifts and the squared-jump bounds (section 4.3),
and the three properties of free sets for pieces of a tree (section 6)."""
import random, itertools
from fractions import Fraction as F
from math import comb
random.seed(7)
def system():
    nc, nx = 5, 9                                    # fair coins; objects, each asks for given faces of 0 to 2 coins
    ob = []
    for x in range(nx):
        c = random.sample(range(nc), random.choice([0, 1, 1, 2])); ob.append({i: random.randint(0, 1) for i in c})
    rel = lambda x, y: x == y or bool(ob[x].keys() & ob[y].keys())
    rows = []
    for _ in range(400):
        e = random.sample(range(nx), random.randint(2, 4))
        if all(not rel(x, y) for x, y in itertools.combinations(e, 2)): rows.append(tuple(e))
        if len(rows) == 9: break
    p = [F(1, 2**len(o)) for o in ob]
    w = [F(random.randint(1, 9)) for _ in rows]
    for x in range(nx):                              # scale until load <= chance
        l = sum(a for a, e in zip(w, rows) if x in e)
        if l > p[x]: w = [a*p[x]/l if x in e else a for a, e in zip(w, rows)]
    mark = []                                        # disjoint marked pairs in each row
    for e in rows: mark.append({e[0]: e[1], e[1]: e[0]} if random.random() < .6 else {})
    return nc, ob, rel, rows, p, w, mark
def part1():
    nc, ob, rel, rows, p, w, mark = system(); nx = len(ob)
    outs = list(itertools.product((0, 1), repeat=nc)); pr = F(1, len(outs))
    Z = [[(1/p[x] if all(o[i] == v for i, v in ob[x].items()) else F(0)) for x in range(nx)] for o in outs]
    def prod(z, xs):
        r = F(1)
        for x in xs: r *= z[x]
        return r
    for e in rows: assert sum(pr*prod(z, e) for z in Z) == 1
    J = F(0)
    for a, e in zip(w, rows):
        for c, f, mk in zip(w, rows, mark):
            S = [y for y in f if any(rel(y, x) for x in e)]
            cost = F(1)
            for y in S: cost /= p[y]
            J += a*c*cost*sum(1 for x in e for y in S if x in f and y != x and mk.get(x) != y)
    U = F(0); 
    for x in range(nx):
        for z in Z:
            u = F(0)
            for a, e, mk in zip(w, rows, mark):
                if x in e:
                    y = mk.get(x); m = z[y] if y is not None else F(1)
                    u += a/p[x]*m*(prod(z, [t for t in e if t not in (x, y)]) - 1)
            U += p[x]*pr*u*u
    V = F(0)
    for x, y in itertools.combinations(range(nx), 2):
        vals = [sum((a/(p[x]*p[y])*prod(z, [t for t in e if t not in (x, y)]) for a, e, mk in zip(w, rows, mark) if mk.get(x) == y), F(0)) for z in Z]
        m = sum(vals)*pr; V += p[x]*p[y]*sum(pr*(v - m)**2 for v in vals)
    assert U <= 4*J and V <= J
    return (float(U/(4*J)) if J else 0, float(V/J) if J else 0)
r = [part1() for _ in range(400)]
print("second moments, 400 systems, all outcomes: first at most %.3f of 4J, second at most %.3f of J" % tuple(max(x) for x in zip(*r)))

def live():
    nx, K = 12, 5; rows = [tuple(random.sample(range(nx), random.randint(2, K))) for _ in range(14)]
    w = [F(random.randint(1, 30), 100) for _ in rows]
    load = lambda x: sum((a for a, e in zip(w, rows) if x in e), F(0))
    for x in range(nx):
        l = load(x)
        if l > 1: w = [a/l if x in e else a for a, e in zip(w, rows)]
    real = len(rows); allr = rows + [(x,) for x in range(nx)]; allw = w + [1 - load(x) for x in range(nx)]
    return nx, K, rows, w, allr, allw, real
def part2():
    nx, K, rows, w, allr, allw, real = live(); hit = lambda g, e: bool(set(g) & set(e))
    rate = lambda e: sum(a for a, g in zip(allw, allr) if hit(g, e))
    mark = [{e[0]: e[1], e[1]: e[0]} if random.random() < .6 else {} for e in rows]
    um = {}; mk = {}
    for a, e, m in zip(w, rows, mark):
        for x, y in itertools.permutations(e, 2): d = mk if m.get(x) == y else um; d[x, y] = d.get((x, y), 0) + a
    sg = max(um.values(), default=F(0)); kb = max(mk.values(), default=F(0)); pairmax = max(um.get(k, 0) + mk.get(k, 0) for k in set(um) | set(mk))
    for i, e in enumerate(rows):
        for j, f in enumerate(rows):                 # velocity of w_e*w_f minus what the rings take
            v = w[i]*w[j]*((rate(e) - 1) + (rate(f) - 1)) - w[i]*w[j]*sum(a for a, g in zip(allw, allr) if hit(g, e) or hit(g, f))
            both = sum(a for a, g in zip(allw, allr) if hit(g, e) and hit(g, f))
            assert v == w[i]*w[j]*(both - 2) and both <= len(set(e) & set(f)) + len(e)*len(f)*pairmax
    best = 0
    for x in range(nx):                              # load of x, rings that avoid x
        mine = [(a, e) for a, e in zip(w, rows) if x in e]
        assert sum(a*(rate(e) - 1) for a, e in mine) - sum(b*sum(a for a, e in mine if hit(g, e)) for b, g in zip(allw, allr) if x not in g) == 0
        q = sum(b*sum(a for a, e in mine if hit(g, e))**2 for b, g in zip(allw, allr) if x not in g)
        bound = 2*(K*K*sg + 2*kb + sg); assert q <= bound; best = max(best, float(q/bound) if bound else 0)
    return best
print("drifts and jumps, 300 live states: exact; squared jumps at most %.3f of the bound" % max(part2() for _ in range(300)))

def rank(edges):
    par = {}
    def fd(x):
        par.setdefault(x, x)
        while par[x] != x: x = par[x]
        return x
    r = 0
    for a, b in edges:
        a, b = fd(a), fd(b)
        if a != b: par[a] = b; r += 1
    return r
def part3():
    k = random.randint(1, 5); ent = []
    for v in range(1, k+1):
        ent.append((0, v))                           # number
        if random.random() < .6: ent.append((0, v))  # contact length
        if v > 1: ent.append((random.randint(1, v-1), v))
    worst = 0
    for m in range(1, 1 << len(ent)):
        S = [ent[i] for i in range(len(ent)) if m >> i & 1]; worst = max(worst, len(S)/rank(S))
    assert worst < 3
    H = 6                                            # consistent numbers for a free set of entries with given values
    for _ in range(20):
        I = random.sample(ent, random.randint(1, min(3, len(ent))))
        if rank(I) < len(I): continue
        vs = sorted({v for a in I for v in a if v}); want = [random.randrange(0, H) for _ in I]; cnt = 0
        for t in itertools.product(range(H), repeat=len(vs)):
            z = dict(zip(vs, t)); cnt += all((z[b] == q) if a == 0 else abs(z[a] - z[b]) == q for (a, b), q in zip(I, want))
        assert cnt <= 2**len(I)*H**(len(vs) - len(I))
    return worst
print("entries of 300 random pieces: at most %.2f entries per unit of rank; counts as in (S)" % max(part3() for _ in range(300)))

# section 5: random rows with pair loads O(1/R) and K >= 2 ln R + 2: no disjoint family covers 90% (expected number of them, log per object)
from math import log
for R in (10, 1e3, 1e6, 1e50): K = 2*log(R) + 2; v = .9*(1 + log(R/.9))/K - (.9 - .1*log(10)); assert v < 0; print("R = %g, K = %.0f: %.3f" % (R, K, v))
