#!/usr/bin/env python3
"""Read a stored solution (sols/*.json) and print closed formulas: for each fat group, the numbers and
labels of leg u (u = 1..k, ordered by first number) as affine functions of a and u; thin legs as affine
functions of a.  Fitted at a = 10, 11 and 10 with u = 1, 2, then verified at every a in a range.
Usage: formulas.py SOLFILE [amax]"""
import sys, json
from fractions import Fraction as F

from disc import expand, check
from beta2 import realise


def legs_by_group(sol, a):
    groups = realise(sol, a)
    out = []
    for k, lev in groups:
        legs = expand([(k, lev)])
        legs.sort(key=lambda l: l[0][0])
        out.append(legs)
    return out


def affine(sol, g, j, which):
    """value = A*a + B*u + C (fat) or A*a + C (thin); which 0 = number, 1 = label"""
    def v(a, u):
        return legs_by_group(sol, a)[g][u - 1][j][which]
    if sol["ws"][g] == 0:
        A = v(11, 1) - v(10, 1); C = v(10, 1) - 10 * A
        return (A, 0, C)
    A = v(11, 1) - v(10, 1); B = v(10, 2) - v(10, 1); C = v(10, 1) - 10 * A - B
    return (A, B, C)


def fmt(t, fat):
    A, B, C = t
    s = ""
    for coef, var in ((A, "a"), (B, "u")):
        if coef == 0:
            continue
        s += ("+" if coef > 0 and s else ("-" if coef < 0 else "")) + (str(abs(coef)) if abs(coef) != 1 else "") + var
    if C or not s:
        s += ("+" if C > 0 and s else ("-" if C < 0 else "")) + str(abs(C))
    return s


def table(sol):
    G = sol["G"] + sol["p"]
    rows = []
    for g in range(G):
        L = sol["L"]
        nums = [affine(sol, g, j, 0) for j in range(L)]
        labs = [affine(sol, g, j, 1) for j in range(L)]
        rows.append((g, nums, labs))
    return rows


def verify(sol, rows, amin, amax):
    bad = []
    for a in range(amin, amax + 1):
        legs = []
        for g, nums, labs in rows:
            k = sol["ws"][g] * a + sol["c"][g] if sol["ws"][g] else 1
            for u in range(1, k + 1):
                legs.append([(A * a + B * u + C, A2 * a + B2 * u + C2) for (A, B, C), (A2, B2, C2) in zip(nums, labs)])
        r = check(legs)
        if r:
            bad.append((a, r))
    return bad


if __name__ == "__main__":
    sol = json.load(open(sys.argv[1]))
    amax = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    rows = table(sol)
    K = "%da+%d" % (sum(sol["ws"]), sum(sol["c"][:sol["G"]]) + sol["p"])
    m = "%da+%d" % (sol["L"] * sum(sol["ws"]), sol["L"] * (sum(sol["c"][:sol["G"]]) + sol["p"]))
    print("K =", K, " m =", m)
    for g, nums, labs in rows:
        k = ("u = 1..%s" % fmt((sol["ws"][g], 0, sol["c"][g]), 1)) if sol["ws"][g] else "thin"
        print("group %d (%s): numbers %s | labels %s" % (g, k, ", ".join(fmt(t, 1) for t in nums), ", ".join(fmt(t, 1) for t in labs)))
    bad = verify(sol, rows, 2, amax)
    print("formulas checked from the definition for a = 2..%d:" % amax, "all valid" if not bad else bad[:5])
