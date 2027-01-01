"""Reader B, Lemma 2: the move table for EVERY length and the recipes for EVERY degree, exact fractions.
All laws are piecewise linear in the length x with breaks only at 0, 1/4, 1/2, 3/4, 1 (ends and folds of linear
images of t). Two such functions that agree at two inner points of each quarter agree everywhere.
Recipe totals are polynomials in d of degree at most 3: agreement at 4 or more values of d is agreement for all d."""
from fractions import Fraction as Q
PTS = [Q(k, 4)+Q(j, 12) for k in range(4) for j in (1, 2)]
F = lambda x: 2*x-1
G = lambda x: 4*max(F(x), Q(0))-1
def dens(a, b, x):
    "density at x in (0,1) of |a+bt|, t of density 2(1-t)"
    return sum(2*(1-t)/abs(b) for t in ((x-a)/b, (-x-a)/b) if 0 < t < 1)
# u = a+bt, v = c+et
MV = {'U': (0, 1, 0, Q(1, 2)), 'Ub': (1, -1, 1, -Q(1, 2)), 'V': (0, Q(3, 4), 0, Q(1, 4))}
def breaks_ok():
    for a, b, c, e in MV.values():
        for p, q in ((a, b), (c, e), (1-2*a, -2*b), (1-2*c, -2*e), (1-a-c, -b-e)):
            for t in (0, 1): assert (4*abs(Q(p)+q*t)).denominator == 1    # ends at quarters; the fold is at 0
def entry(mv, role, what, x):
    a, b, c, e = MV[mv]
    if role == 2: a, b, c, e = c, e, a, b
    if what == 'edge': return dens(1-a-c, -b-e, x)-dens(1-2*a, -2*b, x)
    return dens(c, e, x)-dens(a, b, x)
# coefficients (f, g): f F + g G/9
T = {('U', 1): ((0, 1), (-3, 9)), ('U', 2): ((-1, 1), (3, -9)), ('Ub', 1): ((0, 1), (-1, 9)),
     ('Ub', 2): ((-1, 1), (1, -9)), ('V', 1): ((1, -1), None), ('V', 2): ((1, -9), None)}
def table():
    n = 0
    for (mv, r), cols in T.items():
        for what, c in zip(('edge', 'contact'), cols):
            if c is None: continue
            n += 1
            for x in PTS: assert entry(mv, r, what, x) == c[0]*F(x)+c[1]*G(x)/9, (mv, r, what, x)
    return n
def recipe(ty, d):
    "(move, mass, who is first, who is second)"
    if ty == 'I': return [('V', d+1, 'x', 'l'), ('U', d+9, 'x', 'l')]
    if ty == 'III': return [('V', d+10, 'l', 'l'), ('Ub', 10, 'x', 'l')]
    if ty == 'IIs': return [('U', d+9, 'x', 'l'), ('Ub', 9-d, 'l', 'x')]
    return [('V', d-9, 'x', 'x'), ('U', 10*d, 'x', 'l')]
SH = {'I': (0, 1, 0), 'III': (1, 1, 0), 'IIs': (0, 0, 1), 'IIb': (0, 0, 1)}   # contact of x; edges, contact of the leaf
KAP = {'I': lambda d: d*d+d-8, 'III': lambda d: 2*d, 'IIs': lambda d: d*d-5*d+18, 'IIb': lambda d: 2*d*d+12*d}
LOW = {'I': 3, 'III': 1, 'IIs': 2, 'IIb': 10}
def total(ty, d):
    cx, el, cl = SH[ty]; f = g = mx = ml = 0
    for mv, w, *who in recipe(ty, d):
        for r, y in enumerate(who, 1):
            e, c = (d, cx) if y == 'x' else (el, cl); E, K = T[mv, r]
            f += w*e*E[0]; g += w*e*E[1]
            if c: f += w*K[0]; g += w*K[1]
            if y == 'x': mx += w
            else: ml += w
    return f, g, mx, ml
if __name__ == '__main__':
    breaks_ok(); print('move table:', table(), 'entries, equal as functions of the length')
    for ty in KAP:
        for d in range(-10, 30):                       # polynomial identity, so negative d is allowed here
            f, g, *_ = total(ty, d); assert g == 0 and f == KAP[ty](d)
        ds = range(LOW[ty], 10 if ty == 'IIs' else 3001)
        a = b = Q(0)
        for d in ds:
            f, g, mx, ml = total(ty, d)
            assert f > 0 and 12*f >= d*mx and ml <= 16*f and all(w >= 0 for _, w, *_ in recipe(ty, d))
            a = max(a, Q(d*mx, f)); b = max(b, Q(ml, f))
        print('%-3s G cancels and kappa as stated (all d); largest d*mass/kappa %.3f, leaf mass/kappa %.3f' % (ty, a, b))
    assert total('I', 2)[0] == -2; print('type I at d = 2 loses (kappa = -2): d >= 3 is needed')
