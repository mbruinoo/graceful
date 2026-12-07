#!/usr/bin/env python3
"""Promotion Lemma search.  In a block with top label H, a set S of legs of length 2, (y, x2), is promoted by
new top labels Z = [H+1, H+|S|] and a bijection pi of S: leg l becomes (x2_l + y_pi(l), x2_l, y_l), valid iff the
values x2_l + y_pi(l) are exactly Z and y_pi(l) > |y_l - x2_l|.
Usage: promote.py m k   -- for the explicit pure length-2 blocks (topblock3 frames), which |S| are possible."""
import sys
sys.dont_write_bytecode = True
from ortools.sat.python import cp_model
from sat23 import is_block


def promote_search(m, legs, b, tl=20):
    H = max(x for l in legs for x in l)
    two = [i for i, l in enumerate(legs) if len(l) == 2]
    M = cp_model.CpModel()
    s = {i: M.NewBoolVar("") for i in two}
    e = {}
    for i in two:
        y_i, x_i = legs[i]
        for j in two:
            y_j = legs[j][0]
            z = x_i + y_j
            if H < z <= H + b and y_j > abs(y_i - x_i): e[i, j] = M.NewBoolVar("")
    for i in two:
        M.Add(sum(v for (p, q), v in e.items() if p == i) == s[i])
        M.Add(sum(v for (p, q), v in e.items() if q == i) == s[i])
    for z in range(H + 1, H + b + 1):
        M.Add(sum(v for (p, q), v in e.items() if legs[p][1] + legs[q][0] == z) == 1)
    M.Add(sum(s.values()) == b)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return S.StatusName(r), None
    new = [list(l) for l in legs]
    for (p, q), v in e.items():
        if S.Value(v):
            y, x2 = legs[p]; new[p] = [x2 + legs[q][0], x2, y]
    assert is_block(m, new)
    return "SAT", new


if __name__ == "__main__":
    sys.path.insert(0, "../topblock3"); sys.path.insert(0, "../cpsum")
    from frame import frame
    from cpsum import solve
    m, k = map(int, sys.argv[1:3])
    t = k - 2 * m - 1
    legs = [list(l) for l in frame(m, t, solve(m, t))]
    assert is_block(m, legs)
    out = []
    for b in range(1, k + 1):
        st, _ = promote_search(m, legs, b)
        out.append(f"{b}:{st[0]}")
    print(m, k, " ".join(out))
