"""An upper bound for n0 = N(eta), eta = 1/(2*10^5610): the table of middle_case_B.md, section 9, run with numbers written
(h, v) = 10^10^...^v (h tens over v). Every operation is rounded up. Small constants are kept as their inverses (prefix i)."""
import math
UP = 1 + 1e-9
def canon(h, v):
    while h and v <= 299: h, v = h - 1, 10**v*UP
    return h, v
def t(x): return x if isinstance(x, tuple) else (0, float(x))
def lg(x): return (x[0] - 1, x[1]) if x[0] else (0, math.log10(max(x[1], 1))*UP + 1e-12)
def ex(x): return canon(x[0] + 1, x[1])
def add(x, y):
    x, y = t(x), t(y)
    if x[0] == y[0] == 0 and x[1] + y[1] < 1e299: return 0, (x[1] + y[1])*UP
    return ex(add(lg(max(x, y)), .30103))
def mul(*a):
    r = t(1)
    for x in a:
        x = t(x); r = (0, r[1]*x[1]*UP) if r[0] == x[0] == 0 and r[1]*x[1] < 1e299 else ex(add(lg(r), lg(x)))
    return r
def pw(x, e): return ex(mul(lg(t(x)), e))
def mx(*a): return max(map(t, a))
def run(ie_, ib, ith=1, d=0):
    """inputs 1/eta, 1/beta, 1/theta*, d; gives 1/lambda_I, 1/theta and the largest row"""
    it = mx(mul(1e12, pw(ie_, 4)), mul(10, ib)); iR = mx(mul(200, ie_), mul(1e29, it)); ip = mul(1e19, iR); irho = mul(1e150, pw(iR, 24))
    ic = lambda k: mul(40, pw(ip, add(k, 1)))
    idl = mx(100, mul(1e6, irho)); idl = mx(idl, mul(4000, d, ic(d))) if d else idl
    L = add(68, mul(5, idl)); Lp = mul(30, L); La = add(1, mul(2, idl))
    g0 = add(1, pw(mul(1e8, pw(L, 2), pw(idl, 3), ie_, ib), 3)); g = pw(g0, pw(3, mul(128, ie_)))
    Kp = add(1, mul(128, La)); D2 = add(1, mul(16, pw(g, add(Kp, 1)), ie_)); l = mul(40, add(2, mul(Kp, D2)))
    isp = mul(ie_, pw(g, mul(2, l))); K1 = mul(100, isp); V = mul(3, l, g, g); iq = add(10, add(mul(10, L), l))
    ia = mul(1e9, g, g, V, K1, pw(idl, 3), isp, ic(g), mx(ib, ith)); iw = mul(200, idl, idl, iq, ia)
    ith2 = mul(1e6, Lp, pw(g, add(l, 7)), ie_, idl, iw); Ds = mul(6, ith2); K0 = add(1, mul(3, ith2))
    K = add(8, mul(3, K0)); inu = mul(40, K0, iw); ie = mx(irho, mul(30, K0, iw)); is_ = mul(420, K, ie)
    icc = pw(mul(ie, pw(is_, add(2, mul(2, K))), 2100, K), 2); ic1 = mul(icc, inu, inu, 1e6, 360000, Lp, Lp, 3, it)
    I = add(1, mul(40, K0, iw)); y = mx(ic1, 2, mul(5, ib)); il = pw(y, pw(add(K, 7), I))     # lambda_(j+1) = c1*lambda_j^(K+6)
    ik = mul(ic1, pw(il, add(K, 6))); b = mul(600000, Lp, il, il, inu); dg = add(add(g, d), 100); Y = add(mul(b, pw(mul(is_, il), K)), mul(1e5, dg))
    rows = [mul(1e4, iw, iw), mul(1e10, pw(g, add(20, mul(2, l))), ie_, ith2, iw, idl), mul(1e12, pw(add(Ds, 1), 2), pw(ie_, 4), pw(ib, 2)),
            mul(1e4, Ds, Lp, il, il, inu), mul(1e4, K0, K0, pw(mul(5, iw, it), 4), ik, ie), pw(mul(1e12, pw(iR, 24)), 3),
            pw(mul(10, dg, Y), 12), pw(mul(1e4, iq, ia, ic(g), ic(d) if d else 1, pw(ip, 4)), 6)]
    return il, ith2, mul(3, max(rows))             # H, M >= X follows from n >= 3X
def show(x): return "%d tens over %.6g" % x
def total(ie_):
    l1, t1, n1 = run(ie_, 1); ib1 = mul(2000, ie_, l1); _, t2, n2 = run(ie_, ib1)
    ith = mx(t1, t2); d = mul(12, ith); l3, _, n3 = run(ie_, 1, ith, d); ib2 = mul(2000, ie_, l3); _, _, n4 = run(ie_, ib2, ith, d)
    return [n1, n2, n3, n4]
assert add(2, 3)[1] >= 5 and mul((1, 400.), (1, 500.)) >= (1, 900.) and pw(10, 400) >= (1, 400.) and pw((1, 400.), (1, 400.)) >= (2, 402.6)
for name, e in (("eta = 1/4, for comparison", t(4)), ("eta = 1/(2*10^5610)", (1, 5610.30103))):
    r = total(e); print(name); [print("   list", i + 1 + (i > 1), ":", show(x)) for i, x in enumerate(r)]
h, v = max(r); k = h
while v > 1: v = math.log10(v)*UP if v > 1 else v; k += 1
assert h + 2 < k + 1; print("n0 is below a tower of", k, "tens")
