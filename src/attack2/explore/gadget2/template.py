# Flipped interval exchange templates for F(p,q): k blocks (source order 1..k), every block reversed,
# destination order pi.  Solve for block lengths by CP-SAT.
import sys, itertools
from ortools.sat.python import cp_model
from revruns import F, best
def solve_lengths(pi, p, q, time=10, fix=None):
    k = len(pi); N = 2*(p+q); Fs = sorted(set(F(p, q)))
    m = cp_model.CpModel()
    L = [m.NewIntVar(1, N, "L%d" % i) for i in range(k)]
    m.Add(sum(L) == N)
    s = [m.NewIntVar(1, N, "") for i in range(k)]; d = [m.NewIntVar(1, N, "") for i in range(k)]
    m.Add(s[0] == 1)
    for i in range(1, k): m.Add(s[i] == s[i-1] + L[i-1])
    order = list(pi)  # order[j] = block placed j-th in destination
    m.Add(d[order[0]] == 1)
    for j in range(1, k): m.Add(d[order[j]] == d[order[j-1]] + L[order[j-1]])
    # block i jumps: x in [s, s+L-1] -> d + L - 1 - (x - s); values c - L + 1 + 2t, c = d - s
    lo = [m.NewIntVar(-2*N, 2*N, "") for i in range(k)]
    for i in range(k): m.Add(lo[i] == d[i] - s[i] - L[i] + 1)
    cover = {}
    for v in Fs:
        lits = []
        for i in range(k):
            b = m.NewBoolVar(""); cover[v, i] = b; lits.append(b)
            # v = lo + 2t, 0 <= t < L
            t = m.NewIntVar(0, N, "")
            m.Add(v == lo[i] + 2*t).OnlyEnforceIf(b)
            m.Add(t <= L[i] - 1).OnlyEnforceIf(b)
        m.AddExactlyOne(lits)
    for i in range(k): m.Add(sum(cover[v, i] for v in Fs) == L[i])
    if fix: fix(m, L)
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = time; sv.parameters.num_workers = 4
    st = sv.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE): return [sv.Value(x) for x in L]
    return None if st == cp_model.INFEASIBLE else "?"
def build(pi, Ls):
    k = len(pi); s = [1]
    for i in range(1, k): s.append(s[-1] + Ls[i-1])
    d = [0]*k; pos = 1
    for b in pi: d[b] = pos; pos += Ls[b]
    rho = [0]*(sum(Ls) + 1)
    for i in range(k):
        for x in range(s[i], s[i] + Ls[i]): rho[x] = d[i] + Ls[i] - 1 - (x - s[i])
    return rho[1:]
def template_of(rho):
    # blocks = maximal runs with rho(x+1) = rho(x) - 1
    blocks = []; i = 0; D = len(rho)
    while i < D:
        j = i
        while j + 1 < D and rho[j+1] == rho[j] - 1: j += 1
        blocks.append((i, j)); i = j + 1
    starts = sorted(range(len(blocks)), key=lambda b: rho[blocks[b][1]])
    return tuple(starts)
if __name__ == "__main__":
    pi = tuple(map(int, sys.argv[1].split(",")))
    P = int(sys.argv[2]); Qm = int(sys.argv[3])
    for q in range(1, Qm+1):
        row = []
        for p in range(0, P+1):
            r = solve_lengths(pi, p, q, 5)
            row.append("Y" if isinstance(r, list) else ("." if r is None else "?"))
        print(q, "".join(row), flush=True)
