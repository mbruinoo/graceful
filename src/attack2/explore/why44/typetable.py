"""The 22 spiral types of (L,2,1) found by types21.py (L >= 33), written as
m = d p + r and explicit holes; for each: the range of p where it is a deal
(checked directly), sides, facing labels and shadows as affine functions of p.
Usage: python3 typetable.py [PMAX]"""
import sys
from fractions import Fraction as F
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from spiral import shadows, is_deal

# (P, Q) with a,b,c = P*m + Q   (leaf a, 2-leg 0->b->c)
TYPES = [
 (('1','1','2/3'), ('-1','0','-2/3')),
 (('1','1','2/3'), ('0','-1','-1')),
 (('1/5','1','2/5'), ('1/5','0','2/5')),
 (('3/5','1','4/5'), ('-3/5','0','-4/5')),
 (('1','3/5','4/5'), ('0','-1','-1')),
 (('3/7','5/7','6/7'), ('-5/7','-6/7','-3/7')),
 (('1','3/7','2/7'), ('0','2/7','-1/7')),
 (('1/3','1/3','4/9'), ('0','1','4/3')),
 (('1/3','1/3','4/9'), ('1','0','1')),
 (('5/9','1/3','2/9'), ('13/9','2/3','-2/9')),
 (('5/9','7/9','8/9'), ('-7/9','-8/9','-4/9')),
 (('1','1/3','4/9'), ('0','0','1/3')),
 (('3/11','5/11','4/11'), ('-2/11','15/11','12/11')),
 (('3/11','7/11','2/11'), ('4/11','13/11','-1/11')),
 (('5/11','3/11','4/11'), ('1','0','1')),
 (('9/11','7/11','10/11'), ('-10/11','-9/11','-5/11')),
 (('3/13','7/13','8/13'), ('5/13','3/13','9/13')),
 (('9/13','5/13','2/13'), ('9/13','5/13','2/13')),
 (('1/3','3/5','4/5'), ('0','0','0')),
 (('1/5','3/5','8/15'), ('1/5','3/5','1/5')),
 (('7/15','1/3','4/15'), ('17/15','2/3','-1/15')),
 (('1/3','3/7','2/7'), ('2/3','1','0')),
]


def modulus(P, Q):
    import math
    d = 1
    for x in P + Q:
        d = d * F(x).denominator // math.gcd(d, F(x).denominator)
    return d


def holes(P, Q, m):
    v = [F(p) * m + F(q) for p, q in zip(P, Q)]
    if any(x.denominator != 1 for x in v):
        return None
    return tuple(int(x) for x in v)


def affine(f0, f1, p0):
    s = f1 - f0
    return s, f0 - s * p0


def fmt(s, c, var='p'):
    if s == 0:
        return str(c)
    t = ('' if s == 1 else '-' if s == -1 else str(s)) + var
    return t + (' + %d' % c if c > 0 else ' - %d' % -c if c < 0 else '')


if __name__ == '__main__':
    PMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    for P, Q in TYPES:
        d = modulus(P, Q)
        r = next(r for r in range(d) if holes(P, Q, r + 10 * d) is not None)
        # deal range
        good = [p for p in range(0, PMAX) if d * p + r >= 4 and holes(P, Q, d * p + r) and
                is_deal(d * p + r, *holes(P, Q, d * p + r))]
        pmin = good[0] if good else None
        gaps = [p for p in range(pmin, PMAX) if p not in set(good)] if good else []
        Lres = (r - 3) % d
        p0 = 60
        h0 = holes(P, Q, d * p0 + r); h1 = holes(P, Q, d * (p0 + 1) + r)
        s0 = shadows(d * p0 + r, h0); s1 = shadows(d * (p0 + 1) + r, h1)
        desc = []
        for name, x0, x1 in zip('abc', h0, h1):
            side, f0, sh0 = s0[x0]; _, f1, sh1 = s1[x1]
            desc.append("%s=%s [%s, faces %s, shadow %s]" % (name, fmt(*affine(x0, x1, p0)), side,
                        fmt(*affine(f0, f1, p0)), fmt(*affine(sh0, sh1, p0))))
        # check the affine side/facing/shadow description for every p in range
        bad = []
        for p in range(pmin if pmin is not None else 0, PMAX):
            mm = d * p + r; hh = holes(P, Q, mm); ss = shadows(mm, hh)
            for x, x0, x1 in zip(hh, h0, h1):
                side0, f0, sh0 = s0[x0]; _, f1, sh1 = s1[x1]
                sd, f, sh = ss[x]
                for (u0, u1, u) in ((f0, f1, f), (sh0, sh1, sh)):
                    k, c = affine(u0, u1, p0)
                    if k * p + c != u or sd != side0:
                        bad.append(p)
        print("L = %dp + %d  (L = %d mod %d; m = %dp + %d): deal for every p >= %s (L >= %s) up to p < %d; gaps %s; description fails at p in %s" % (
            d, r - 3, Lres, d, d, r, pmin, d * pmin + r - 3 if pmin is not None else None, PMAX, gaps[:5], sorted(set(bad))[:8]))
        print("    " + " ; ".join(desc))
