# bp.py -- BP_J (a3bool REPORT §4) in "displacement" form, plus conversion to an A = 3 core.
#
# Reformulation (x2 pin, i.e. {b - w} = [1, J-1] u {J+1}):  write t = h' - J for the hub shift.
#  (I)  a bijection phi: [1,2J] -> M = [0,2J] \ {1}, phi(x) = x + t(x), where every hub shift t
#       occurs twice, t = 0 (hub J, BB) three times, t = 1 (hub J+1, TT) once.  The fibre of t is
#       the bottom part of hub J+t: its minimum is b, the rest are the bottom leaves.
#  (II) the set B of fibre minima satisfies B = {s + w} for a bijection between
#       S' = [1, J-1] u {J+1} and W = [0, J-1]  (w is the BP_J variable, s = b - w).
import sys
sys.path.insert(0, "../allJ")
from coord_allj import fam


def shifts(J):
    e, f, hk = fam(J)
    assert hk
    T = sorted(h - J for h in e)
    mult = {t: 2 for t in T}; mult[0] = 3; mult[1] = 1
    return T, mult


def Sset(J):
    return list(range(1, J)) + [J + 1]


def check_bp(J, part, w):
    """part: {t: sorted list of positions}, w: {t: w}.  Checks BP_J literally (§4)."""
    e, f, hk = fam(J)
    H = sorted(e)
    assert sorted(J + t for t in part) == H
    cells = sorted(x for p in part.values() for x in p)
    if cells != list(range(1, 2 * J + 1)): return "cells"
    if sorted(w.values()) != list(range(J)): return "w"
    sums = []
    for t, p in part.items():
        h = J + t; b = p[0]; L = p[1:]
        want = 2 if h == J else 0 if h == J + 1 else 1
        if len(L) != want: return "leafcount"
        if any(l <= b for l in L): return "order"
        sums += [b - w[t], b + h] + [l + h for l in L]
    if sorted(sums) != list(range(1, 3 * J + 1)): return "sums"
    return True


def to_core(J, part, w):
    e, f, hk = fam(J)
    core = []
    for t, p in part.items():
        hp = J + t; h = hp + J - 1
        u1 = J - 1 - w[t]; b = p[0]
        lv = [[True, x + J - 1] for x in f.get(hp, [])] + [[False, x] for x in p[1:]]
        core.append([[u1, b, h], lv, J + e[hp] - hp])
    return dict(J=J, A=3, q=2, core=core)


def match_B(J, B):
    """(II) by brute-force bipartite search (small J) -- returns {b: w} or None."""
    S = Sset(J); B = sorted(B)
    from ortools.sat.python import cp_model
    md = cp_model.CpModel(); y = {}
    for b in B:
        for w in range(J):
            if b - w in S: y[b, w] = md.NewBoolVar("")
    for b in B: md.AddExactlyOne([v for (bb, w), v in y.items() if bb == b])
    for w in range(J): md.AddExactlyOne([v for (b, ww), v in y.items() if ww == w])
    for s in S: md.AddExactlyOne([v for (b, w), v in y.items() if b - w == s])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = 60
    if sv.Solve(md) not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return {b: w for (b, w), v in y.items() if sv.Value(v)}
