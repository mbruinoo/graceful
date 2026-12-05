# coresat.py -- CP-SAT search for "two-ended core" data of S(J,A,M) (see REPORT.md, Lemma 1).
# Coordinates: a top cell is described by its co-label u = m - x >= 0, a bottom cell by its label b >= 1;
# the centre is the bottom cell 0.  The path c=w0, w1, .., wA alternates bottom/top (w_k top iff k odd).
# Core:   top co-labels  = [0, tau*J - 1]      (v's on top, hubs if A odd, top core leaves)
#         bottom labels  = [1, beta*J]         (v's at the bottom, hubs if A even, bottom core leaves)
#         small lengths (same-side leaf edges)       = [1, sig*J]
#         co-lengths m - L (all other core edges)    = [0, kap*J - 1]
#         progression offsets delta_i (perm of [sig*J+1, sig*J+J]) with hub_coord + delta_i a perm of the
#         first middle row ([tau*J, tau*J+J-1] if hubs on top, [beta*J+1, beta*J+J] if at the bottom).
#   python3 coresat.py J A q tau [secs]          (beta = A+q-tau, sig = #top-or-bottom same-side leaves / J)
import sys
from ortools.sat.python import cp_model

def solve(J, A, q, tau, secs=60, nsame=None, extra=None, workers=4, seed=0, hint=None):
    beta = A + q - tau
    ntop_path = (A + 1) // 2; nbot_path = A // 2           # w1..wA: odd k top
    hub_top = (A % 2 == 1)
    # number of core leaves on each side
    ntopleaf = tau * J - ntop_path * J; nbotleaf = beta * J - nbot_path * J
    if ntopleaf < 0 or nbotleaf < 0: return None
    nsamel = ntopleaf if hub_top else nbotleaf
    if nsamel % J: return None
    sig = nsamel // J; kap = A + q - sig
    md = cp_model.CpModel()
    code = lambda: md.NewIntVar(-tau * J, beta * J, "")
    W = [[None] + [None] * A for i in range(J)]
    allcodes = []
    for i in range(J):
        for k in range(1, A + 1):
            if k % 2: v = md.NewIntVar(0, tau * J - 1, ""); allcodes.append(-1 - v)
            else: v = md.NewIntVar(1, beta * J, ""); allcodes.append(v)
            W[i][k] = v
    # leaves: side boolean (True = same side as hub)
    Lf = []
    for i in range(J):
        row = []
        for t in range(q):
            same = md.NewBoolVar(""); c = md.NewIntVar(0 if hub_top else 1, max(tau, beta) * J, "")
            row.append((same, c))
        Lf.append(row)
    # side counts
    md.Add(sum(s for i in range(J) for s, c in Lf[i]) == nsamel)
    # positions all distinct: map to signed code
    for i in range(J):
        for same, c in Lf[i]:
            top = same if hub_top else same.Not()
            x = md.NewIntVar(-tau * J, beta * J, "")
            md.Add(x == -1 - c).OnlyEnforceIf(top); md.Add(c <= tau * J - 1).OnlyEnforceIf(top)
            md.Add(x == c).OnlyEnforceIf(top.Not()); md.Add(c >= 1).OnlyEnforceIf(top.Not())
            md.Add(c <= beta * J).OnlyEnforceIf(top.Not())
            allcodes.append(x)
    md.AddAllDifferent(allcodes)
    # lengths: small -> s in [1, sig J]; co -> -1-k in [-kap J, -1]
    lc = []
    for i in range(J):
        prev = 0
        for k in range(1, A + 1):
            co = md.NewIntVar(0, kap * J - 1, ""); md.Add(co == W[i][k] + (W[i][k - 1] if k > 1 else 0))
            lc.append(-1 - co)
            if k >= 2:
                md.Add(W[i][k] > (W[i][k - 2] if k > 2 else 0))
        hub = W[i][A]; par = W[i][A - 1] if A > 1 else 0
        for same, c in Lf[i]:
            x = md.NewIntVar(-kap * J, sig * J, "")
            # same side: small |hub - c|
            d = md.NewIntVar(0, max(tau, beta) * J, ""); md.AddAbsEquality(d, hub - c)
            md.Add(x == d).OnlyEnforceIf(same); md.Add(d >= 1).OnlyEnforceIf(same)
            md.Add(x == -1 - hub - c).OnlyEnforceIf(same.Not())
            md.Add(c > par).OnlyEnforceIf(same.Not())
            lc.append(x)
    md.AddAllDifferent(lc)
    # progression
    dl = [md.NewIntVar(sig * J + 1, sig * J + J, "") for i in range(J)]
    md.AddAllDifferent(dl)
    if hub_top: es = [W[i][A] + dl[i] for i in range(J)]; lo = tau * J
    else: es = [W[i][A] + dl[i] for i in range(J)]; lo = beta * J + 1
    ev = []
    for e in es:
        v = md.NewIntVar(lo, lo + J - 1, ""); md.Add(v == e); ev.append(v)
    md.AddAllDifferent(ev)
    for i in range(J - 1): md.Add(W[i][1] < W[i + 1][1])
    if extra: extra(md, W, Lf, dl)
    if hint: hint(md, W, Lf, dl)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    s.parameters.random_seed = seed
    r = s.Solve(md)
    if r == cp_model.INFEASIBLE: return "infeasible"
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    core = []
    for i in range(J):
        path = [s.Value(W[i][k]) for k in range(1, A + 1)]
        leaves = [(bool(s.Value(sm)), s.Value(c)) for sm, c in Lf[i]]
        core.append((path, leaves, s.Value(dl[i])))
    return dict(J=J, A=A, q=q, tau=tau, beta=beta, sig=sig, kap=kap, core=core)

def realise(C, M):
    """Build the placement of S(J,A,M) from core data C (M >= q)."""
    J, A, q, tau, beta = C["J"], C["A"], C["q"], C["tau"], C["beta"]
    m = J * (A + M); R = M - q; hub_top = A % 2 == 1
    lab = lambda top, c: m - c if top else c
    stems = []
    for path, leaves, d in C["core"]:
        P = [lab(k % 2 == 1, path[k - 1]) for k in range(1, A + 1)]
        L = [lab(hub_top == same, c) for same, c in leaves]
        h = path[-1]
        for t in range(R):
            L.append(m - (h + d + J * t) if hub_top else h + d + J * t)
        stems.append((P, sorted(L)))
    return stems

if __name__ == "__main__":
    from check3 import check
    J, A, q, tau = map(int, sys.argv[1:5]); secs = float(sys.argv[5]) if len(sys.argv) > 5 else 60
    C = solve(J, A, q, tau, secs)
    if not isinstance(C, dict): print(J, A, q, tau, C); sys.exit()
    print(J, A, q, tau, "beta", C["beta"], "sig", C["sig"], "kap", C["kap"])
    for c in C["core"]: print("  ", c)
    print("  check M=q..q+6:", [check(J, A, M, realise(C, M)) for M in range(q, q + 7)])
