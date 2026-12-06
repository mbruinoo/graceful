# leafgrammar.py -- J = 8k, three-block hubs (a = 2k).  Enumerate leaf pairings built from four reflection blocks
# (H3, H1, and H2 split in two), each block taking a run of one parity class of differences; then test whether a
# Skolem sequence with the forced left-end set P exists (CP-SAT), for several k.
import itertools
import sys
from ortools.sat.python import cp_model
from explore7 import hubs


def blocks(k, e):
    return [(10 * k, 2 * k), (14 * k - 1, 2 * k + e), (16 * k - 1 + e, 2 * k - e), (20 * k, 2 * k)]


def leaves(k, e, assign, dirs):
    """assign: tuple of (cls, slot) per block; cls 1 = odd, 0 = even; slot 0 = low run, 1 = high run of that class."""
    J = 8 * k
    bl = blocks(k, e)
    # runs per class: lengths of the two blocks assigned, in slot order
    L = {}
    for (x, n), (c, sl) in zip(bl, assign):
        L[(c, sl)] = n
    if sorted(L) != [(0, 0), (0, 1), (1, 0), (1, 1)]:
        return None
    if L[(1, 0)] + L[(1, 1)] != J // 2 or L[(0, 0)] + L[(0, 1)] != J // 2:
        return None
    F = {}
    for (x, n), (c, sl), up in zip(bl, assign, dirs):
        start = (1 if c == 1 else 2) + (2 * L[(c, 0)] if sl == 1 else 0)   # smallest difference of the run
        g = start - 1
        for j in range(n):
            if up:   # hub x+n-1-j <-> x+n+g+j
                F[x + n - 1 - j] = x + n + g + j
            else:    # hub x+j <-> x-1-g-j
                F[x + j] = x - 1 - g - j
    return F


def check(k, e, assign, dirs):
    J = 8 * k
    H = set(hubs(J, 2 * k).values())
    F = leaves(k, e, assign, dirs)
    if F is None or set(F) != H:
        return None
    fs = list(F.values())
    if len(set(fs)) != J or any(f < 0 or f >= 3 * J or f in H for f in fs):
        return None
    if sorted(abs(f - h) for h, f in F.items()) != list(range(1, J + 1)):
        return None
    P = sorted(set(range(3 * J)) - H - set(fs))
    if len(P) != J or max(P) > 2 * J - 2 or 4 * sum(P) != 3 * J * (J - 1):
        return "sum"
    return P


def skolem(J, P, t=20):
    m = cp_model.CpModel(); D = range(1, J + 1)
    dom = {d: [x for x in P if x + d <= 2 * J - 1] for d in D}
    if any(not v for v in dom.values()):
        return False
    p = {d: m.NewIntVarFromDomain(cp_model.Domain.FromValues(dom[d]), "") for d in D}
    m.AddAllDifferent([p[d] for d in D] + [p[d] + d for d in D])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    return s.StatusName(s.Solve(m))


if __name__ == "__main__":
    ks = list(map(int, sys.argv[1:]))
    slots = [(1, 0), (1, 1), (0, 0), (0, 1)]
    stats = {}
    for e in (-1, 0, 1):
        for assign in itertools.permutations(slots):
            for dirs in itertools.product((True, False), repeat=4):
                res = [check(k, e, assign, dirs) for k in ks]
                if any(r is None for r in res):
                    stats["leafbad"] = stats.get("leafbad", 0) + 1
                    continue
                if any(r == "sum" for r in res):
                    stats["sum"] = stats.get("sum", 0) + 1
                    continue
                sk = [skolem(8 * k, P) for k, P in zip(ks, res)]
                print(e, assign, dirs, sk, flush=True)
    print(stats)
