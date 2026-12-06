# Pairings of [1,N] with differences D, maximising the number of pairs continued by a nested pair
# (a+1,b-1) or (a+2,b-2): few nested families.
import sys
from ortools.sat.python import cp_model
def nice(N, D, time=20):
    m = cp_model.CpModel(); v = {}
    for d in D:
        for a in range(1, N - d + 1): v[a, d] = m.NewBoolVar("")
    for d in D: m.AddExactlyOne([v[a, d] for a in range(1, N - d + 1)])
    for x in range(1, N + 1):
        m.AddExactlyOne([v[a, d] for (a, d) in v if a == x or a + d == x])
    cont = []
    for (a, d), b in v.items():
        for s in (1, 2):
            if (a + s, d - 2*s) in v:
                c = m.NewBoolVar(""); m.AddImplication(c, b); m.AddImplication(c, v[a+s, d-2*s]); cont.append(c)
    m.Maximize(sum(cont))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = time; s.parameters.num_workers = 4
    st = s.Solve(m)
    pairs = sorted((a, a + d) for (a, d), b in v.items() if s.Value(b))
    return pairs, int(s.ObjectiveValue()), s.StatusName(st)
def families(pairs):
    P = set(pairs); used = set(); fams = []
    for (a, b) in sorted(pairs, key=lambda x: -(x[1]-x[0])):
        if (a, b) in used: continue
        # extend inward with best step
        best = None
        for s in (1, 2):
            k = 0; x, y = a, b
            while (x, y) in P and (x, y) not in used: k += 1; x += s; y -= s
            if best is None or k > best[0]: best = (k, s)
        k, s = best
        for i in range(k): used.add((a + i*s, b - i*s))
        fams.append("(%d,%d)x%d/s%d" % (a, b, k, s) if k > 1 else "(%d,%d)" % (a, b))
    return " ".join(fams)
if __name__ == "__main__":
    q = int(sys.argv[1]); P0, P1 = int(sys.argv[2]), int(sys.argv[3]); T = float(sys.argv[4])
    for p in range(P0, P1 + 1, 2):
        D = list(range(1, 2*q, 2)) + list(range(2, 2*p + 1, 2))
        pairs, ob, st = nice(2*(p+q), D, T)
        print(p, q, st, len(pairs) - ob, "families:", families(pairs), flush=True)
