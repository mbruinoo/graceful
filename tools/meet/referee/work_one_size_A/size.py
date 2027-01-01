#!/usr/bin/env python3
"""Upper bound for N(eta): middle_case_B.md, section 2 (the lists) and section 9 (table, rows 1-8).
Every small constant is held as its reciprocal, so all numbers are >= 1 (or logs >= 0) and all
formulas are increasing; every float step is rounded up.  T(h,x) = 10^10^...^x with h tens."""
from math import log10

UP = 1 + 1e-12
def up(x): return x * UP + 1e-12

class T:
    def __init__(s, x, h=0):
        while True:
            if x >= 1e10: x, h = up(log10(x)), h + 1
            elif h > 0 and x < 10: x, h = up(10.0 ** x), h - 1
            else: break
        s.h, s.x = h, x
    def key(s): return (s.h, s.x)
    def __repr__(s): return "%d tens over %.6g" % (s.h, s.x)

def C(v): return v if isinstance(v, T) else T(float(v))
def mx(*a): return max((C(v) for v in a), key=T.key)
def lg(a):
    a = C(a)
    return T(a.x, a.h - 1) if a.h else T(max(0.0, up(log10(a.x))))
def ex(a):                       # 10^a
    a = C(a)
    if a.h == 0 and a.x < 10: return T(up(10.0 ** a.x))
    return T(a.x, a.h + 1)
def add(*a):
    r = C(a[0])
    for b in a[1:]:
        b = C(b)
        big, small = mx(r, b), (b if mx(r, b) is r else r)
        if big.h == 0: r = T(up(big.x + small.x))
        else: r = ex(add(lg(big), log10(2) + 1e-12))     # big+small <= 2 big
    return r
def mul(*a):
    r = C(a[0])
    for b in a[1:]:
        b = C(b)
        if r.h == 0 and b.h == 0: r = T(up(r.x * b.x))
        else: r = ex(add(lg(r), lg(b)))                  # r,b >= 1 whenever one of them is large
    return r
def pw(a, b): return ex(mul(lg(a), b))                   # a^b, a >= 1

def run(ie, ib=1, its=1, d=None, trace=None):
    """ie = 1/eta, ib = 1/beta, its = 1/theta*, d = None for an even list.
    Returns (1/theta, 1/lambda_I, rows, constants)."""
    c0i = 100
    itau = mx(mul(1e12, pw(ie, 4)), mul(10, ib))
    ixi = mul(100, ie)
    iga = mul(1e4, itau)
    ithR = mx(mul(2, ixi), mul(1e25, iga))
    ip1 = mul(1e19, ithR)
    irho = mul(1e150, pw(ithR, 24))
    icd = C(1) if d is None else mul(40, pw(ip1, add(d, 1)))
    idel = mx(100, mul(1e6, irho), C(1) if d is None else mul(4000, d, icd))
    L = mul(4, add(17, mul(1.25, idel)))                 # 4 ceil(16+5/(4 delta))
    Lp = mul(30, L)
    Lam = add(mul(2, idel), 1)
    g0 = add(pw(mul(1e6, L, L, c0i, pw(idel, 3), ie, ib), 3), 1)
    j = mul(128, ie)                                     # g is one of g0^(3^j), j <= 128/eta
    g = pw(g0, pw(3, j))
    Kp = add(mul(128, Lam), 1)
    D2 = add(mul(16, pw(g, add(Kp, 1)), ie), 1)
    ell = mul(40, add(mul(Kp, D2), 2))
    isp = mul(ie, pw(g, mul(2, ell)))
    K1 = mul(100, isp)
    V = mul(3, ell, g, g)
    iq = mx(10, mul(10, L), mul(1.1 / 14, ell))          # 1.1 ell/(14 Lambda), Lambda >= 1
    icg = mul(40, pw(ip1, add(g, 1)))
    ial = mul(pw(idel, 3), isp, icg, mx(ib, its), 1e9, g, g, V, K1)
    iom = mul(200, idel, idel, iq, ial)                  # both formulas: 1/(0.9 c0) <= 2/c0 = 200
    ith = mul(1e6, Lp, pw(g, add(ell, 7)), ie, idel, iom)
    Dst = mul(6, ith)
    K0 = add(mul(3, ith), 1)
    K = add(mul(3, K0), 8)
    inu = mul(40, K0, iom)
    ie_ = mx(irho, mul(30, K0, iom))
    C2 = mul(3, itau)
    i_s = mul(20, 19 + 2, K, ie_)
    ic = pw(mul(100, 19 + 2, K, ie_, pw(i_s, add(mul(2, K), 2))), 2)
    ic1 = mul(1e6, 600 ** 2, Lp, Lp, C2, ic, inu, inu)
    I = add(mul(40, K0, iom), 1)
    il0 = mx(2, mul(5, ib))
    # log(1/lambda_(j+1)) = (K+6) log(1/lambda_j) + log(1/c1)  =>  log(1/lambda_I) <= (K+6)^I (log l0 + log c1)
    ilam = ex(mul(pw(add(K, 6), I), add(lg(il0), lg(ic1))))
    ikap = mul(ic1, pw(ilam, add(K, 6)))
    b = mul(1000, 600, Lp, ilam, ilam, inu)
    dd = C(0) if d is None else d
    Ac = add(g, dd, 100)
    Y = add(mul(b, pw(mul(i_s, ilam), K)), mul(1e5, add(g, dd, 1)))
    H = {
        1: mul(1e4, iom, iom),
        2: mul(1e10, pw(g, add(mul(2, ell), 20)), ie, ith, iom, idel),
        3: mul(1e12, pw(add(Dst, 1), 2), pw(ie, 4), ib, ib),
        4: mul(1e4, Dst, Lp, ilam, ilam, inu),
        5: mul(1e4, K0, K0, pw(mul(5, iom, itau), 4), ikap, ie_),
        6: pw(mul(1e12, pw(ithR, 24)), 3),
        7: pw(mul(10, Ac, Y), 12),
        8: pw(mul(1e4, iq, ial, icg, icd, pw(ip1, 4)), 6),
    }
    rows = {k: add(mul(2, v), 2) for k, v in H.items()}   # H >= n/2, M = H-1
    cons = dict(tau=itau, delta=idel, g=g, D2=D2, ell=ell, sp=isp, alpha=ial, omega=iom,
                theta=ith, K=K, c=ic, I=I, lam=ilam)
    return ith, ilam, rows, cons

