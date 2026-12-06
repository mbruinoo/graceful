# Referee JJ: Proposition L3 both directions, exhaustive in a box, against all Lemma 21.11 shapes.
import itertools, sys
from collections import Counter
from jj_lib import *
from jj_jumps import nonnesting, lemmaI_perm

AMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 5
BMAX = int(sys.argv[2]) if len(sys.argv) > 2 else 8

def key(h, q1, q2, q3): return (tuple(sorted(h)), q1, q2, q3)

# side 1: all Lemma 21.11 shapes, no zero column, no empty row, row widths <= 3
S1 = set(); nsh = 0
for alpha in range(1, AMAX + 1):
    for beta in range(1, BMAX + 1):
        for b in itertools.combinations_with_replacement(range(beta), alpha):
            if b[0] != 0: continue                     # row 0 must be covered
            for c in itertools.combinations_with_replacement(range(1, beta + 1), alpha):
                if c[-1] != beta or any(b[i] >= c[i] for i in range(alpha)): continue
                w = [sum(1 for i in range(alpha) if b[i] <= y < c[i]) for y in range(beta)]
                if min(w) < 1 or max(w) > 3: continue
                nsh += 1
                S1.add(key([c[i] - b[i] for i in range(alpha)], w.count(1), w.count(2), w.count(3)))
print(f"shapes: {nsh} zero-free Lemma 21.11 shapes with alpha<={AMAX}, beta<={BMAX}, widths<=3 -> {len(S1)} multisets")

# side 2: level data per L3; also build the interval family and check via Lemma 21.11 permutation
S2 = set(); ndata = 0
def build_and_check(h, x, mu, u, A):
    alpha = len(h); Fam = []
    for i in range(1, alpha + 1):                      # cells 1..alpha -> 0-index i-1
        Fam += [(i - 1, i)] * u[i]
        if i <= alpha - 1: Fam += [(i - 1, i + 1)] * A[i]
        Fam += [(i - 2, i + 1)] * mu[i]
    assert nonnesting(Fam)
    hh = [sum(1 for (l, r) in Fam if l <= c < r) for c in range(alpha)]
    assert hh == list(h), (h, x, hh)
    X = sorted(list(h) + [-(r - l) for (l, r) in Fam])
    assert jumps(lemmaI_perm(Fam, alpha)) == X
    return X

for alpha in range(1, AMAX + 1):
    def rec(i, h, x):
        global ndata
        # x has x_0..x_{i-1}; h has h_1..h_{i-1}
        if i == alpha + 1:
            xs = x + [0]                                 # x_alpha = 0 ... need x length alpha+1
            return finish(h, xs)
        for hi in range(max(1, x[-1]), BMAX + 1):     # pruning: L3 forces x_{i-1} <= h_i and x_i <= h_i
            if i == alpha:
                rec(alpha + 1, h + [hi], x)
            else:
                for xi in range(0, hi + 1):
                    rec(i + 1, h + [hi], x + [xi])
    def finish(h, x):
        global ndata
        al = len(h)
        mu = [0] * (al + 2); u = [0] * (al + 2)
        for i in range(1, al + 1):
            e = h[i - 1] - x[i - 1] - x[i]
            mu[i] = max(0, -e); u[i] = max(0, e)
        for i in range(0, al + 1):
            if mu[i] + mu[i + 1] > x[i]: return
        q1, q3 = sum(u), sum(mu)
        A = [0] * (al + 1)
        for i in range(1, al): A[i] = x[i] - mu[i] - mu[i + 1]
        q2 = sum(A)
        assert sum(h) == q1 + 2 * q2 + 3 * q3            # q2 forced by the sum
        if q1 + q2 + q3 > BMAX: return
        ndata += 1
        X = build_and_check(h, x, mu, u, A)
        S2.add(key(h, q1, q2, q3))
    rec(1, [], [0])
print(f"level data: {ndata} data with alpha<={AMAX}, rows<={BMAX}, each built into a non-nesting family; permutation checked")
print("L3 'if' : data-set subset of shape-set:", S2 <= S1)
print("L3 'only if': shape-set subset of data-set:", S1 <= S2, " missing:", sorted(S1 - S2)[:5])
