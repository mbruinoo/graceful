"""Hand-checkable items of notes/proofs/vanishing_B.md, repeated by machine (exact fractions):
(1) the table of far nodes in section 5: ranges, zones, room;  (2) the inequalities between the exponents of section 1."""
from fractions import Fraction as F
bad = 0
def ck(name, ok):
    global bad
    if not ok: bad += 1; print('FAILS', name)
def row(z):                                       # far node y in [lo, hi], T = 1
    if z <= F(4,100): return 7*z/8, z
    if z <= F(6,100): return 3*z/5, F(4,100)
    if z < F(1,2): return max(7*z/8, F(5,100)), z
    if z < F(9,10): return z/2+F(3,100), min(F(54,100), z)
    return F(82,100), min(F(95,100), z)
least = 9
for i in range(1, 11001):
    z = F(i, 10000); lo, hi = row(z); x0, x1 = z-hi, z-lo
    room = (x1-x0)-max(F(0), min(x1, F(5,100))-max(x0, F(4,100)))
    least = min(least, room/z)
    ck('x placed before y', x1 < z/2 and x0 >= 0)
    if z < F(1,2): ck('y well ahead of the front', lo >= F(6,10)*z)
    ck('y not in a zone', not (lo < F(5,100) and hi > F(4,100)) and not (lo < F(82,100) and hi > F(54,100)))
    if F(4,100) < z <= F(6,100): ck('row 3 below R0', x1 <= F(4,100))
    if z >= F(1,2): ck('passed at least 0.05 later', 2*lo >= z+F(5,100))
print('least room for x, as a share of z: %.4f (page: 1/20)' % float(least)); ck('room', least >= F(1,20))
for D in range(3, 60):
    g = F(1, 10)
    for c2 in (F(1,5), F(1,100), F(1,10**5)):
        c3 = min(c2, g)/4; c4 = min(c3, F(1,1000))/2; a = c4/8; c5 = a/8; c6 = a/16
        cF = min(F(1,10**6), a/(10**4*(D+1)))
        ck('P = s^a', a <= c3/4); ck('a < c4', a < c4); ck('last drift', 2*c5 < a/2 and 2*c5 < g)
        ck('P last', 200*cF <= c5/4); ck('long', 60*cF < c6); ck('theta', 30*cF < a/2)
        ck('q', cF*(D+1)/200 < a); ck('S1', 10*cF < c5 and 10*cF < 30*cF-cF/100); ck('S2-4', 82*cF/200 < F(42,100)*cF)
        ck('left over', c6 <= min(c5, F(1,1000))/2)
print('exponents and table:', 'all hold' if not bad else '%d failures' % bad)