def N(ie, verbose=True):
    ie = C(ie)
    th1, l1, r1, c1 = run(ie)
    ib1 = mul(2000, ie, l1)
    th2, l2, r2, c2 = run(ie, ib=ib1)
    its = mx(th1, th2)
    d = mul(12, its)
    th3, l3, r3, c3 = run(ie, its=its, d=d)
    ib2 = mul(2000, ie, l3)
    th4, l4, r4, c4 = run(ie, ib=ib2, its=its, d=d)
    names = ["even, many hubs", "even, one hub", "saved node, many hubs", "saved node, one hub"]
    best = C(1)
    for nm, r, c in zip(names, (r1, r2, r3, r4), (c1, c2, c3, c4)):
        top = mx(*r.values())
        best = mx(best, top)
        if verbose:
            print(nm)
            print("   " + "; ".join("%s %r" % kv for kv in c.items()))
            for k in sorted(r): print("   row %d: %r" % (k, r[k]))
            print("   largest:", top, " (row %d)" % max(r, key=lambda k: r[k].key()))
    return best

def selfcheck():
    """the rounded arithmetic against cases whose answer is known (never below it, and close)"""
    for got, h, x in ((pw(10, 400), 1, 400), (mul(T(400.0, 1), T(500.0, 1)), 1, 900), (pw(T(400.0, 1), T(400.0, 1)), 2, 402.60206),
                      (add(T(400.0, 1), T(400.0, 1)), 1, 400.30103), (mul(1e6, 1e6), 1, 12), (ex(3), 0, 1000)):
        assert got.h == h and x - 1e-6 <= got.x <= x + 1e-3, (got, h, x)

def joining():
    """the three rows of one_size.md, section 1: the inequalities, on the worst f and q of each case (exact integers)"""
    A = 10 ** 5610
    for n in (2 * A * 10, 2 * A * 10 + 7, 10 ** 20000 + 1):
        f = (n - 1) // (2 * A)                # largest f with f < eta n = n/(2A)
        assert A * (2 * f - 3) <= n - 1       # Theorem L, m <= 2f-3
        q = (n - 1) // (2 * A)                # largest q with q < eta n
        assert n >= 10 ** 400 * q             # Theorem F

if __name__ == "__main__":
    selfcheck(); joining()
    for label, ie in (("eta = 1/4", T(4.0)), ("eta = 1/(2*10^5610)", T(up(5610 + log10(2)), 1))):
        print("=====", label)
        n = N(ie)
        print("N(eta) <=", n, "| below 19 tens over 1:", n.key() < T(1.0, 19).key(),
              "| below 18 tens over 1:", n.key() < T(1.0, 18).key())
