# hb sets; force cross edges: lower odd hubs h in [J+1,2J-3]: leaf 2h+c ; upper odd hubs [2J+5,3J-1]: leaf 2h-2J+c2
import sys
from ortools.sat.python import cp_model
from hb import sets
def feas(J, forced, secs=10):
    B2, H = sets(J, 'b'); H = sorted(H)
    F = sorted(set(range(1, 4*J+1)) - B2 - set(H))
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in H for f in F if 1 <= abs(h-f) <= 2*J}
    for e in forced:
        if e not in x: return None
        md.Add(x[e] == 1)
    for h in H: md.Add(sum(x[h, f] for f in F if (h, f) in x) == 2)
    for f in F: md.AddExactlyOne(x[h, f] for h in H if (h, f) in x)
    for l in range(1, 2*J+1): md.AddExactlyOne(x[kk] for kk in x if abs(kk[0]-kk[1]) == l)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return {h: sorted(f for f in F if (h, f) in x and s.Value(x[h, f])) for h in H}
    return s.StatusName(st)
if __name__ == "__main__":
    for J in map(int, sys.argv[1:]):
        res = []
        for c in range(-8, 9, 2):
            for c2 in range(-12, 9, 2):
                lo = [(h, 2*h + c) for h in range(J+1, 2*J-2, 2)]
                up = [(h, 2*h - 2*J + c2) for h in range(2*J+5, 3*J, 2)]
                r = feas(J, lo + up)
                if isinstance(r, dict): res.append((c, c2))
        print(J, res, flush=True)
