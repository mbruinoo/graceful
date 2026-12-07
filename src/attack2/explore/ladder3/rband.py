import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "../top3c")
from ortools.sat.python import cp_model
from ladder import model, legs_of
from check import is_block, splits
tl = float(sys.argv[1]); dh = int(sys.argv[2])
for m in map(int, sys.argv[4:]):
    h = m + dh
    for f0 in eval(sys.argv[3]):
        def ex(M, p, q, a, b, c):
            for j in range(2*h):
                M.Add(p[j] > f0); M.Add(p[j] <= f0+4*h); M.Add(q[j] > f0); M.Add(q[j] <= f0+4*h)
        M, V = model(m, h, ex)
        S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 4
        r = S.Solve(M); print(m, h, f0, S.StatusName(r), flush=True)
        if r in (2, 4):
            vals = [[S.Value(v) for v in vs] for vs in V]; p, q, a, b, c = vals
            print("  (s,q,p):", [(m+1+j, q[j], p[j]) for j in range(2*h)]); print("  uppers", sorted(zip(a, b, c)))
