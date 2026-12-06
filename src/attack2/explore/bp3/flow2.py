# flow2.py: necessary condition for filling the windows of a skeleton with B = B0.
# Free cells, free images and free shifts are grouped by anchor (domain/image anchors a*k,
# shift clusters c*k).  Free fibres are local (both cells in one domain window), so the number of
# cells going from domain anchor d to image anchor i must be even, except (0,0) [contains P, 3
# cells] and (4,4) [contains Q, 1 cell] which are odd.  Solve the small integer flow system.
from itertools import product
from bp import shifts


def groups(J, P, DA=(0, 1, 2, 3, 4), IA=(0, 1, 2, 3, 4)):
    k = (J - 1) // 2
    T, mult = shifts(J); left = dict(mult); M = set(range(0, 2 * J + 1)) - {1}
    for x, t in P.items(): left[t] -= 1; M.discard(x + t)
    an = lambda v, A: min(A, key=lambda a: abs(v - a * k))
    d = {a: 0 for a in DA}; im = {a: 0 for a in IA}; sh = {}
    for x in range(1, 2 * J + 1):
        if x not in P: d[an(x, DA)] += 1
    for v in M: im[an(v, IA)] += 1
    for t in T:
        if left[t]: c = an(t, (-1, 0, 1)); sh[c] = sh.get(c, 0) + left[t]
    return d, im, sh


def feasible(J, P, qa=4):
    d, im, sh = groups(J, P)
    arcs = [(a, a + c) for a in d for c in (-1, 0, 1) if a + c in im]
    # brute force over arc flows is too big; use CP-SAT
    from ortools.sat.python import cp_model
    md = cp_model.CpModel(); f = {}
    for a, i in arcs:
        f[a, i] = md.NewIntVar(0, 4 * J, "")
        h = md.NewIntVar(0, 2 * J, "")
        odd = ((a, i) == (0, 0)) != ((a, i) == (qa, qa))
        md.Add(f[a, i] == 2 * h + (1 if odd else 0))
    for a in d: md.Add(sum(f[x] for x in f if x[0] == a) == d[a])
    for i in im: md.Add(sum(f[x] for x in f if x[1] == i) == im[i])
    for c in (-1, 0, 1): md.Add(sum(f[x] for x in f if x[1] - x[0] == c) == sh.get(c, 0))
    sv = cp_model.CpSolver(); st = sv.Solve(md)
    return st in (cp_model.OPTIMAL, cp_model.FEASIBLE), (d, im, sh)


def imbalance(J, P, anchors=(0, 1, 2, 3, 4)):
    """(even - odd) of free image cells and (B0 - nonB0) of free domain cells, per anchor."""
    from bq import B0
    k = (J - 1) // 2; Bs = set(B0(J))
    M = set(range(0, 2 * J + 1)) - {1}
    for x, t in P.items(): M.discard(x + t)
    an = lambda v: min(anchors, key=lambda a: abs(v - a * k))
    im = {a: 0 for a in anchors}; dm = {a: 0 for a in anchors}
    for v in M: im[an(v)] += 1 if v % 2 == 0 else -1
    for x in range(1, 2 * J + 1):
        if x not in P: dm[an(x)] += 1 if x in Bs else -1
    return dm, im
