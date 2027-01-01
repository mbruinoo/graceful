"""The arithmetic of contacts_B.md redone in logarithms, from the text only."""
from math import log, log10, log1p, exp, ceil
import itertools
worst = 0
for K, e, C0, lam, b in itertools.product((1, 2, 5, 11, 50, 308), (1, .1, 1e-4), (1, 4, 50), (1, .3, 1e-3, 1e-8), (1, 10, 1e6)):
    s = e / (20 * K * (C0 + 2)); ls = log(s)
    lc = 2 * (log(e) + (2 * K + 2) * ls - log(100 * K * (C0 + 2)))
    lk = lc + (K + 2) * log(lam) - 2 * log(b)
    m = ceil(-ls / s)
    lk2 = lk - K * (ls + log(lam)) - 2 * K * ls
    assert m * (-log1p(-s)) <= -2 * ls and m + 1 <= s ** -2 and log(4 * K) + lk2 < 0
    leps = log(2 * K) + lk2; assert leps < log(s / 4)
    N = (C0 + 2) / lam
    q = 1 - .75 * s; W = 0; w = C0                       # worst weights, round by round (formula for the sum)
    r = (1 - s) * (1 + exp(leps)); SW = C0 * (1 - r ** m) / (1 - r); last = C0 * r ** m
    assert SW <= 2 * C0 / s and last <= 1.1 * s * C0
    parts = [(C0 + 2) * s, 2 * s * s * K * SW, last,
             2 * N * exp(.5 * (log(K) + 2 * log(b) + lk - K * (ls + log(lam)))),
             2 * N * m * 3 * exp(.5 * (log(K) + lk2)), N * b * b * exp(lk), exp(leps) * SW]
    worst = max(worst, sum(parts) / e); assert sum(parts) < e
print('Lemma Q: 648 parameter choices, largest total error / e =', round(worst, 3))
# tied constants of section 5 (units: H = 1, n/H <= 1/(1-alpha))
for eta, L, c0, d, al in itertools.product((.49, .1, .01), (64, 1000, 10 ** 5), (.5, .01), (.05, 1e-4), (.05, 1e-3)):
    nH = 1 / (1 - al); Lp = 30 * L
    qA, qB = .1, 1 / (10 * L); wA = .9 * c0 * d * d * qA * al; wB = .9 * c0 * d * d * qB * al; S = al * nH
    rho = 1000 * Lp / (c0 * d ** 3); g = 5e4 * L * L / (c0 * d ** 3)
    assert 15 * S / rho <= wA and 75 * Lp * S / rho <= d * wA and 27 * S / g <= wB and 4050 * L * S / g <= d * wB
    for K0, lam in itertools.product((100, 10 ** 6), (.5, 1e-3, 1e-9)):
        for w in (wA, wB):
            nu = w / (40 * K0); Wb = ceil(320 * Lp / (lam * nu)); I = ceil(40 * K0 / w)
            assert 2 / Wb * 80 * Lp / lam <= .5001 * nu and 3 * K0 * nu <= w / 10
            assert 2 * Wb + Wb / lam <= 1000 * Lp / (lam * lam * nu)             # a block number, b0 = 1
            assert 2 + 4 / lam <= 1000 * Lp / (lam * lam * nu) and 4 * (1 + 1 / lam) + 1 <= 1000 * Lp / (lam * lam * nu)
            assert 2 * K0 / I <= w / 20 * (1 + 1e-9) and (2 * K0 - 1) * 2 / I <= w / 10
    assert (1 + eta / 4) * (1 - .9 * eta) < 1 and eta / 600 - eta / 2000 > eta / 1000 and eta ** 2 / 6400 < eta / 1000
    d0 = 320 / eta; assert (1 - (d0 + 1) / (2 * d0)) * .75 > .37
print('sections 4 and 5: all inequalities hold')
