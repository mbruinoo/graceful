# Involution realisations: partition [1,2m] into pairs with differences D (a set, each once).
import sys
from ortools.sat.python import cp_model
def pairing(N, D, time=20):
    m = cp_model.CpModel(); v = {}
    for d in D:
        for a in range(1, N - d + 1): v[a, d] = m.NewBoolVar("")
    for d in D: m.AddExactlyOne([v[a, d] for a in range(1, N - d + 1)])
    for x in range(1, N + 1):
        m.AddExactlyOne([v[a, d] for (a, d) in v if a == x or a + d == x])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sorted((a, a + d) for (a, d), b in v.items() if s.Value(b))
    return s.StatusName(st)
if __name__ == "__main__":
    P = int(sys.argv[1]); Qm = int(sys.argv[2])
    for p in range(0, P + 1, 2):
        row = ""
        for q in range(1, Qm + 1):
            D = list(range(1, 2*q, 2)) + list(range(2, 2*p + 1, 2))
            r = pairing(2*(p+q), D, 10)
            row += "Y" if isinstance(r, list) else r[0]
        print(p, row, flush=True)
