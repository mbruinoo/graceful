# template search: hb sets, fixed cross edges, an A-block and a U-block (reflections in the odd class),
# leftover edges enumerated at one J and expressed relative to multiples of k=J/2; kept if they work at all test J.
import sys, itertools
from ortools.sat.python import cp_model
from hb import sets
def base_edges(J, p):
    a0, a1, ca, u0, u1, cu = p; k = J//2
    E = [(h, 2*h+2) for h in range(J+1, 2*J-2, 2)] + [(h, 2*h-2*J) for h in range(2*J+5, 3*J, 2)]
    for t in range(k+1+a0, 2*k-a1):   # A-block, odd hub t (cell 2t-1) -> odd leaf t' = 2k+ca-t
        E.append((2*t-1, 2*(2*k+ca-t)-1))
    for t in range(2*k+3+u0, 3*k+1-u1):
        E.append((2*t-1, 2*(6*k+cu-t)-1))
    return E
def model(J, fixed):
    B2, H = sets(J, 'b'); H = sorted(H)
    F = sorted(set(range(1, 4*J+1)) - B2 - set(H))
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in H for f in F if 1 <= abs(h-f) <= 2*J}
    for e in fixed:
        if e not in x: return None, None
        md.Add(x[e] == 1)
    for h in H: md.Add(sum(x[h, f] for f in F if (h, f) in x) == 2)
    for f in F: md.AddExactlyOne(x[h, f] for h in H if (h, f) in x)
    for l in range(1, 2*J+1): md.AddExactlyOne(x[kk] for kk in x if abs(kk[0]-kk[1]) == l)
    return md, x
def canon(J, e):
    k = J//2
    def c(v):
        m = min(range(9), key=lambda q: abs(v - q*k)); return (m, v - m*k)
    return (c(e[0]), c(e[1]))
def uncanon(J, ce):
    k = J//2; return tuple(m*k + d for m, d in ce)
class Col(cp_model.CpSolverSolutionCallback):
    def __init__(s, x, fixed, lim): super().__init__(); s.x = x; s.fixed = set(fixed); s.sols = []; s.lim = lim
    def on_solution_callback(s):
        s.sols.append([e for e, b in s.x.items() if s.Value(b) and e not in s.fixed])
        if len(s.sols) >= s.lim: s.StopSearch()
def check(J, fixed, secs=10):
    md, x = model(J, fixed)
    if md is None: return False
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    return s.Solve(md) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
if __name__ == "__main__":
    Js = [int(a) for a in sys.argv[1].split(',')]
    J0 = Js[0]
    for p in itertools.product(range(0, 3), range(0, 3), range(-2, 3), range(0, 4), range(0, 3), range(-2, 6)):
        fixed0 = base_edges(J0, p)
        md, x = model(J0, fixed0)
        if md is None: continue
        s = cp_model.CpSolver(); s.parameters.enumerate_all_solutions = True; s.parameters.max_time_in_seconds = 20
        cb = Col(x, fixed0, 200); s.Solve(md, cb)
        for sol in cb.sols:
            cl = [canon(J0, e) for e in sol]
            if all(check(J, base_edges(J, p) + [uncanon(J, ce) for ce in cl]) for J in Js[1:]):
                print('FOUND', p, sorted(cl), flush=True)
                break
