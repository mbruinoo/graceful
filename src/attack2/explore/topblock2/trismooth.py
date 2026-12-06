"""Anchor triominoes with cyclic pi, maximising regularity: count p where tile p+1 has
the same type and its outer y shifted by +-1 or +-2 from tile p."""
import sys
from ortools.sat.python import cp_model
def solve(m, P, time=30, types="+-", pi=None):
    A = list(range(m+1, m+P+1))
    if pi is None: pi = {A[i]: A[(i+1) % P] for i in range(P)}
    lo, hi = m+P+1, m+4*P
    Mo = cp_model.CpModel(); cover = {v: [] for v in range(lo, hi+1)}; opts = {}
    for p in A:
        s = pi[p]; L = {}
        for t in types:
            sh = [0, p, s] if t == '+' else [-s, 0, p]   # relative to outer y
            for y in range(lo - min(sh), hi - max(sh) + 1):
                v = Mo.NewBoolVar(""); L[(t, y)] = v
                for c in sh: cover[y+c].append(v)
        Mo.AddExactlyOne(list(L.values())); opts[p] = L
    for c, vs in cover.items(): Mo.AddExactlyOne(vs)
    zs = []
    for p in A[:-1]:
        for (t, y), v in opts[p].items():
            for dy in (-2, -1, 1, 2):
                w = opts[p+1].get((t, y+dy))
                if w is not None:
                    z = Mo.NewBoolVar(""); Mo.AddImplication(z, v); Mo.AddImplication(z, w); zs.append(z)
    Mo.Maximize(sum(zs))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(Mo)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return [(p, [(t, y - lo + 1) for (t, y), v in opts[p].items() if S.Value(v)][0]) for p in A], S.ObjectiveValue()
if __name__ == "__main__":
    m = int(sys.argv[1])
    for P in range(int(sys.argv[2]), int(sys.argv[3])+1):
        r = solve(m, P, int(sys.argv[4]) if len(sys.argv) > 4 else 30)
        if r is None: print(m, P, None); continue
        sol, val = r
        print(m, P, "k=", 2*P, "reg", val, " ".join(f"{p}{t}{y}" for p, (t, y) in sol))
