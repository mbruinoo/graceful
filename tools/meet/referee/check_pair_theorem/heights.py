"""The height of n0 (one_size.md) with Lemma Q, with Lemma P', and with the ladder gone as well.
Arithmetic of our tower_B.py: a number is (h, v) = h tens over v, every operation rounded up; small constants are kept as inverses."""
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
def run(mode, ie_, ib, ith=1, d=0):
    it = mx(mul(1e12, pw(ie_, 4)), mul(10, ib)); iR = mx(mul(200, ie_), mul(1e29, it)); ip = mul(1e19, iR); irho = mul(1e150, pw(iR, 24))
    ic = lambda k: mul(40, pw(ip, add(k, 1)))
    idl = mx(100, mul(1e6, irho)); idl = mx(idl, mul(4000, d, ic(d))) if d else idl
    L = add(68, mul(5, idl)); Lp = mul(30, L); La = add(1, mul(2, idl))
    g0 = add(1, pw(mul(1e8, pw(L, 2), pw(idl, 3), ie_, ib), 3)); g = pw(g0, pw(3, mul(128, ie_)))
    Kp = add(1, mul(128, La)); D2 = add(1, mul(16, pw(g, add(Kp, 1)), ie_)); l = mul(40, add(2, mul(Kp, D2)))
    isp = mul(ie_, pw(g, mul(2, l))); K1 = mul(100, isp); V = mul(3, l, g, g); iq = add(10, add(mul(10, L), l))
    ia = mul(1e9, g, g, V, K1, pw(idl, 3), isp, ic(g), mx(ib, ith)); iw = mul(200, idl, idl, iq, ia)
    ith2 = mul(1e6, Lp, pw(g, add(l, 7)), ie_, idl, iw); Ds = mul(6, ith2); K0 = add(1, mul(3, ith2))
    K = add(8, mul(3, K0)); inu = mul(40, K0, iw); ie = mx(irho, mul(30, K0, iw)); dg = add(add(g, d), 100)
    I = add(1, mul(40, K0, iw)); common = mul(inu, inu, 1e6, 360000, Lp, Lp, 3, it)
    if mode == "Q":
        is_ = mul(420, K, ie); icc = pw(mul(ie, pw(is_, add(2, mul(2, K))), 2100, K), 2); ic1 = mul(icc, common)
        y = mx(ic1, 2, mul(5, ib)); il = pw(y, pw(add(K, 7), I)); ik = mul(ic1, pw(il, add(K, 6))); ibeta = mul(2000, ie_, il)
    else:                                            # Lemma P': kappa(lambda) = c1*lambda^4
        is_ = mul(420, ie); ic1 = mul(40, K, K, pw(is_, 7), 2, common); y = mx(ic1, 2, mul(5, ib))
        if mode == "P": il = pw(y, pw(5, I)); ibeta = mul(2000, ie_, il)
        else: il = y; ibeta = mul(2000, ie_, ith2)   # fixed powers of n: the power is in the last row; beta of the size of theta (assumed)
        ik = mul(ic1, pw(il, 4))
    b = mul(600000, Lp, il, il, inu)
    if mode == "Q": Y = add(mul(b, pw(mul(is_, il), K)), mul(1e5, dg)); last = pw(mul(10, dg, Y), 12)
    else:
        X = mul(10, add(dg, 1), 21, mul(1e5, dg), K, mul(100, K0, pw(mul(5, iw, it), 2)), b, is_, il); last = pw(X, 40 if mode == "P" else 80)
    rows = [mul(1e4, iw, iw), mul(1e10, pw(g, add(20, mul(2, l))), ie_, ith2, iw, idl), mul(1e12, pw(add(Ds, 1), 2), pw(ie_, 4), pw(ib, 2)),
            mul(1e4, Ds, Lp, il, il, inu), mul(1e4, K0, K0, pw(mul(5, iw, it), 4), ik, ie), pw(mul(1e12, pw(iR, 24)), 3),
            last, pw(mul(1e4, iq, ia, ic(g), ic(d) if d else 1, pw(ip, 4)), 6)]
    return ibeta, ith2, mul(3, max(rows)), dict(d=idl, g=g, D2=D2, K0=K0, c1=ic1, lam=il)
def total(mode, ie_):
    b1, t1, n1, a = run(mode, ie_, 1); _, t2, n2, b = run(mode, ie_, b1)
    ith = mx(t1, t2); d = mul(12, ith); b2, _, n3, c = run(mode, ie_, 1, ith, d); _, _, n4, e = run(mode, ie_, b2, ith, d)
    return [n1, n2, n3, n4], [a, b, c, e]
names = {"Q": "Lemma Q, ladder (as now)", "P": "Lemma P', ladder", "F": "Lemma P', fixed powers of n, beta of the size of theta (assumed)"}
for nm, e in (("eta = 1/4", t(4)), ("eta = 1/(2*10^5610)", (1, 5610.30103))):
    print(nm)
    for m in "QPF":
        r, det = total(m, e); h, v = max(r); k = h
        while v > 1: v = math.log10(v); k += 1
        print("  %-66s" % names[m], "; ".join("%d over %.5g" % x for x in r), "; below a tower of", k)
        if nm == "eta = 1/4": print("       tens of 1/delta, g, D2, K0, 1/c1, 1/lambda:", " | ".join(" ".join(str(x[q][0]) for q in x) for x in det))
