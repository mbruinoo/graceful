"""Part 1: every inequality used in the proof of Lemma P' (pair_theorem.md, section 4), in natural logs, for random parameters with
H = X^40 (the smallest H allowed) and larger.  Part 2: the exponents with which the theorem of Part P (and its version in Part A) is used."""
import math, random
L = math.log
def ex(x): return math.exp(min(x, 700))
def lsum(*v):
    m = max(v); return m + L(sum(math.exp(x - m) for x in v))
def check(K, e, C0, C1, lam, b, A, D, more):
    s = e/(20*(C0+2)); T = L(1/s); lK, ls, ll, lb, lD = map(L, (K, s, lam, b, D))
    lX = L(10*(A+1)*(C0+2)*C1) + lK + lD + lb - ls - ll; lH = 40*lX*more
    kap = 7*ls - L(40) - 2*lK; kbar = 4*ls - L(10) - 2*lK; d = 5*ls - L(10) - 2*lK; sig = -lH/2
    lN = L(C0+2) + lH - ll; lbeta = -2*ls - ll; lDel = L(2) + 2*lb; q = 8*(A+1)
    lJ = L(3*C0) + 2*lK + lDel + 6*lbeta + 2*lD; le = L(e) + lH; lT = L(T)
    bad = []
    def le0(name, v, bound=0.0):
        if not v <= bound + 1e-9: bad.append((name, v, bound))
    le0("J<=X^12", lJ, 12*lX)
    le0("theta", 3*lbeta + L(q) + lK + lDel + lD - lH)
    le0("meeting step below C0 H", L(2) + 3*lbeta + L(q) + lK + lDel + lD, L(C0) + lH)
    le0("mu<=d/4", kap - 2*ls, d - L(4))
    le0("growth T K^2(kbar+sigma)<=1", lT + 2*lK + lsum(kbar, sig))
    # losses, as logs; those in mean are doubled
    loss = {"rare": L(C0+2) + ls + lH, "scaling": ls + L(1.001*C0) + lH, "related, marked": L(C0) + lH + kap,
            "related, unmarked": lN + lDel + 2*lD - lH, "trim, marked": L(2*C0) + lH + kap/2 - ls, "trim, rest": L(2) + .5*(L(4) + lN + lJ),
            "marked pairs at start": L(16) + lJ - d, "unmarked pairs": L(2) + 1 + lJ - sig,
            "singles, marked": L(2*C0) + lH + lT + L(4) + kbar - 2*ls, "singles, rest": L(2) + lN + lT + L(2*K*K + 2) + sig - 2*ls,
            "left at the end": L(2*C0) + ls + lH, "deviations": L(2) + .9*lH}
    tot = math.exp(lsum(*loss.values()) - le)
    le0("sum of losses", L(tot), L(.3))
    # chances
    def small(name, lp, cap=.02): le0(name, lp, L(cap))
    small("moments", A*lH + L(2) + q/2*(L(64) + 3*L(q) + L(C0) + lK + lDel + lD + 3*lbeta - .8*lH))
    small("counts", A*lH + L(2) - ex(lH/3 - L(8) - 3*L(C1)))
    small("marked stop", 2*lN - ex(2*d - L(8) - lT - 2*lK - sig))
    small("scores in the process", A*lH + L(4) - ex(1.8*lH - L(4) - lsum(2*lK + lN + lT, lK + .9*lH)))
    return tot, bad
random.seed(1); worst = 0; n = 0
for _ in range(20000):
    p = dict(K=random.choice([2, 3, 10, 1000, 10**6, 10**30]), e=10**random.uniform(-12, 0), C0=random.choice([1, 2, 19, 1000]), C1=random.choice([1, 40, 10**6]),
             lam=10**random.uniform(-20, 0), b=random.choice([1, 2, 600, 10**9]), A=random.choice([1, 3, 100, 10**5]), D=random.choice([1, 5, 10**8]), more=random.choice([1, 1, 1.01, 2, 10]))
    t, bad = check(**p); worst = max(worst, t); n += 1
    assert not bad, (p, bad)
print("Lemma P': %d parameter choices, all inequalities hold; losses at most %.3f e" % (n, worst))

def use(name, K, Dl, B, A, k, mu, d, s, extra=None):
    """exponents of H; M_j = 1+k(j-1)"""
    M = lambda j: 1 + k*(j-1)
    r = {}
    if extra is None:
        lam = Dl + 2*B + A - 1; I = K + Dl + B + A - 1 + 2*M(2)
        J0 = Js = max(K + Dl + 3*B + 2*A - 2 + 2*M(3), K + Dl + B + A - 1 + M(4))
    else:
        ps, p0 = extra; RK = K + p0; C1 = ps - 2*p0; CK = K + ps - 2*RK
        lam = Dl + 3*RK + A - 1; I = C1 + Dl + 2*p0 + A - 1 + 2*M(2)
        J0 = C1 + Dl + max(5*p0 + 2*A - 2 + 2*M(2), 2*p0 + A - 1 + M(2))
        Js = CK - K + max(5*RK + 2*A - 2 + max(M(3) + M(2.5) - K, 11/8*M(4)), 2*RK + A - 1 + M(3.5))
    V = -4*s/3 + M(4)/3; nu = max(lam, K - d, -s)
    r["lambda"], r["I"], r["J0"], r["J*"], r["V"], r["nu M3"], r["J*/s"] = lam, I, J0, Js, V, nu + M(3), Js + s
    r["root"] = (M(3) + J0 + 2*max(K, d))/2
    r["tail a"] = -2*K - max(K - d, -s, V); r["tail d"] = -2*d - V; r["mu below d by"] = mu - d; r["moment"] = mu/2 - K
    print(name, {a: round(v, 4) for a, v in r.items()})
    assert r["nu M3"] < .985 and r["J*/s"] < .985 and r["root"] < .985 and r["tail a"] > 0 and r["tail d"] > 0 and mu > d and r["moment"] > 0 and lam < 0 and I < 1.9
use("as used in Part P:", .008, .115, .121, .031, .016, .060, .058, .36)
use("as used in Part A:", .018, .172, None, .036, .034, .125, .124, .465, (.218, .0033))
