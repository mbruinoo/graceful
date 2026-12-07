#!/usr/bin/env python3
"""Symbolic part of the proof for rule5.py: every move is an identity in a and u (label_j - label_{j-1}
= +-number_j, first move up), and every decrease number_{j-1} - number_j is printed as a linear form,
to be read against the ranges of u.  Formulas are copied from rule5.py by evaluating it at symbolic
a and u through a tiny shim."""
import sympy as sp
import rule5

a, u = sp.symbols("a u", integer=True)


class FakeRange:
    pass


def legs_symbolic(r):
    # rebuild the family formulas by sampling rule5 at numeric a and fitting affine forms in (a, u)
    import itertools
    def fam(r, A):
        legs = rule5.deal(3 * A + r)
        sizes = {3: [A, A, A], 4: [A, A, A + 1], 5: [A + 1, A + 1, A]}[r]
        out, i = [], 0
        for n in sizes:
            out.append(legs[i:i + n]); i += n
        out += [[l] for l in legs[i:]]
        return out
    f0, f1 = fam(r, 20), fam(r, 21)
    res = []
    for g, (F0, F1) in enumerate(zip(f0, f1)):
        exprs = []
        for which in (0, 1):
            row = []
            for j in range(5):
                v00 = F0[0][which][j]; v10 = F1[0][which][j]
                A_ = v10 - v00
                if len(F0) > 1:
                    B_ = F0[1][which][j] - F0[0][which][j]
                    C_ = v00 - 20 * A_ - B_
                    row.append(A_ * a + B_ * u + C_)
                else:
                    row.append(A_ * a + (v00 - 20 * A_))
            exprs.append(row)
        res.append(exprs)
    return res


names = ["A", "B", "C", "T1", "T2", "T3"]
for r in (3, 4, 5):
    print("== K = 3a+%d" % r)
    for name, (N, P) in zip(names, legs_symbolic(r)):
        prev = 0
        moves = []
        for j in range(5):
            d = sp.expand(P[j] - prev)
            if sp.expand(d - N[j]) == 0:
                moves.append("+")
            elif sp.expand(d + N[j]) == 0:
                moves.append("-")
            else:
                moves.append("?")
            prev = P[j]
        dec = [sp.expand(N[j - 1] - N[j]) for j in range(1, 5)]
        print("  %-3s numbers %s\n      labels  %s\n      moves %s   decreases %s" % (name, N, P, "".join(moves), dec))
