# template search on the halved residual P(k) (halfP.py), k = 2s:
# A1: t=k+i, i in [1+a0, s-d1] -> k-i ; A2: i in [s+1+d2, k-3-a1] -> k-i-2 ; U: t in [2k+3+u0, 3k-u1] -> 6k+cu-t
# leftover enumerated at k0, written relative to multiples of s, tested at the other k.
import sys, itertools
from ortools.sat.python import cp_model
def model(k, fixed):
    hubs = list(range(k+1, 2*k-1)) + [2*k+1] + list(range(2*k+3, 3*k+1))
    need = {h: 1 for h in hubs}; need[2*k+1] = 2
    leaves = list(range(1, k)) + [3*k+1] + list(range(3*k+3, 4*k+1))
    Ls = [l for l in range(1, 2*k+1) if l not in (3, 2*k-1)]
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in hubs for f in leaves if abs(h-f) in Ls}
    for e in fixed:
        if e not in x: return None, None
        md.Add(x[e] == 1)
    for h in hubs: md.Add(sum(x[h, f] for f in leaves if (h, f) in x) == need[h])
    for f in leaves: md.AddExactlyOne(x[h, f] for h in hubs if (h, f) in x)
    for l in Ls: md.AddExactlyOne(x[e] for e in x if abs(e[0]-e[1]) == l)
    return md, x
def blocks(k, p):
    a0, d1, d2, a1, u0, u1, cu = p; s = k//2; E = []
    E += [(k+i, k-i) for i in range(1+a0, s-d1+1)]
    E += [(k+i, k-i-2) for i in range(s+1+d2, k-2-a1)]
    E += [(t, 6*k+cu-t) for t in range(2*k+3+u0, 3*k-u1+1)]
    return E
def canon(k, v):
    s = k//2; m = min(range(9), key=lambda q: abs(v - q*s)); return (m, v - m*s)
def unc(k, c): return (k//2)*c[0] + c[1]
class Col(cp_model.CpSolverSolutionCallback):
    def __init__(s, x, fixed, lim): super().__init__(); s.x = x; s.fixed = set(fixed); s.sols = []; s.lim = lim
    def on_solution_callback(s):
        s.sols.append([e for e, b in s.x.items() if s.Value(b) and e not in s.fixed])
        if len(s.sols) >= s.lim: s.StopSearch()
def feas(k, fixed):
    md, x = model(k, fixed)
    if md is None: return False
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 5
    return s.Solve(md) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
if __name__ == "__main__":
    ks = [int(a) for a in sys.argv[1].split(',')]; k0 = ks[0]
    for p in itertools.product(range(0, 2), range(0, 3), range(0, 3), range(0, 2), range(0, 4), range(0, 3), (1, 3, 5)):
        f0 = blocks(k0, p); md, x = model(k0, f0)
        if md is None: continue
        s = cp_model.CpSolver(); s.parameters.enumerate_all_solutions = True; s.parameters.max_time_in_seconds = 10
        cb = Col(x, f0, 3000); s.Solve(md, cb)
        for sol in cb.sols:
            cl = [(canon(k0, h), canon(k0, f)) for h, f in sol]
            if all(feas(k, blocks(k, p) + [(unc(k, a), unc(k, b)) for a, b in cl]) for k in ks[1:]):
                print('FOUND', p, sorted(cl), flush=True); break
